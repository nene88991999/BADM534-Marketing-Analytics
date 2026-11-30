"""Describe a frozen convenience sample and reconcile three observed bags."""
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.metrics import silhouette_score
from sklearn.preprocessing import StandardScaler
from common import DATA, money, read_json, write_csv, write_json


def main(out):
    menus = pd.DataFrame(read_json(DATA/'observed/menu_snapshot.json')['records'])
    menus['local_date'] = pd.to_datetime(menus.observed_at, utc=True).dt.tz_convert(
        'America/Chicago').dt.date.astype(str)
    assert menus.restaurant_id.is_unique
    assert len(menus) == 30
    assert menus.loc[menus.status.eq('closed'), 'delivery_fee'].isna().all()
    available = menus.loc[menus.status.eq('fees_displayed')].copy()
    summary = dict(sampled_menus=len(menus), displayed_fees=len(available),
        closed_menus=int(menus.status.eq('closed').sum()),
        delivery_min=float(available.delivery_fee.min()),
        delivery_median=float(available.delivery_fee.median()),
        delivery_max=float(available.delivery_fee.max()))
    write_csv(menus, out/'data/menus.csv')
    counts = available.groupby('service_rate_percent').size().reset_index(name='menus')
    counts['denominator'] = len(available)
    write_csv(counts, out/'service_rates.csv')

    # Descriptive OLS: fee differences across selected menus, without causal SEs.
    x = np.column_stack([np.ones(len(available)), available.service_rate_percent])
    beta = np.linalg.lstsq(x, available.delivery_fee, rcond=None)[0]
    summary['ols_delivery_on_service_rate'] = dict(intercept=float(beta[0]),
        usd_per_percentage_point=float(beta[1]), n=len(available),
        interpretation='Descriptive association within the selected menus')

    # Standardize two distinct dimensions. The cap is collinear with the rate.
    z = StandardScaler().fit_transform(available[['delivery_fee', 'service_rate_percent']])
    evaluations = []
    for k in (2, 3, 4):
        fitted = KMeans(n_clusters=k, n_init=20, random_state=534).fit(z)
        evaluations.append(dict(k=k, silhouette=silhouette_score(z, fitted.labels_)))
    write_csv(pd.DataFrame(evaluations), out/'cluster_sensitivity.csv')
    labels = KMeans(n_clusters=3, n_init=20, random_state=534).fit_predict(z)
    available['cluster_raw'] = labels
    centers = available.groupby('cluster_raw')[['service_rate_percent', 'delivery_fee']].mean()
    mapping = {label: i+1 for i, label in enumerate(centers.sort_values(
        ['service_rate_percent', 'delivery_fee']).index)}
    available['cluster'] = available.cluster_raw.map(mapping)
    write_csv(available.drop(columns='cluster_raw'), out/'menu_clusters.csv')
    write_csv(available.groupby('cluster').agg(menus=('name', 'size'),
        delivery_mean=('delivery_fee', 'mean'), service_rate_mean=('service_rate_percent', 'mean'))
        .reset_index(), out/'cluster_summary.csv')

    bags = pd.DataFrame(read_json(DATA/'observed/bag_snapshot.json')['records'])
    totals = []
    for r in bags.itertuples():
        assert money(r.subtotal) == money(10.49)*r.quantity
        totals.append(float(money(r.subtotal)+money(r.delivery_fee)+money(r.service_fee)))
    bags['computed_pretax_pretip_amount'] = totals
    bags['mandatory_fees'] = bags.delivery_fee + bags.service_fee
    write_csv(bags, out/'bag_decomposition.csv')
    low, high = bags.loc[bags.quantity.eq(4)].iloc[0], bags.loc[bags.quantity.eq(5)].iloc[0]
    summary['threshold_comparison'] = dict(additional_food_usd=float(money(high.subtotal-low.subtotal)),
        fee_reduction_usd=float(money(low.mandatory_fees-high.mandatory_fees)),
        additional_pretax_pretip_usd=float(money(high.computed_pretax_pretip_amount-
            low.computed_pretax_pretip_amount)))
    historical = read_json(DATA/'transcribed/palenque_example.json')
    components = historical['amounts_usd']
    total = sum(money(v) for v in components.values())
    assert total == money('16.57')
    summary['historical_example'] = dict(total=float(total),
        mandatory_fees=float(money(components['delivery_fee'])+money(components['other_fees'])),
        extra_fee_usd=components['other_fees'], status=historical['evidence_status'])
    write_json(out/'observed_summary.json', summary)
