"""Synthetic choices, retention, experiments, power, and protective media allocation.

All inputs here are teaching assumptions. No values are estimated from the ads,
company report, or health series. The randomization concerns risk communication.
"""
import itertools
import numpy as np
import pandas as pd
from scipy.optimize import linprog
from scipy.special import expit
from scipy.stats import norm
from common import output_path, save_csv, save_json, save_chart, BLUE, ORANGE


def main(out):
    import matplotlib.pyplot as plt
    rng = np.random.default_rng(534)
    # A fully crossed 2x2x2 hypothetical cessation-support choice task.
    # Utility = -0.08*fee + 0.7*human_support + 1.0*easy_exit, relative to no service.
    profiles = []
    for fee, support, exit_easy in itertools.product([0, 10], [0, 1], [0, 1]):
        utility = -.08*fee + .7*support + 1.0*exit_easy
        profiles.append({'monthly_fee_dollars': fee, 'human_support': support,
                         'easy_exit': exit_easy, 'utility': utility,
                         'choice_probability_vs_outside': expit(utility), 'synthetic': True})
    save_csv(pd.DataFrame(profiles), out / 'synthetic_choice_profiles.csv')

    # End-of-year contribution, conditional continuation r, ten years, 5% discount.
    # r represents continuation, not welfare or addiction itself.
    retention = []
    for r in [.60, .80, .95]:
        value = sum(100 * r**t / 1.05**t for t in range(1, 11))
        retention.append({'continuation_probability': r, 'annual_margin_dollars': 100,
                          'discount_rate': .05, 'years': 10, 'present_value_dollars': value,
                          'synthetic': True})
    save_csv(pd.DataFrame(retention), out / 'synthetic_retention.csv')

    # Randomized comprehension study. A protective explanation is assigned with
    # probability 1/2; outcomes are simulated correct answers, not smoking uptake.
    n = 800
    treatment = np.repeat([0, 1], n//2); rng.shuffle(treatment)
    u = rng.uniform(size=n)
    outcome0, outcome1 = (u < .55).astype(int), (u < .65).astype(int)
    observed = np.where(treatment == 1, outcome1, outcome0)
    experiment = pd.DataFrame({'person': np.arange(n), 'treatment': treatment,
                               'correct': observed, 'synthetic': True})
    save_csv(experiment, out / 'synthetic_experiment.csv')
    means = experiment.groupby('treatment').correct.mean()
    estimate = float(means[1]-means[0])
    se = float(np.sqrt(sum(means[g]*(1-means[g])/(n/2) for g in [0, 1])))
    save_json(out / 'synthetic_experiment_summary.json', {
        'n': n, 'n_per_arm': n//2, 'true_probability_difference': .10,
        'estimated_difference': estimate, 'normal_se': se,
        'normal_interval_95': [estimate-1.96*se, estimate+1.96*se], 'synthetic': True})

    # Prospective normal-approximation power for a prespecified 5-point effect.
    # No observed-power calculation and no substitution of nonrejection for safety.
    power = []
    for per_arm in [100, 400, 1600]:
        p0, p1 = .55, .60
        se_alt = np.sqrt((p0*(1-p0)+p1*(1-p1))/per_arm)
        critical = norm.ppf(.975)
        noncentrality = (p1-p0)/se_alt
        value = norm.sf(critical-noncentrality)+norm.cdf(-critical-noncentrality)
        power.append({'per_arm': per_arm, 'effect_pp': 5, 'alpha': .05,
                      'normal_approx_power': value, 'synthetic': True})
    save_csv(pd.DataFrame(power), out / 'synthetic_power.csv')

    # Synthetic DiD: the treated group has its own untreated trend. A 4-point
    # protective effect and a 3-point differential trend generate a 7-point DiD.
    did = pd.DataFrame({'group': ['comparison', 'comparison', 'treated', 'treated'],
                        'post': [0, 1, 0, 1], 'untreated_rate': [.40, .42, .50, .55],
                        'treatment_effect': [0, 0, 0, .04],
                        'synthetic': True})
    did['correct_rate'] = did.untreated_rate + did.treatment_effect
    save_csv(did, out / 'synthetic_did.csv')
    did_estimate = (.59-.50)-(.42-.40)
    save_json(out / 'synthetic_did_summary.json', {
        'did': did_estimate, 'true_effect': .04, 'differential_untreated_trend': .03,
        'identity_checked': bool(np.isclose(did_estimate, .04+.03)), 'synthetic': True})

    # Protective outreach, four channels. Benefits are hypothetical additional
    # people who understand risk per $1,000, with nonoverlap and constant returns.
    channels = pd.DataFrame({'channel': ['clinics', 'libraries', 'adult_education', 'local_radio'],
                              'benefit_per_1000': [20, 15, 24, 10],
                              'capacity_1000': [8, 8, 5, 10],
                              'underserved': [1, 1, 0, 0]})
    records = []
    for minimum in [0, 16]:
        solution = linprog(-channels.benefit_per_1000.to_numpy(),
            A_ub=np.array([np.ones(4), -channels.underserved.to_numpy()]),
            b_ub=[20, -minimum], bounds=list(zip(np.zeros(4), channels.capacity_1000)), method='highs')
        assert solution.success
        for row, spend in zip(channels.itertuples(), solution.x):
            records.append({'minimum_underserved_1000': minimum, 'channel': row.channel,
                            'spend_1000': spend, 'expected_additional_people': spend*row.benefit_per_1000,
                            'synthetic': True})
    save_csv(channels.assign(synthetic=True), out / 'synthetic_allocation_inputs.csv')
    allocation = pd.DataFrame(records)
    save_csv(allocation, out / 'synthetic_allocations.csv')
    fig, ax = plt.subplots(figsize=(7, 4))
    ax.plot([r['continuation_probability'] for r in retention],
            [r['present_value_dollars'] for r in retention], marker='o', color=BLUE)
    ax.set(xlabel='Conditional annual continuation probability', ylabel='Firm present value ($)',
           title='Synthetic Retention Value: $100 Annual Margin, Ten Years')
    ax.spines[['top', 'right']].set_visible(False); save_chart(fig, out, 'synthetic_retention')


if __name__ == '__main__':
    main(output_path())
