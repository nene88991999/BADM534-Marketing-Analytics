# Grubhub: Fees, Exit, and Consumer Agency

A delivery platform can increase completed orders by changing when customers learn the full price. It can also increase subscription revenue by making cancellation difficult. The managerial question is whether either gain reflects a service that customers value or a choice they would revise under clearer information and easier exit. A conversion model records a completed transaction. A moral assessment asks what reasons justify the process that produced it.

The Grubhub record connects those questions to a concrete interface. A complaint filed in December 2024 alleged that mandatory charges were disclosed late and that subscription cancellation required repeated steps. A stipulated order entered later that month imposed disclosure and cancellation requirements. The defendants neither admitted nor denied the allegations, apart from jurisdictional facts. The historical record therefore supplies allegations, selected supporting materials, and an enforceable order with distinct evidentiary roles [(FTC and Illinois, 2024, paragraphs 47–56 and 78–86; U.S. District Court, 2024, finding 4 and sections I and VI)](https://www.ftc.gov/system/files/ftc_gov/pdf/013_2024-12-31_grubhub_stipulated_order.pdf).

![Historical allegations, court requirements, and current observations answer different questions. A temporal sequence does not identify the effect of the order.](../figures/M09_grubhub_evidence.png)

## The Price a Customer Compares

The complaint reproduces one checkout example with a USD 7.00 food subtotal, a USD 2.49 delivery fee, USD 5.00 in other fees, USD 1.29 tax, and a USD 0.79 tip. The total is USD 16.57. Mandatory delivery-related fees sum to USD 7.49, approximately three times the advertised USD 2.49 delivery fee. The additional USD 5.00 measures a difference between the advertised fee and the full mandatory fee in this example. A welfare-loss calculation would additionally require a relevant alternative, the value of delivery, and the customer's response to complete information [(FTC and Illinois, 2024, Figure 5 and paragraph 47)](https://www.ftc.gov/system/files/ftc_gov/pdf/2024-12-17-GrubhubComplaint.pdf).

![One complaint example decomposes the advertised fee, additional fees, and full payment. Amounts are USD. The payment total does not measure welfare loss.](../figures/M09_grubhub_fees.png)

The timing of information matters because a customer invests effort before reaching the payment decision. Searching for a restaurant, choosing dishes, and coordinating an order can make restarting costly. The complaint describes a reported test that split the delivery charge into delivery and service components while keeping total fees unchanged. It quotes an internal claim of increased conversion, without releasing the underlying assignments, sample, effect estimate, or uncertainty. That claim motivates an experiment on presentation; it supplies no independently reproducible causal magnitude [(FTC and Illinois, 2024, paragraphs 50–56)](https://www.ftc.gov/system/files/ftc_gov/pdf/2024-12-17-GrubhubComplaint.pdf).

An analyst should specify the information available at each decision. A fee seen before restaurant selection can support comparison. The same fee revealed after an order has been assembled arrives after the customer has incurred search costs. A final opportunity to decline the purchase does not erase those costs or establish that the earlier presentation respected informed choice.

## Current Menus and the Observation Unit

The current sample contains the first 30 restaurant listings displayed for delivery to a public library address in Chicago on November 29, 2026, local time. The browser was logged out and used the immediate-delivery setting. Twenty-nine menus displayed fees; one restaurant was closed and remains in the data with missing fees. Platform ranking, one address, and one collection time define a convenience sample. All sample summaries refer to those menus.

Among the 29 available menus, the median displayed delivery fee is USD 1.49, with a range from USD 0.99 to USD 4.00. Twenty-five display a 16% service rate, three display 10%, and one displays 12.5%. Delivery fees and service percentages were visible before constructing a basket. Each available menu also displayed a USD 50 fee-waiver threshold. These observations support an assessment of the current sampled interface and qualify any attempt to carry the historical allegation forward unchanged.

A missing fee for a closed restaurant has a different meaning from a displayed zero fee. Replacing missing values with zero would mechanically lower the sample average. Dropping the closed restaurant without recording it would hide an availability condition. The pipeline retains the 30-menu frame and states the 29-menu denominator for fee summaries.

## A Threshold and an Additional Purchase

Three public bag observations at a separate pilot restaurant use quantities one, four, and five of the same USD 10.49 item. Their food subtotals are USD 10.49, 41.96, and 52.45. Charged delivery and service fees sum to USD 4.48, 8.70, and zero. Final checkout required an account, so taxes, tips, and final checkout totals remain unobserved. The sums below are food plus charged fees before tax and tip.

| Quantity | Food Subtotal | Charged Fees | Food Plus Fees |
| --- | ---: | ---: | ---: |
| 1 | 10.49 | 4.48 | 14.97 |
| 4 | 41.96 | 8.70 | 50.66 |
| 5 | 52.45 | 0.00 | 52.45 |

The additional pretax expenditure from moving from four to five items is

$$
\Delta P=\Delta B-\Delta F=10.49-8.70=1.79,
$$

where $B$ is the food subtotal and $\Delta F$ is the reduction in charged fees, both in USD. The fifth item adds USD 10.49 of food while the waiver saves USD 8.70 in fees. A customer who values the extra food above USD 1.79, after accounting for any additional tax and other consequences, may benefit from the larger basket. A customer who buys unwanted food merely to reach the threshold may have a different experience. The bag records establish the budget comparison; customer valuation and behavior require further evidence.

![Three actual pilot bags, before tax and tip. Moving from four to five items raises the food subtotal by USD 10.49 and the food-plus-fees amount by USD 1.79.](../figures/M09_grubhub_bags.png)

The smallest bag also demonstrates why posted percentages should be checked against displayed amounts. Sixteen percent of USD 10.49 is approximately USD 1.68, while the bag displayed a USD 2.49 service charge. The exact minimum-charge rule was not established. Above the threshold, the interface displayed a crossed-out USD 8.39 service charge despite a menu header describing a USD 8 cap. Charged service fees were zero in that observation. Preserve the header, crossed-out amount, and charged amount as separate fields; a cleaning rule that forces them to agree would erase useful information.

## Regression and Segmentation

A descriptive regression relates the delivery fee to the service percentage across the 29 available menus. Its slope is approximately −0.186 USD per percentage point. Restaurants with higher displayed service percentages tend to display lower delivery charges in this selected sample. Changing a service rate is a different intervention: restaurant contracts, delivery conditions, and selection may determine both components. The coefficient does not estimate how a restaurant's total price would respond to a policy change.

Clustering groups the same menus using standardized delivery fees and service percentages. Standardization gives each dimension equal variance in the distance calculation. The cap is omitted because it is exactly proportional to the service percentage in this snapshot; including both would count the same variation twice. Three clusters contain 3, 15, and 11 menus. The code also reports two- and four-cluster alternatives so that the grouping can be assessed against a reasonable change in resolution.

![Three clusters of 29 available menu fee schedules. Repeated fee profiles overlap. Clusters summarize displayed charges and do not identify customer types or harm.](../figures/M09_grubhub_clusters.png)

A price cluster can guide comparison or further collection. It supplies no evidence that a particular customer paid the displayed amount, misunderstood it, or experienced harm. The commercially convenient act of naming a cluster should not turn an observed fee profile into a psychological diagnosis.

## Text as Institutional Evidence

Fourteen complaint paragraphs were selected for their discussion of fee disclosure, membership representation, and exit friction. TF–IDF retrieval identifies passages related to fees or cancellation, and k-means groups their language. Explicit teaching annotations provide a comparison. The unit is a paragraph selected by the instructor from a document assembled by plaintiffs. Corpus frequencies describe that selection process; they do not measure the prevalence of misleading transactions.

Close reading supplies the institutional mechanism that a word count can miss. A repeated cancellation button may represent an offer, a confirmation, or an unresolved exit request. The complaint describes three cancellation-button clicks within a six-click flow and contrasts this with one- or two-click enrollment. A present-day conclusion would require observing the present-day process. The current public collection contains no subscribed account and therefore does not measure current cancellation friction [(FTC and Illinois, 2024, paragraphs 79–85)](https://www.ftc.gov/system/files/ftc_gov/pdf/2024-12-17-GrubhubComplaint.pdf).

The source is itself an institutional artifact. Plaintiffs select incidents and passages to support pleaded claims; a platform selects fields to support transactions; an analyst selects outcomes to evaluate a design. Trace those choices before treating a table as a complete account of the consumer's experience. An independent coder, a contrary passage, or a consumer interview can reveal a consequential omission that an internally consistent classification leaves untouched.

## A Randomized Comparison of Disclosure

An independent interface experiment can hold the restaurant, order, and final price fixed while randomizing early or delayed disclosure. The estimand is the average effect of assignment on an outcome measured for every assigned participant. Completion and understanding answer different questions. Conditioning on completed purchases changes the population after treatment and can introduce selection through budgets, urgency, or willingness to tolerate the interface.

![Purchase completion is affected by disclosure timing and prior needs. Restricting attention to purchasers can create selection even under randomized assignment.](../figures/M09_grubhub_selection.png)

The synthetic example generates 1,600 participants, records budget and urgency before assignment, and balances disclosure timing within urgency strata. Completion probabilities increase with urgency, budget, and delayed disclosure. Understanding probabilities decrease with urgency and delayed disclosure. These probabilities are specified teaching assumptions. Each participant supplies both outcomes, including those who decline to purchase.

The estimated delayed-minus-early completion effect is 2.90 percentage points, with a 95% interval from −1.86 to 7.66. The understanding effect is −15.31 points, with an interval from −19.48 to −11.15. The completion comparison is imprecise and cannot establish an economically negligible effect. The understanding comparison reveals a different consequence under the simulation's assumptions. Both outcomes belong in the evaluation.

![Synthetic experiment with 1,600 participants. Points are stratified differences in means; bars are 95% normal intervals. Completion and understanding have different interpretations.](../figures/M09_grubhub_experiment.png)

Prospective planning asks how many observations are needed to distinguish a meaningful effect from sampling variation. Using a conservative binary-outcome variance, a two-sided 5% test and 80% power for a five-percentage-point difference require approximately 1,570 participants per arm before attrition. The supplied simulation is smaller. A sample size chosen for convenience should not be converted into a claim that an unresolved difference is harmless.

## Prediction, Choice, and Retained Revenue

A logistic model predicts synthetic completion using budget, urgency, and assigned interface. Preprocessing is fitted on 1,120 training participants and evaluated on 480 held-out participants. The Brier score is 0.227, compared with 0.237 for a constant prediction based on the training completion rate. Improved prediction can help anticipate transactions while leaving the purpose of increasing them unresolved. Understanding, successful exit, and unwanted spending are different outcomes.

A conjoint-style illustration specifies utility for total price, delivery time, early disclosure, and easy exit. The coefficients are supplied preferences, and the resulting choice shares are conditional calculations. In a real conjoint design, ask whether respondents understand the fee structure, whether the outside option is credible, and whether the task makes future cancellation burdens visible. A well-fitted choice model inherits the alternatives and attributes the researcher decided to present.

Retention presents a further problem. Suppose a synthetic subscriber requests exit with probability 0.15 each month, a fraction of requests fail, and half of previously trapped subscribers leave in the following month. Monthly margin is USD 4, unwanted subscription charges are USD 9.99, and the discount rate is 1% per month over twelve months. Increasing the initial failure probability from zero to 20% raises expected firm margin from USD 18.57 to 19.82 per initial subscriber. It also creates USD 3.14 in discounted unwanted charges. The difference follows from the specified transition process; it is not an estimate of Grubhub's retention or harm.

![Synthetic retention model per initial subscriber over twelve months. Higher failure of requested exit raises firm margin and unwanted charges under the stated transition process.](../figures/M09_grubhub_retention.png)

The economic question concerns the source of retained revenue. Continued payment can arise from valued service, a deliberate change of mind, forgetfulness, or an unsuccessful request to stop. A database that records only active subscriptions combines those states. Predictive accuracy within that database cannot supply the missing distinction.

## Adaptive Allocation and the Objective

The adaptive illustration considers two synthetic interfaces with completion probabilities 0.50 and 0.57 and understanding probabilities 0.85 and 0.65. A conversion policy explores randomly 10% of the time and otherwise favors the interface with the higher estimated completion rate. In the fixed-seed run, 941 of 1,000 assignments receive delayed disclosure. Expected completion is 56.59%, and expected understanding is 66.18% under the supplied probabilities.

A second policy restricts eligibility to interfaces whose supplied understanding probability reaches 0.80. It assigns everyone to early disclosure, with expected completion 50% and understanding 85%. The threshold is an illustrative policy choice, and the understanding probabilities are assumed known. An actual policy would need separately measured comprehension and uncertainty before claiming that a threshold protects consumers. The comparison makes the governing objective explicit: optimization can magnify the consequences of an inadequately defended goal.

## Maxims, Objections, and Feasible Alternatives

Consider a maxim permitting a firm to defer a mandatory charge until after customers have invested effort whenever doing so increases conversion. The factual premise concerns information timing and its consequences. The normative premise concerns the authority customers should have to compare alternatives and act on their reasons. Treating their predictable reluctance to restart as an opportunity to extract agreement can conflict with respect for persons as ends, particularly when the practice depends on their incomplete understanding [(Kant, 1785, 4:429)](https://www.earlymoderntexts.com/assets/pdfs/kant1785.pdf).

A Scanlonian assessment compares the strongest individual objections to alternative principles. A person with little money or time can object to a rule that makes an avoidable informational burden a condition of shopping. A subscriber can object to an unresolved request to stop paying. A delivery worker, restaurant owner, or other person dependent on the service may object to a rule that prevents recovery of necessary costs. Those considerations favor examining an available alternative: disclose mandatory fees early, explain their purpose, and provide an accessible exit. The firm's conversion gain alone does not answer the consumer's objection [(Scanlon, 1998, chapter 5)](https://www.hup.harvard.edu/books/9780674004238).

![A moral argument connects an empirical premise, a normative premise, an individual objection, and a feasible alternative. The judgment remains responsive to evidence about the practice.](../figures/M09_grubhub_reasons.png)

The current menu observations matter to this argument. Early disclosure directly addresses part of the informational objection. A genuine fee waiver can benefit a customer who already intends to purchase a qualifying basket. Neither observation establishes every customer's understanding, but both change the empirical premise. Critical analysis earns its conclusion by responding to relevant evidence, including evidence favorable to the firm.

The resulting judgment uses “ought” with an explicit reason: a platform ought to disclose mandatory costs at a stage that supports comparison and honor a customer's request to leave, because avoidable search and exit burdens require a justification to the people who bear them. Fee levels, the cost of service, and the particular interface remain subjects for evidence. Moral scrutiny can motivate proportionate investigation before a national harm total is estimated.

## Legal Requirements and a Classroom Decision

The December 31, 2024 order requires disclosure of additional mandatory fees on pages referencing the specific cost of delivery from a restaurant, subject to stated exclusions for government charges and optional tips. It also requires disclosure when selected items are displayed and a cancellation mechanism at least as easy to find and use as enrollment. Those are obligations imposed in this case. A separate April 16, 2026 advance notice solicited comments on food-delivery fees; that notice itself created no final rule [(U.S. District Court, 2024, sections I and VI; FTC, 2026)](https://www.federalregister.gov/documents/2026/04/16/2026-07473/rule-on-unfair-or-deceptive-fees-in-online-food-delivery-services).

Compare three proposed actions: retain the current design while collecting better evidence, require clearer information and easier exit, or restrict a pricing practice more broadly. Identify the personal burden each action addresses, the evidence supporting its premise, and the evidence that could change the judgment. Distinguish the legal requirement from the independently defended moral reason. The [class activity](../../07_Labs/Grubhub/README.md) supplies the historical amount, current bag comparison, and competing stakeholder arguments.

## Replicable Python

Run `python src/run.py` from [the case directory](../../03_Data_and_Code/Grubhub/README.md) after installing the pinned requirements. The programs load the frozen sources, retain unavailable fields, reproduce the observed calculations, generate explicitly synthetic examples, and independently check the reported results. Complete programs follow.

<!-- PYTHON_PIPELINE_START -->

### Paths and Currency

Python source: [common.py](../../03_Data_and_Code/Grubhub/src/common.py)

```python
"""Paths, exact currency, and portable output for the Grubhub case."""
import json
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path

HERE = Path(__file__).resolve().parents[1]
DATA = HERE / 'data'


def money(value):
    return Decimal(str(value)).quantize(Decimal('0.01'), rounding=ROUND_HALF_UP)


def read_json(path):
    return json.loads(path.read_text())


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, indent=2, allow_nan=False) + '\n')


def write_csv(frame, path):
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False, float_format='%.8f', lineterminator='\n')
```

### Observed Fees and Bags

Python source: [observed.py](../../03_Data_and_Code/Grubhub/src/observed.py)

```python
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
```

### Text Retrieval and Codes

Python source: [evidence.py](../../03_Data_and_Code/Grubhub/src/evidence.py)

```python
"""Retrieve selected complaint paragraphs and compare text clusters with teaching codes."""
import re
import numpy as np
import pandas as pd
from sklearn.cluster import KMeans
from sklearn.feature_extraction.text import TfidfVectorizer
from common import DATA, read_json, write_csv


def main(out):
    lines = read_json(DATA/'raw/FTC_Illinois_Complaint_2024_extracted.json')['lines']
    paragraphs, current = {}, None
    for line in lines:
        text = line['text'].strip()
        if text.startswith('Case: 1:24-cv-12923'):
            continue
        if re.match(r'^(?:[A-Z]|[IVX]{1,4})\.\s+', text):
            current = None
            continue
        match = re.match(r'^(\d{1,3})\.\s+(.+)', text)
        if match:
            current = int(match[1])
            paragraphs[current] = dict(page=line['page'], lines=[text])
        elif current is not None:
            paragraphs[current]['lines'].append(text)
    units = read_json(DATA/'transcribed/evidence_units.json')
    rows = []
    for item in units:
        p = paragraphs[item['paragraph']]
        text = ' '.join(p['lines'])
        # Figure OCR is excluded after its caption; retain the preceding paragraph.
        text = re.split(r'Figure \d+\.', text)[0].strip()
        assert len(text) > 40
        rows.append(dict(**item, page=p['page'], text=text))
    frame = pd.DataFrame(rows)
    vectorizer = TfidfVectorizer(stop_words='english', ngram_range=(1, 2), min_df=1)
    matrix = vectorizer.fit_transform(frame.text)
    model = KMeans(n_clusters=3, random_state=534, n_init=20).fit(matrix)
    frame['text_cluster'] = model.labels_ + 1
    write_csv(frame, out/'evidence_paragraphs.csv')
    words = vectorizer.get_feature_names_out()
    terms = [dict(cluster=i+1, terms='; '.join(words[np.argsort(center)[-8:][::-1]]))
        for i, center in enumerate(model.cluster_centers_)]
    write_csv(pd.DataFrame(terms), out/'text_cluster_terms.csv')
    write_csv(pd.crosstab(frame.theme, frame.text_cluster).reset_index(), out/'text_cluster_codes.csv')
    # Search is a candidate-retrieval step; the cited paragraphs require close reading.
    query = vectorizer.transform(['fee disclosure service delivery price', 'cancel membership retention'])
    scores = matrix @ query.T
    for i, label in enumerate(['fee_query', 'exit_query']):
        frame[label] = scores.toarray()[:, i]
    write_csv(frame[['paragraph', 'page', 'theme', 'fee_query', 'exit_query']], out/'text_retrieval.csv')
```

### Synthetic Experiments and Decisions

Python source: [simulations.py](../../03_Data_and_Code/Grubhub/src/simulations.py)

```python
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
```

### Editable Figures

Python source: [figures.py](../../03_Data_and_Code/Grubhub/src/figures.py)

```python
"""Write editable Illinois-color TikZ from checked aggregates and conceptual diagrams."""
import pandas as pd
from common import read_json


def main(out):
    target = out/'figures'
    target.mkdir(parents=True, exist_ok=True)

    def save(name, text):
        (target/('M09_grubhub_'+name+'.tex')).write_text(text.strip()+'\n')

    save('evidence', r'''
\begin{tikzpicture}
\node[box,text width=3.1cm] (a) at (0,0) {\textbf{2024 Complaint}\\Historical allegations\\and selected records};
\node[box,text width=3.1cm] (b) at (4.5,0) {\textbf{2024 Court Order}\\Disclosure and\\cancellation obligations};
\node[box,text width=3.1cm] (c) at (9,0) {\textbf{2026 Snapshot}\\Current menu and\\bag observations};
\node[orangebox,text width=3.1cm] (d) at (0,-2.7) {What conduct\\was alleged?};
\node[orangebox,text width=3.1cm] (e) at (4.5,-2.7) {What conduct\\was required?};
\node[orangebox,text width=3.1cm] (f) at (9,-2.7) {What was visible\\at one place and time?};
\draw[edge] (a)--(d);\draw[edge] (b)--(e);\draw[edge] (c)--(f);
\node[align=center,text width=12cm] at (4.5,-4.5) {A temporal sequence alone does not identify the effect of the order.\\Synthetic experiments answer questions under specified assumptions.};
\end{tikzpicture}''')
    save('fees', r'''
\begin{tikzpicture}
\node[box,text width=3cm] (a) at (0,0) {\textbf{Advertised Fee}\\USD 2.49};
\node[orangebox,text width=3cm] (b) at (4.4,0) {\textbf{Additional Fees}\\USD 5.00};
\node[box,text width=3cm] (c) at (8.8,0) {\textbf{Mandatory Fees}\\USD 7.49};
\node at (2.2,0) {$+$};\node at (6.6,0) {$=$};
\node[box,text width=11.6cm] at (4.4,-2.2) {Food 7.00 + mandatory fees 7.49 + tax 1.29 + tip 0.79 = USD 16.57};
\node[text width=11.6cm,align=center] at (4.4,-3.9) {One historical example in the complaint, Figure 5 and paragraph 47.\\The full payment is not a measure of welfare loss.};
\end{tikzpicture}''')
    bag = pd.read_csv(out/'bag_decomposition.csv')
    coords = ' '.join(f'({r.quantity},{r.computed_pretax_pretip_amount:.2f})' for r in bag.itertuples())
    food = ' '.join(f'({r.quantity},{r.subtotal:.2f})' for r in bag.itertuples())
    save('bags', r'''
\begin{tikzpicture}\begin{axis}[width=12cm,height=7cm,xlabel={Quantity of Vegetable Egg Roll},
ylabel={USD, before tax and tip},xmin=.5,xmax=5.5,ymin=0,ymax=62,xtick={1,4,5},legend pos=north west]
\addplot[only marks,mark=*,mark size=3pt,IlliniBlue] coordinates {'''+coords+r'''};
\addlegendentry{Food + charged fees}
\addplot[only marks,mark=square*,mark size=2.5pt,IlliniOrange] coordinates {'''+food+r'''};
\addlegendentry{Food subtotal}
\node[align=center,font=\footnotesize] at (axis cs:3.9,31) {Four to five units:\\USD 1.79 extra\\before tax and tip};
\end{axis}\end{tikzpicture}''')
    clusters = pd.read_csv(out/'menu_clusters.csv')
    plots = []
    for k, color, marker in [(1,'IlliniOrange','triangle*'),(2,'IlliniBlue','*'),(3,'Patina','square*')]:
        z = clusters[clusters.cluster.eq(k)]
        points = ' '.join(f'({r.service_rate_percent},{r.delivery_fee})' for r in z.itertuples())
        plots.append(r'\addplot[only marks,mark='+marker+',mark size=3pt,'+color+r'] coordinates {'+points+r'};\addlegendentry{Cluster '+str(k)+'}')
    save('clusters', r'''
\begin{tikzpicture}\begin{axis}[width=12cm,height=7cm,xlabel={Posted service fee (\%)},ylabel={Posted delivery fee (USD)},
xmin=9,xmax=17,ymin=0,ymax=4.6,xtick={10,12.5,16},legend pos=north west]
'''+ '\n'.join(plots)+r'''
\node[font=\footnotesize,align=center] at (axis cs:13,3.8) {29 menus; overlapping points\\represent identical fee profiles};
\end{axis}\end{tikzpicture}''')
    save('selection', r'''
\begin{tikzpicture}
\node[box,text width=3.1cm] (a) at (0,0) {Randomized\\disclosure timing};
\node[orangebox,text width=3.1cm] (c) at (4.5,0) {Completed\\purchase};
\node[box,text width=3.1cm] (u) at (9,0) {Prior budget\\and urgency};
\node[box,text width=3.1cm] (y) at (4.5,-2.8) {Understanding\\of total cost};
\draw[edge] (a)--(c);\draw[edge] (u)--(c);
\draw[edge] (a)--(y);\draw[edge] (u)--(y);
\node[text width=12cm,align=center] at (4.5,-4.7) {Conditioning on completion can associate assignment with prior needs.\\Assess every assigned participant, including people who decline to buy.};
\end{tikzpicture}''')
    effects = pd.read_csv(out/'synthetic/experiment_effects.csv')
    points = ' '.join(f'({i+1},{r.effect_pp:.4f}) +- (0,{1.96*r.se_pp:.4f})'
        for i,r in enumerate(effects.itertuples()))
    save('experiment', r'''
\begin{tikzpicture}\begin{axis}[width=12cm,height=7cm,ylabel={Delayed minus early disclosure (pp)},
xmin=.5,xmax=2.5,xtick={1,2},xticklabels={Completion,Cost understanding},ymin=-30,ymax=20]
\addplot[IlliniBlue,dashed] coordinates {(.5,0)(2.5,0)};
\addplot[only marks,mark=*,mark size=3pt,IlliniOrange,error bars/.cd,y dir=both,y explicit] coordinates {'''+points+r'''};
\node[font=\footnotesize,align=center] at (axis cs:1.5,15) {Synthetic experiment: 1,600 participants\\95\% normal intervals; all assigned participants};
\end{axis}\end{tikzpicture}''')
    clv = pd.read_csv(out/'synthetic/retention.csv')
    lines = []
    for column, color, marker, name in [('firm_margin_pv_usd','IlliniBlue','*','Firm margin'),
        ('unwanted_charges_pv_usd','IlliniOrange','square*','Unwanted charges')]:
        coords = ' '.join(f'({100*r.failed_exit_probability},{getattr(r,column):.4f})' for r in clv.itertuples())
        lines.append(r'\addplot['+color+',mark='+marker+r'] coordinates {'+coords+r'};\addlegendentry{'+name+'}')
    save('retention', r'''
\begin{tikzpicture}\begin{axis}[width=12cm,height=7cm,xlabel={Initial exit failure among cancellation requests (\%)},
ylabel={12-month present value (USD)},xmin=0,xmax=20,ymin=0,ymax=25,legend pos=north west]
'''+ '\n'.join(lines)+r'''
\node[font=\footnotesize,align=center] at (axis cs:11,12) {Synthetic cohort per initial subscriber\\1\% monthly discount rate};
\end{axis}\end{tikzpicture}''')
    save('reasons', r'''
\begin{tikzpicture}
\node[box,text width=5cm] (a) at (0,0) {\textbf{Empirical Premise}\\A mandatory cost is disclosed after the customer has invested in searching.};
\node[box,text width=5cm] (b) at (6.4,0) {\textbf{Normative Premise}\\Customers have reasons to compare costs and to leave without avoidable obstruction.};
\node[orangebox,text width=5cm] (c) at (0,-2.8) {\textbf{Individual Objection}\\Lost time or unwanted payment burdens a person with limited resources.};
\node[box,text width=5cm] (d) at (6.4,-2.8) {\textbf{Feasible Reply}\\Explain delivery costs; disclose mandatory fees early; preserve easy exit.};
\node[orangebox,text width=11.4cm] (e) at (3.2,-5.4) {\textbf{Conditional Judgment}\\A conversion gain alone does not justify a principle of obstructing informed choice.};
\draw[edge] (a)--(c);\draw[edge] (b)--(d);\draw[accent] (c)--(e);\draw[edge] (d)--(e);
\end{tikzpicture}''')
```

### Independent Checks

Python source: [verify.py](../../03_Data_and_Code/Grubhub/src/verify.py)

```python
"""Independent source, denominator, monetary, and simulation checks."""
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd
from common import HERE, DATA, money, read_json, write_json


def main(out):
    checks = []
    manifest = read_json(HERE/'source_manifest.json')
    for entry in manifest['files']:
        path = HERE/entry['path']
        assert hashlib.sha256(path.read_bytes()).hexdigest() == entry['sha256'], path
    checks.append('All frozen inputs match SHA-256 manifest')
    menu = read_json(DATA/'observed/menu_snapshot.json')['records']
    assert len(menu) == 30 and len({r['restaurant_id'] for r in menu}) == 30
    assert sum(r['status']=='fees_displayed' for r in menu) == 29
    assert sum(r['status']=='closed' for r in menu) == 1
    counts = pd.read_csv(out/'service_rates.csv')
    assert counts.menus.sum() == 29 and counts.denominator.eq(29).all()
    checks.append('30 sampled menus, 29 observed fee schedules, one closed menu retained')
    bag = pd.read_csv(out/'bag_decomposition.csv')
    assert np.allclose(bag.computed_pretax_pretip_amount, [14.97, 50.66, 52.45])
    assert bag[['tax','tip','checkout_total']].isna().all().all()
    assert money('52.45')-money('50.66') == money('1.79')
    assert money('7')+money('2.49')+money('5')+money('1.29')+money('.79') == money('16.57')
    checks.append('Historical and current monetary sums reconcile; unknown checkout fields remain missing')
    units = pd.read_csv(out/'evidence_paragraphs.csv')
    assert len(units)==14 and units.paragraph.is_unique
    assert '7.49' in units.loc[units.paragraph.eq(47),'text'].iloc[0]
    assert 'six-click' in units.loc[units.paragraph.eq(85),'text'].iloc[0]
    checks.append('Selected historical paragraphs retain numerical and process anchors')
    trial = pd.read_csv(out/'synthetic/experiment.csv')
    effects = pd.read_csv(out/'synthetic/experiment_effects.csv')
    for r in effects.itertuples():
        independent = 0.
        for _, block in trial.groupby('urgency'):
            a = block.loc[block.delayed.eq(1),r.outcome]
            b = block.loc[block.delayed.eq(0),r.outcome]
            independent += len(block)/len(trial)*(a.sum()/len(a)-b.sum()/len(b))
        assert abs(100*independent-r.effect_pp) < 1e-6
    assert trial.participant.is_unique and trial.synthetic.all()
    assert effects.n_assigned.eq(1600).all()
    choice = pd.read_csv(out/'synthetic/choice_profiles.csv')
    assert abs(choice.hypothetical_choice_share.sum()-1) < 1e-7
    clv = pd.read_csv(out/'synthetic/retention.csv')
    assert clv.unwanted_charges_pv_usd.iloc[0] == 0
    assert clv.firm_margin_pv_usd.is_monotonic_increasing
    checks.append('All-participant synthetic effects, choice probabilities, and retention boundary checked')
    assert len(list((out/'figures').glob('*.tex'))) == 8
    checks.append('Eight editable TikZ figures generated from tables or explicit conceptual relationships')
    write_json(out/'verification.json', dict(status='passed', checks=checks,
        scope='Offline numerical reproduction; current menus are a single convenience snapshot.'))


if __name__ == '__main__':
    import argparse
    parser = argparse.ArgumentParser()
    parser.add_argument('--output', type=Path, default=HERE/'results')
    main(parser.parse_args().output.resolve())
```

### Complete Run

Python source: [run.py](../../03_Data_and_Code/Grubhub/src/run.py)

```python
"""Run the offline case, keeping frozen inputs separate from generated results."""
import argparse
from pathlib import Path
from common import HERE
import observed
import evidence
import simulations
import figures
import verify


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--output', type=Path, default=HERE/'results')
    args = parser.parse_args()
    out = args.output.resolve()
    out.mkdir(parents=True, exist_ok=True)
    observed.main(out)
    evidence.main(out)
    simulations.main(out)
    figures.main(out)
    verify.main(out)
    print('Completed the observed, historical, and synthetic analyses:', out)


if __name__ == '__main__':
    main()
```

<!-- PYTHON_PIPELINE_END -->
