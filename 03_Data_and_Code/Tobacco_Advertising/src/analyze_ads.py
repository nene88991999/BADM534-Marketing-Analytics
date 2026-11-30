"""Describe the frozen ad corpus; retain image context beside text clusters."""
import html
import os
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics import adjusted_rand_score
from common import HERE, output_path, save_csv, save_json, save_chart, BLUE, ORANGE


def main(out):
    import matplotlib.pyplot as plt
    ads = pd.read_csv(out / 'data/ads.csv')
    codes = ['autonomy_appeal', 'historical_subordination_contrast',
             'appearance_appeal', 'social_belonging', 'health_reassurance', 'visible_warning']
    assert ads[codes].isin([0, 1]).all().all()
    counts = pd.DataFrame({'code': codes, 'count': ads[codes].sum().to_numpy(),
                           'denominator': len(ads)})
    counts['sample_pct'] = counts['count'] / counts.denominator * 100
    save_csv(counts, out / 'ad_code_counts.csv')
    save_csv(ads.groupby(['stratum', 'year'], dropna=False).size().rename('count').reset_index(),
             out / 'ad_year_counts.csv')

    # Short excerpts are the text input. Visual descriptions and course codes are
    # deliberately excluded, since they already contain the analyst's interpretation.
    documents = ads.headline_excerpt.fillna('')
    vectorizer = TfidfVectorizer(lowercase=True, ngram_range=(1, 2), min_df=1)
    X = vectorizer.fit_transform(documents)
    terms = vectorizer.get_feature_names_out()
    rows, summaries = [], []
    for k in [2, 3, 4]:
        model = KMeans(n_clusters=k, random_state=534, n_init=30).fit(X)
        labels = model.labels_
        for key, cluster in zip(ads.archive_id, labels):
            rows.append({'archive_id': key, 'k': k, 'cluster': int(cluster)})
        for cluster in range(k):
            top = np.argsort(model.cluster_centers_[cluster])[-6:][::-1]
            summaries.append({'k': k, 'cluster': cluster, 'n': int(sum(labels == cluster)),
                              'top_terms': '; '.join(terms[top])})
    save_csv(pd.DataFrame(rows), out / 'text_clusters.csv')
    save_csv(pd.DataFrame(summaries), out / 'text_cluster_terms.csv')

    # A predeclared sensitivity removes the repeated progress slogan. Blank
    # documents stay in the corpus and have zero feature vectors.
    changed = documents.str.replace("You've come a long way, baby", '', regex=False)
    X2 = TfidfVectorizer(lowercase=True, ngram_range=(1, 2)).fit_transform(changed)
    baseline = KMeans(n_clusters=3, random_state=534, n_init=30).fit_predict(X)
    alternative = KMeans(n_clusters=3, random_state=534, n_init=30).fit_predict(X2)
    save_json(out / 'text_sensitivity.json', {
        'n': len(ads), 'k': 3, 'empty_after_slogan_removal': int(changed.str.strip().eq('').sum()),
        'adjusted_rand_index': float(adjusted_rand_score(baseline, alternative)),
        'annotation_status': 'AI-assisted visual coding; no independent second coder',
        'scope': 'Lexical grouping of selected excerpts; no estimate of persuasion or exposure.'})

    fig, ax = plt.subplots(figsize=(8, 4.7))
    labels = [x.replace('_', ' ').capitalize() for x in codes]
    ax.barh(labels[::-1], counts['count'][::-1], color=BLUE)
    ax.set(xlim=(0, 36), xlabel='Selected advertisements (denominator = 36)',
           title='Appeals in a Curated Historical Corpus')
    for i, value in enumerate(counts['count'][::-1]):
        ax.text(value + .4, i, str(value), va='center', color=ORANGE)
    ax.spines[['top', 'right']].set_visible(False)
    save_chart(fig, out, 'ad_appeals')

    cards = []
    for row in ads.itertuples():
        image = os.path.relpath(HERE / row.image_path, out)
        year = 'Year unrecorded' if pd.isna(row.year) else str(int(row.year))
        labels = ', '.join(code.replace('_', ' ') for code in codes if getattr(row, code))
        cards.append(f'<article id="{row.archive_id}"><h2>{row.archive_id}: {year}</h2>'
                     f'<a href="{html.escape(image)}"><img loading="lazy" src="{html.escape(image)}" '
                     f'alt="{html.escape(row.visual_description)}"></a>'
                     f'<p>{html.escape(row.visual_description)}</p><p>Codes: {html.escape(labels)}</p>'
                     f'<p>Language: {html.escape(row.language)}. '
                     f'<a href="{html.escape(row.record_url)}">SRITA catalog record</a>.</p></article>')
    (out / 'ad_gallery.html').write_text('<!doctype html><html lang="en"><meta charset="utf-8">'
        '<meta name="viewport" content="width=device-width,initial-scale=1">'
        '<title>Tobacco Advertising: Historical Evidence</title><style>'
        'body{font:18px/1.5 system-ui;color:#13294B;background:#eadcc9;max-width:1200px;margin:auto;padding:2rem}'
        'main{display:grid;grid-template-columns:repeat(auto-fit,minmax(280px,1fr));gap:2rem}'
        'article{background:white;padding:1rem;border-top:4px solid #FF5F05}img{width:100%;height:340px;object-fit:contain}'
        'h1{line-height:1.2}h2{font-size:1.1rem}a{color:#13294B}</style>'
        '<h1>Tobacco Advertising: Historical Evidence</h1>'
        '<p>36 selected advertisements with critical annotations. Source: Stanford Research into the Impact '
        'of Tobacco Advertising. Original rights remain with their holders. These archive selections do '
        'not measure campaign exposure. Annotations are AI-assisted and have no independent second coder.</p>'
        '<main>' + ''.join(cards) + '</main></html>')


if __name__ == '__main__':
    main(output_path())
