"""Check documentary anchors, independent calculations, and output consistency."""
import hashlib
import json
import numpy as np
import pandas as pd
from PIL import Image
from common import DATA, HERE, output_path, save_json


def main(out):
    manifest = json.loads((HERE / 'source_manifest.json').read_text())['sources']
    for item in manifest:
        assert hashlib.sha256((HERE/item['path']).read_bytes()).hexdigest() == item['sha256'], item['path']
    ads = pd.read_csv(out/'data/ads.csv')
    assert len(ads) == ads.archive_id.nunique() == 36
    assert ads.year.isna().sum() == 10
    assert ads.groupby('stratum').size().eq(12).all()
    for row in ads.itertuples():
        with Image.open(HERE/row.image_path) as im:
            im.verify()
    counts = pd.read_csv(out/'ad_code_counts.csv').set_index('code')
    assert counts['count'].equals(ads[counts.index].sum().rename('count'))
    assert counts.loc['visible_warning', 'count'] == 15

    df = pd.read_csv(out/'data/trading_areas.csv')
    # Independent centered-moments formula, using the printed table's precision.
    x, y = df.media_index, df.market_share_pct
    slope = ((x-x.mean())*(y-y.mean())).sum()/((x-x.mean())**2).sum()
    intercept = y.mean()-slope*x.mean()
    fit = json.loads((out/'market_regression.json').read_text())
    assert np.isclose(fit['slope'], slope)
    assert round(slope, 3) == .008 and round(intercept, 2) == 1.40
    assert round(x.corr(y), 2) == .43
    assert df.loc[df['rank'].eq(1), 'media_index'].item() == 89
    assert df.loc[df['rank'].eq(50), 'market_share_pct'].item() == 1.21
    prediction = pd.read_csv(out/'market_predictions.csv')
    assert prediction['rank'].nunique() == 50
    for group in sorted(df.region.unique()):
        expected = df.loc[df.region.ne(group), 'market_share_pct'].mean()
        assert np.allclose(prediction.loc[prediction.region.eq(group), 'training_mean_pct'], expected)

    media = json.loads((out/'media_summary.json').read_text())
    assert (media['listed_womens_pages'], media['reported_womens_pages'],
            media['unallocated_womens_pages']) == (292, 308, 16)
    assert media['matched_magazines'] == 17
    mortality = pd.read_csv(out/'data/mortality.csv')
    female = mortality.loc[mortality.sex.eq('Female') & mortality.race.eq('All')].set_index('year')
    assert female.deaths_per_100000.idxmax() == 2002
    assert female.loc[2002, 'deaths_per_100000'] == 41.60
    assert female.loc[2017, 'deaths_per_100000'] == 30.64
    assert json.loads((out/'health_summary.json').read_text())['campaign_attributable_deaths'] is None
    choices = pd.read_csv(out/'synthetic_choice_profiles.csv')
    assert len(choices) == 8 and choices.synthetic.all()
    assert np.isclose(choices.iloc[0].choice_probability_vs_outside, .5)
    clv = pd.read_csv(out/'synthetic_retention.csv')
    for row in clv.itertuples():
        ratio = row.continuation_probability/1.05
        assert np.isclose(row.present_value_dollars, 100*ratio*(1-ratio**10)/(1-ratio))
    allocation = pd.read_csv(out/'synthetic_allocations.csv')
    for minimum, group in allocation.groupby('minimum_underserved_1000'):
        assert np.isclose(group.spend_1000.sum(), 20)
        assert group.loc[group.channel.isin(['clinics', 'libraries']), 'spend_1000'].sum() >= minimum
    save_json(out/'verification.json', {'status':'passed', 'frozen_inputs':len(manifest),
        'ads':36, 'trading_areas':50, 'magazine_profiles':20,
        'checks':['SHA-256 inputs', 'image decoding', 'table anchors', 'independent OLS moments',
                  'held-out baseline construction', 'unreconciled source total retained',
                  'government table anchors', 'synthetic closed-form CLV', 'allocation constraints'],
        'interpretation':'Execution and documentary consistency; no claim of independent annotation or causal identification.'})
    print('Passed source, calculation, and output checks.')


if __name__ == '__main__':
    main(output_path())
