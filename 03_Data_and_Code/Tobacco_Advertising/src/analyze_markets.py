"""Reproduce a historical advertising association and evaluate prediction separately."""
import numpy as np
import pandas as pd
from scipy.stats import linregress
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import Ridge
from sklearn.model_selection import LeaveOneGroupOut
from common import output_path, save_csv, save_json, save_chart, BLUE, ORANGE


def main(out):
    import matplotlib.pyplot as plt
    df = pd.read_csv(out / 'data/trading_areas.csv')
    assert len(df) == 50 and df['rank'].nunique() == 50
    df['recomputed_media_index'] = 100 * df.media_spending_pct / df.population_pct
    x, y = df.media_index.to_numpy(), df.market_share_pct.to_numpy()
    slope, intercept, r, p, se = linregress(x, y)
    X = np.column_stack([np.ones(len(x)), x])
    beta = np.linalg.lstsq(X, y, rcond=None)[0]
    assert np.allclose(beta, [intercept, slope])
    residual = y - X @ beta
    inv = np.linalg.inv(X.T @ X)
    leverage = np.sum((X @ inv) * X, axis=1)
    hc3 = inv @ (X.T @ np.diag((residual / (1 - leverage)) ** 2) @ X) @ inv
    deleted = []
    for i in range(len(df)):
        keep = np.arange(len(df)) != i
        deleted.append(linregress(x[keep], y[keep]).slope)
    stats = {'n': len(df), 'intercept': float(intercept), 'slope': float(slope),
             'pearson_r': float(r), 'r_squared': float(r*r),
             'hc3_slope_se': float(np.sqrt(hc3[1, 1])),
             'slope_per_100_index_points': float(100*slope),
             'leave_one_out_slope_min': float(min(deleted)),
             'leave_one_out_slope_max': float(max(deleted)),
             'reported_intercept': 1.40, 'reported_slope': 0.008, 'reported_r': 0.43,
             'population_pct_sum_in_top50': float(df.population_pct.sum()),
             'source_scope': '1980 media shares; market-share date unspecified in Table 16',
             'interpretation': 'Descriptive association among selected trading areas, not advertising lift.'}
    save_json(out / 'market_regression.json', stats)
    df['fitted_market_share_pct'] = X @ beta
    df['residual_pp'] = residual
    df['leverage'] = leverage
    save_csv(df, out / 'market_fits.csv')
    fig, ax = plt.subplots(figsize=(7.6, 4.7))
    ax.scatter(x, y, c=BLUE, s=30, alpha=.85, label='50 trading areas')
    xx = np.array([x.min(), x.max()])
    ax.plot(xx, intercept+slope*xx, c=ORANGE, label='Descriptive linear fit')
    for area in ['Los Angeles', 'Charlotte', 'Metro N.Y.']:
        row = df.loc[df.area.eq(area)].iloc[0]
        ax.annotate(area, (row.media_index, row.market_share_pct), xytext=(5, 5), textcoords='offset points', fontsize=8)
    ax.set(xlabel='Media index (national per-person benchmark = 100)',
           ylabel='Virginia Slims share of cigarette sales (%)',
           title='Commercial Reach and Brand Share')
    ax.legend(frameon=False); ax.spines[['top', 'right']].set_visible(False)
    save_chart(fig, out, 'market_association')

    # Trading-area code-prefix groups are kept intact. Preprocessing is fitted inside each training fold.
    features = df[['media_index', 'population_pct']]
    records = []
    for train, test in LeaveOneGroupOut().split(features, y, groups=df.region):
        model = make_pipeline(StandardScaler(), Ridge(alpha=10))
        model.fit(features.iloc[train], y[train])
        prediction = model.predict(features.iloc[test])
        for j, estimate in zip(test, prediction):
            records.append({'rank': int(df.iloc[j]['rank']), 'region': int(df.iloc[j]['region']),
                            'observed_pct': float(y[j]), 'predicted_pct': float(estimate),
                            'training_mean_pct': float(y[train].mean())})
    prediction = pd.DataFrame(records).sort_values('rank')
    save_csv(prediction, out / 'market_predictions.csv')
    save_json(out / 'prediction_metrics.json', {
        'split': 'leave one of seven trading-area code prefixes out', 'n': len(prediction),
        'ridge_mae_pp': float(np.mean(abs(prediction.observed_pct-prediction.predicted_pct))),
        'mean_baseline_mae_pp': float(np.mean(abs(prediction.observed_pct-prediction.training_mean_pct))),
        'target': 'historical brand market share, not consumer harm or autonomy'})

    # Split conformal is a computational illustration on a purposive historical
    # sample. Nominal exchangeability coverage is not asserted for future markets.
    rng = np.random.default_rng(534)
    perm = rng.permutation(len(df)); train, cal, test = perm[:30], perm[30:40], perm[40:]
    model = make_pipeline(StandardScaler(), Ridge(alpha=10)).fit(features.iloc[train], y[train])
    scores = np.sort(abs(y[cal] - model.predict(features.iloc[cal])))
    alpha = .20
    rank = int(np.ceil((len(cal)+1)*(1-alpha)))
    q = float(scores[rank-1])
    pred = model.predict(features.iloc[test])
    cover = (y[test] >= pred-q) & (y[test] <= pred+q)
    save_csv(pd.DataFrame({'rank': df.iloc[test]['rank'].to_numpy(), 'observed_pct': y[test],
                         'prediction_pct': pred, 'lower_pct': pred-q, 'upper_pct': pred+q,
                         'covered': cover}), out / 'conformal_intervals.csv')
    save_json(out / 'conformal_summary.json', {
        'training_n':30, 'calibration_n':10, 'test_n':10, 'alpha':alpha,
        'order_statistic_rank':rank, 'radius_pp':q, 'test_coverage':float(cover.mean()),
        'status':'Illustrative split; no future-market coverage claim.'})


if __name__ == '__main__':
    main(output_path())
