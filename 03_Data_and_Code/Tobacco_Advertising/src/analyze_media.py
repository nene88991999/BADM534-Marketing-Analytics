"""Assess the archived media plan, readership segments, and unmatched publication names."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.preprocessing import StandardScaler
from sklearn.metrics import silhouette_score, adjusted_rand_score
from common import DATA, output_path, save_csv, save_json, save_chart, BLUE, ORANGE, GRAY


def main(out):
    import matplotlib.pyplot as plt
    profiles = pd.read_csv(out / 'data/magazine_profiles.csv')
    plan = pd.read_csv(out / 'data/magazine_plan.csv')
    # A source spelling is normalized explicitly. A possible publication rename
    # is not silently resolved. Metropolitan Home remains unmatched.
    profiles['join_name'] = profiles.magazine.replace({'Madamoiselle':'Mademoiselle'})
    plan['join_name'] = plan.magazine
    joined = plan.merge(profiles, on='join_name', how='outer', validate='one_to_one',
                        indicator=True, suffixes=('_plan', '_profile'))
    save_csv(joined, out / 'media_join.csv')
    covered = joined.loc[joined['_merge'].eq('both')].copy()
    rows = [{'category':'Listed women\'s magazine pages', 'pages':int(plan.planned_pages.sum())},
            {'category':'Additional pages in reported subtotal', 'pages':16},
            {'category':'Other reported magazine pages', 'pages':620-308}]
    save_csv(pd.DataFrame(rows), out / 'planned_page_reconciliation.csv')
    summary = {'listed_womens_pages':int(plan.planned_pages.sum()), 'reported_womens_pages':308,
               'unallocated_womens_pages':308-int(plan.planned_pages.sum()),
               'reported_total_magazine_pages':620, 'reported_womens_share':308/620,
               'matched_magazines':len(covered),
               'unmatched_plan':joined.loc[joined['_merge'].eq('left_only'),'magazine_plan'].tolist(),
               'unmatched_profiles':joined.loc[joined['_merge'].eq('right_only'),'magazine_profile'].tolist(),
               'unit':'planned advertising pages as of April 1981; not realized impressions'}
    assert summary['listed_womens_pages'] == 292 and summary['matched_magazines'] == 17
    save_json(out / 'media_summary.json', summary)

    # Standardize four readership descriptors; publication audiences may overlap.
    columns = ['median_age','female_pct','age18_34_pct','college_pct']
    z = StandardScaler().fit_transform(profiles[columns])
    sensitivity = []
    for k in [2,3,4]:
        fitted = KMeans(n_clusters=k, n_init=30, random_state=534).fit(z)
        sensitivity.append({'k':k,'silhouette':float(silhouette_score(z,fitted.labels_))})
        if k == 3:
            labels = fitted.labels_
    # Stable label order: increasing average reader age, not arbitrary KMeans IDs.
    order = sorted(set(labels), key=lambda c: profiles.loc[labels==c,'median_age'].mean())
    profiles['segment'] = [order.index(c)+1 for c in labels]
    raw = KMeans(n_clusters=3,n_init=30,random_state=534).fit_predict(profiles[columns])
    save_csv(pd.DataFrame(sensitivity), out / 'segment_sensitivity.csv')
    save_csv(profiles, out / 'magazine_segments.csv')
    save_csv(profiles.groupby('segment')[columns].mean().reset_index(), out / 'segment_profiles.csv')
    save_json(out / 'segment_summary.json', {'n':20,'k':3,'features':columns,
              'raw_vs_scaled_adjusted_rand':float(adjusted_rand_score(labels,raw)),
              'scope':'Segments of magazine readership profiles; no individual psychographic claims.'})
    fig, ax = plt.subplots(figsize=(7.6,4.8))
    for segment,color,marker in [(1,BLUE,'o'),(2,ORANGE,'s'),(3,GRAY,'^')]:
        d=profiles.loc[profiles.segment.eq(segment)]
        ax.scatter(d.median_age,d.age18_34_pct,c=color,marker=marker,s=50,label=f'Segment {segment}')
    for name in ['Self','True Story','Cuisine','Cosmopolitan']:
        r=profiles.loc[profiles.magazine.eq(name)].iloc[0]
        ax.annotate(name,(r.median_age,r.age18_34_pct),xytext=(5,4),textcoords='offset points',fontsize=8)
    ax.set(xlabel='Median reader age (years)',ylabel='Readers aged 18-34 (%)',title='Readership Profiles in the 1981 Report')
    ax.legend(frameon=False);ax.spines[['top','right']].set_visible(False)
    save_chart(fig,out,'readership_segments')

    # A bipartite edge list preserves plan-category membership without suggesting
    # person-to-person influence or deduplicated audience reach.
    edges=plan[['magazine','planned_pages']].rename(columns={'magazine':'target','planned_pages':'weight_pages'})
    edges.insert(0,'source','Virginia Slims');edges['edge_type']='planned_1981_advertising'
    save_csv(edges,out/'media_network.csv')


if __name__ == '__main__':
    main(output_path())
