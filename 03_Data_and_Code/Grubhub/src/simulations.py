"""Synthetic experiments, prediction, choice, CLV, and adaptive allocation.

Every row generated here is simulated. No parameter estimates Grubhub behavior.
"""
import numpy as np
import pandas as pd
from scipy.special import expit
from scipy.stats import norm
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import brier_score_loss, roc_auc_score
from sklearn.model_selection import train_test_split
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler
from common import write_csv, write_json


def main(out):
    rng = np.random.default_rng(534)
    n = 1600
    urgency = rng.integers(0, 2, n)
    budget = rng.uniform(15, 50, n)
    delayed = np.zeros(n, dtype=int)
    # Equal allocation within urgency strata, up to one participant when odd.
    for group in (0, 1):
        indices = np.flatnonzero(urgency == group)
        rng.shuffle(indices)
        delayed[indices[:len(indices)//2]] = 1
    p_complete = expit(-0.2 + .7*urgency + .3*delayed + .025*(budget-30))
    p_understand = expit(1.8 - .9*delayed - .5*urgency)
    complete = rng.binomial(1, p_complete)
    understand = rng.binomial(1, p_understand)
    frame = pd.DataFrame(dict(participant=np.arange(n), urgency=urgency,
        budget_usd=budget, delayed=delayed, completed=complete, understood_total=understand))
    frame['synthetic'] = True
    write_csv(frame, out/'synthetic/experiment.csv')
    estimates = []
    for outcome in ['completed', 'understood_total']:
        strata = []
        for group in (0, 1):
            block = frame.loc[frame.urgency.eq(group)]
            a = block.loc[block.delayed.eq(1), outcome]
            b = block.loc[block.delayed.eq(0), outcome]
            weight = len(block)/n
            strata.append((weight*(a.mean()-b.mean()),
                           weight**2*(a.var(ddof=1)/len(a)+b.var(ddof=1)/len(b))))
        effect = sum(s[0] for s in strata)
        se = np.sqrt(sum(s[1] for s in strata))
        estimates.append(dict(outcome=outcome, effect_pp=100*effect, se_pp=100*se,
            lower_pp=100*(effect-1.96*se), upper_pp=100*(effect+1.96*se),
            n_assigned=n, synthetic=True))
    write_csv(pd.DataFrame(estimates), out/'synthetic/experiment_effects.csv')
    # Prospective normal-approximation planning, not power inferred from a p-value.
    n_arm = int(np.ceil(2*.5*.5*(norm.ppf(.975)+norm.ppf(.8))**2/.05**2))
    write_json(out/'synthetic/power_plan.json', dict(effect_pp=5, alpha=.05,
        target_power=.8, conservative_baseline=.5, participants_per_arm=n_arm,
        total=2*n_arm, attrition_allowance=0, approximation='Two independent binary proportions'))

    train, test = train_test_split(frame, test_size=.3, random_state=534,
        stratify=frame.delayed)
    features = ['urgency', 'budget_usd', 'delayed']
    model = make_pipeline(StandardScaler(), LogisticRegression(max_iter=1000))
    model.fit(train[features], train.completed)
    predicted = model.predict_proba(test[features])[:, 1]
    baseline = np.full(len(test), train.completed.mean())
    write_json(out/'synthetic/prediction.json', dict(train_n=len(train), test_n=len(test),
        auc=float(roc_auc_score(test.completed, predicted)),
        brier=float(brier_score_loss(test.completed, predicted)),
        baseline_brier=float(brier_score_loss(test.completed, baseline)),
        features=features, synthetic=True))

    # A conjoint-style utility illustration; coefficients are specified, not estimated.
    profiles = pd.DataFrame([
        dict(profile='Transparent standard', total_usd=25, minutes=40, early=1, easy_exit=1),
        dict(profile='Transparent fast', total_usd=29, minutes=25, early=1, easy_exit=1),
        dict(profile='Late disclosure', total_usd=25, minutes=40, early=0, easy_exit=0)])
    profiles['utility'] = -.15*profiles.total_usd-.03*profiles.minutes+.8*profiles.early+.6*profiles.easy_exit
    shares = np.exp(profiles.utility-profiles.utility.max())
    profiles['hypothetical_choice_share'] = shares/shares.sum()
    write_csv(profiles, out/'synthetic/choice_profiles.csv')

    # Separate intentional continuation from failed exit in a finite monthly horizon.
    rows = []
    for monthly_failed_exit in (0, .05, .10, .20):
        willing, trapped, margin_pv, unwanted_pv = 1., 0., 0., 0.
        for month in range(1, 13):
            request_exit = willing*.15
            willing *= .85
            trapped = trapped*.5 + request_exit*monthly_failed_exit
            discount = 1.01**month
            margin_pv += 4*(willing+trapped)/discount
            unwanted_pv += 9.99*trapped/discount
        rows.append(dict(failed_exit_probability=monthly_failed_exit,
            firm_margin_pv_usd=margin_pv, unwanted_charges_pv_usd=unwanted_pv,
            horizon_months=12, synthetic=True))
    write_csv(pd.DataFrame(rows), out/'synthetic/retention.csv')

    # Adaptive policies allocate a synthetic cohort using known scenario means.
    # Policy evaluation uses a fresh stream, separate from estimation above.
    allocation = []
    true_completion = np.array([.50, .57])
    true_understanding = np.array([.85, .65])
    for policy in ('conversion_only', 'comprehension_constraint'):
        successes, trials = np.ones(2), np.full(2, 2.)
        counts, informed = np.zeros(2, dtype=int), 0
        policy_rng = np.random.default_rng(834)
        for t in range(1000):
            eligible = np.array([0, 1]) if policy == 'conversion_only' else np.array([0])
            # The constraint uses imposed known comprehension means >= .80.
            if policy_rng.random() < .1:
                arm = policy_rng.choice(eligible)
            else:
                arm = eligible[np.argmax((successes/trials)[eligible])]
            purchase = policy_rng.binomial(1, true_completion[arm])
            informed += policy_rng.binomial(1, true_understanding[arm])
            successes[arm] += purchase; trials[arm] += 1; counts[arm] += 1
        allocation.append(dict(policy=policy, delayed_assignments=int(counts[1]),
            participants=1000, understood_total=informed,
            expected_completion=float(counts@true_completion/1000),
            expected_understanding=float(counts@true_understanding/1000), synthetic=True))
    write_csv(pd.DataFrame(allocation), out/'synthetic/adaptive_allocation.csv')
