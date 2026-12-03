"""Rounding-aware checks of the retained paper; no empirical re-estimation.

Run by path from any directory. Requires NumPy, SciPy, and pypdf.
All transcribed decimal strings retain the printed precision.
"""
import csv
from collections import defaultdict
from decimal import Decimal as D
import hashlib
import json
from pathlib import Path

import numpy as np
from scipy.stats import norm, t
from pypdf import PdfReader

BASE = Path(__file__).resolve().parent
ROOT = BASE.parents[1]
OUT = BASE / 'results' / 'consistency'
PDF = ROOT / '01_Resources/41_Statistical_Claims_and_Decisions/RanaKapsNetessine_WorkingPaper2026.pdf'
EXPECTED_SHA = '8893d5ca22d089763beb120b3bdee40d120ae94beea21e0aff7c9d1e237b9e53'


def read_csv(name):
    with (BASE / name).open(newline='') as f:
        return list(csv.DictReader(f))


def write_csv(name, rows):
    with (OUT / name).open('w', newline='') as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0]), lineterminator='\n')
        w.writeheader()
        w.writerows(rows)


def interval(value):
    """Closed envelope for rounding to nearest last displayed decimal place."""
    value = D(value)
    radius = D(5).scaleb(value.as_tuple().exponent - 1)
    return value - radius, value + radius


def overlap(first, second):
    return max(first[0], second[0]) <= min(first[1], second[1])


def add_intervals(intervals):
    return tuple(sum((x[j] for x in intervals), D(0)) for j in (0, 1))


def absolute_bounds(bounds):
    lo, hi = bounds
    return (D(0) if lo <= 0 <= hi else min(abs(lo), abs(hi)), max(abs(lo), abs(hi)))


def p_bounds(coef_bounds, se_bounds, distribution):
    alo, ahi = absolute_bounds(coef_bounds)
    slo, shi = se_bounds
    if slo <= 0:
        raise ValueError('SE rounding interval must be strictly positive')
    return (float(2 * distribution.sf(float(ahi / slo))),
            float(2 * distribution.sf(float(alo / shi))))


def star_band(stars):
    # Upper endpoints for stars are strictly excluded in the paper.
    return [(0.10, 1.0), (0.05, 0.10), (0.01, 0.05), (0.0, 0.01)][stars]


def compatible_stars(bounds, stars):
    lo, hi = star_band(stars)
    return bounds[1] >= lo and (bounds[0] < hi if stars else bounds[0] <= hi)


def median_mean_bounds(n, minimum, median, maximum):
    """Exact sharp mean bounds given endpoints and conventional sample median, n>=4."""
    if n < 4 or not minimum <= median <= maximum:
        raise ValueError('Require n >= 4 and ordered endpoints/median')
    k = n // 2
    edge = k if n % 2 else k - 1
    return ((edge * minimum + k * median + maximum) / n,
            (minimum + k * median + edge * maximum) / n)


def capacity_checks():
    rows = read_csv('capacity_summaries.csv')
    by = {r['sample']: r for r in rows}
    results = []
    for r in rows:
        n = int(r['count'])
        mean_lo, mean_hi = interval(r['mean_mw'])
        lower = median_mean_bounds(n, *(interval(r[k])[0] for k in
                                        ('minimum_mw', 'median_mw', 'maximum_mw')))[0]
        upper = median_mean_bounds(n, *(interval(r[k])[1] for k in
                                        ('minimum_mw', 'median_mw', 'maximum_mw')))[1]
        results.append(dict(sample=r['sample'], count=n, reported_mean=r['mean_mw'],
                            implied_total=n * D(r['mean_mw']), total_low=n * mean_lo,
                            total_high=n * mean_hi, feasible_mean_low=lower,
                            feasible_mean_high=upper,
                            individual_summary_feasible=overlap((mean_lo, mean_hi), (lower, upper))))
    write_csv('capacity_totals.csv', results)
    a, b, c, d = [next(r for r in results if r['sample'] == x)
                   for x in ('all', 'above_10', 'cloud_above_10', 'third_party_above_10')]
    return dict(
        subset_excess_mw=b['implied_total'] - a['implied_total'],
        smallest_excess_after_rounding_mw=b['total_low'] - a['total_high'],
        excluded_count=a['count'] - b['count'],
        implied_excluded_mean_mw=(a['implied_total'] - b['implied_total']) / (a['count'] - b['count']),
        excluded_mean_interval=[(a['total_low'] - b['total_high']) / (a['count'] - b['count']),
                                (a['total_high'] - b['total_low']) / (a['count'] - b['count'])],
        cloud_third_count_matches=c['count'] + d['count'] == b['count'],
        cloud_third_total_difference_mw=c['implied_total'] + d['implied_total'] - b['implied_total'],
        cloud_third_total_rounding_compatible=overlap(
            (c['total_low'] + d['total_low'], c['total_high'] + d['total_high']),
            (b['total_low'], b['total_high'])),
        all_individual_summary_constraints_pass=all(r['individual_summary_feasible'] for r in results))


def inference_checks(estimates):
    stars = {r['id']: int(r['stars']) for r in read_csv('reported_stars.csv')}
    assert set(stars) == {r['id'] for r in estimates if r['column'] != 'prose'}
    results = []
    for r in estimates:
        if r['id'] not in stars:
            continue
        cb, sb = interval(r['estimate']), interval(r['se'])
        nb = p_bounds(cb, sb, norm)
        tb = p_bounds(cb, sb, t(int(r['clusters']) - 1))
        results.append(dict(id=r['id'], table=r['table'], column=r['column'],
                            estimate=r['estimate'], se=r['se'], stars=stars[r['id']],
                            normal_p=2 * norm.sf(abs(float(r['estimate']) / float(r['se']))),
                            normal_p_low=nb[0], normal_p_high=nb[1],
                            normal_compatible=compatible_stars(nb, stars[r['id']]),
                            t_p_low=tb[0], t_p_high=tb[1],
                            t_compatible=compatible_stars(tb, stars[r['id']])))
    write_csv('stars.csv', results)
    by = {r['id']: r for r in estimates}
    sums = []
    for unit, reported_p in [('mw', '0.75'), ('ratio', '0.41')]:
        terms = [by[f'joint_{unit}_{x}'] for x in ('base', 'utilization', 'outage', 'experience')]
        reported = by[f'joint_all_high_{unit}']
        bounds = add_intervals([interval(r['estimate']) for r in terms])
        rb = interval(reported['estimate'])
        common = max(bounds[0], rb[0]), min(bounds[1], rb[1])
        assert common[0] <= common[1]
        nb = p_bounds(common, interval(reported['se']), norm)
        tb = p_bounds(common, interval(reported['se']), t(int(reported['clusters']) - 1))
        sums.append(dict(unit=unit, component_sum=sum(D(r['estimate']) for r in terms),
                         sum_low=bounds[0], sum_high=bounds[1], reported=reported['estimate'],
                         shared_low=common[0], shared_high=common[1], reported_p=reported_p,
                         normal_p_low=nb[0], normal_p_high=nb[1],
                         normal_p_compatible=overlap(nb, tuple(map(float, interval(reported_p)))),
                         t_p_compatible=overlap(tb, tuple(map(float, interval(reported_p))))))
    write_csv('linear_combinations.csv', sums)
    return dict(coefficients=len(results), normal_incompatible=[r['id'] for r in results if not r['normal_compatible']],
                t_incompatible=[r['id'] for r in results if not r['t_compatible']],
                both_prose_pvalues_compatible=all(r['normal_p_compatible'] and r['t_p_compatible'] for r in sums))


def donor_checks():
    rows = read_csv('donor_diagnostics.csv')
    reported = {'industrial': ['4.498', '2.810', '12.228', '6.0', '0.376'],
                'residential': ['3.504', '2.485', '6.453', '6.0', '0.341']}
    results = []
    for outcome, displayed in reported.items():
        sub = [r for r in rows if r['outcome'] == outcome]
        x = np.array([float(r['pre_rmspe']) for r in sub])
        computed = [np.mean(x), np.median(x), np.quantile(x, .9, method='linear'),
                    np.median([int(r['positive_donors']) for r in sub]),
                    np.median([float(r['largest_weight']) for r in sub])]
        for name, value, printed in zip(['mean_rmspe', 'median_rmspe', 'p90_rmspe', 'median_donors', 'median_largest_weight'], computed, displayed):
            lo, hi = map(float, interval(printed))
            results.append(dict(outcome=outcome, statistic=name, computed=value, reported=printed,
                                compatible=lo - 1e-12 <= value <= hi + 1e-12))
    write_csv('donor_summaries.csv', results)
    invalid = [r['utility'] for r in rows if not overlap(interval(r['largest_weight']),
               (D(1) / int(r['positive_donors']), D(1)))]
    names = {o: {r['utility'] for r in rows if r['outcome'] == o} for o in reported}
    return dict(rows=len(rows), invalid_largest_weights=invalid,
                summary_checks=len(results), all_summary_checks_pass=all(r['compatible'] for r in results),
                industrial_only=sorted(names['industrial'] - names['residential']),
                residential_only=sorted(names['residential'] - names['industrial']))


def duplicate_checks(estimates):
    groups = defaultdict(list)
    for r in estimates:
        groups[(D(r['estimate']), D(r['se']))].append(r['id'])
    images = []
    reader = PdfReader(PDF)
    for page_number, page in enumerate(reader.pages, 1):
        for index, im in enumerate(page.images, 1):
            images.append(dict(pdf_page=page_number, image_index=index, name=im.name,
                               width=im.image.width, height=im.image.height,
                               sha256=hashlib.sha256(im.data).hexdigest()))
    write_csv('embedded_images.csv', images)
    return dict(repeated_coefficient_se_pairs=[{'estimate': str(k[0]), 'se': str(k[1]), 'ids': ids}
                for k, ids in groups.items() if len(ids) > 1],
                embedded_image_count=len(images), unique_image_hashes=len({r['sha256'] for r in images}),
                scope='Exact image payload equality only; curves, confidence intervals, and source data are not numerically reconstructed.')


def sample_checks(estimates):
    models = defaultdict(list)
    for r in estimates:
        if r['column'] != 'prose':
            models[(r['table'], r['column'])].append(r)
    output = []
    for (table, column), rows in models.items():
        pairs = {(int(r['clusters']), int(r['observations'])) for r in rows}
        assert len(pairs) == 1
        g, n = next(iter(pairs))
        recent = any('2022' in r['term'] for r in rows)
        max_quarters = 16 if recent else 24
        output.append(dict(table=table, column=column, utilities=g, observations=n,
                           maximum_post_quarters=max_quarters,
                           feasible_count_bounds=g <= n <= g * max_quarters))
    write_csv('sample_counts.csv', output)
    return dict(model_columns=len(output), all_broad_count_bounds_pass=all(r['feasible_count_bounds'] for r in output),
                eligible_facilities=561, retained_facilities=385, excluded_facilities=561-385,
                retained_fraction=385/561, exact_row_membership_verified=False)


def cross_text_checks():
    # Independent transcription of additional source statements, with PDF locations.
    checks = []
    for name, page, first, second, scale in [
        ('Virginia GW versus Table A1 MW', '13;36', '6.7', '7444.61', D('.001')),
        ('Earlier residential slope versus Table 2', '25;23', '0.28', '0.261', D(1))]:
        a, b = interval(first), tuple(x * scale for x in interval(second))
        checks.append(dict(check=name, pdf_pages=page, first=first, second=second,
                           second_scale=scale, first_low=a[0], first_high=a[1],
                           second_low=b[0], second_high=b[1], compatible=overlap(a, b)))
    write_csv('cross_text.csv', checks)
    cloud_total = sum(D(x) for x in ['9942.40', '5225.20', '5182.81', '4597.73'])
    # If Table A2 includes the same four-owner inventory, it can exceed the >10 MW subset.
    cb = (cloud_total - D('.020'), cloud_total + D('.020'))
    sb = tuple(505 * x for x in interval('49.40'))
    ind_effect = D('.807') * 100 * 456 / 6804
    res_effect = D('.261') * 100 * 456 / 6804
    return dict(virginia_difference_mw=D('7444.61') - 1000 * D('6.7'),
                developer_wald_p_interval=interval('0.101'), developer_wald_below_10_percent=False,
                a2_cloud_total_mw=cloud_total, a3_cloud_total_mw=505 * D('49.40'),
                cloud_totals_intervals_overlap=overlap(cb, sb),
                industrial_reference_effect=ind_effect,
                industrial_baseline_percent=100 * ind_effect / D('67.84'),
                industrial_growth_share_percent=100 * ind_effect / (D('102.14') - D('67.84')),
                industrial_2020_discount_percent=100 * (D('101.31') - D('67.84')) / D('101.31'),
                residential_2020_discount_percent=100 * (D('133.17') - D('123.59')) / D('133.17'),
                residential_reference_effect=res_effect,
                residential_baseline_percent=100 * res_effect / D('123.59'),
                residential_growth_share_percent=100 * res_effect / (D('166.85') - D('123.59')))


def main():
    actual = hashlib.sha256(PDF.read_bytes()).hexdigest()
    if actual != EXPECTED_SHA:
        raise ValueError('Source version changed: recheck transcriptions before running')
    OUT.mkdir(parents=True, exist_ok=True)
    estimates = read_csv('reported_estimates.csv')
    assert len(estimates) == 50 and len({r['id'] for r in estimates}) == 50
    summary = dict(source_sha256=actual, checked_on='2026-12-03',
                   capacity=capacity_checks(), inference=inference_checks(estimates),
                   donors=donor_checks(), cross_text=cross_text_checks(),
                   sample=sample_checks(estimates),
                   duplicates=duplicate_checks(estimates))
    (OUT / 'summary.json').write_text(json.dumps(summary, indent=2, default=str) + '\n')
    print(json.dumps(summary, indent=2, default=str))


if __name__ == '__main__':
    main()
