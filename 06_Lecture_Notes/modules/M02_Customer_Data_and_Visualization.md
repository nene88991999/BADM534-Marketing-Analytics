# M2. Customer Data, Measurement, and Visualization

A grocery retailer sees larger online baskets and asks whether moving customers to its app will raise sales. The raw comparison combines the shopping channel with who uses it, why they shop, and which trips are observed. A household may order online for a planned weekly restock and visit a store for a forgotten ingredient. Measurement and visualization determine whether the analysis reveals that distinction or conceals it.

## 2.1 Define the Population Before the Metric

A customer dataset reflects the process that brings people and actions into the records. Loyalty accounts exclude unidentified shoppers, online logs can contain repeated visits by the same person, and orders omit browsing that ends without a purchase. App events depend further on tracking rules, consent, device settings, and instrumentation changes. These differences determine which population and behavior a metric represents, so the observation process belongs in the measurement definition.

Suppose monthly revenue per customer is intended to describe all eligible accounts. Dividing total revenue by purchasing accounts produces revenue per purchasing account. If inactivity changes, that measure can increase while revenue per eligible account falls. The denominator should therefore be written into the metric name or its definition. For customer acquisition cost, specify whether the denominator is new registered accounts, first-time purchasers, or customers with positive contribution over a defined horizon.

A conversion rate requires an eligible exposure count. If $b$ eligible sessions produce at least one purchase among $n$ eligible sessions, session conversion is $b/n$. Customer conversion instead uses customers in both numerator and denominator. A customer with ten sessions should not receive ten times the weight in a customer-level rate. When the same customer contributes repeated observations, statistical uncertainty must also account for that dependence.

Returns require a substantive rule. Gross sales, net sales after returns, and contribution after variable costs answer different questions. A comparison that deducts online returns but observes only gross offline sales mixes measurement rules. Currency, tax, fulfillment fees, and discounts should be aligned across channels before interpreting differences.

## 2.2 Build a Customer Table Without Losing Customers

Begin with a customer roster that defines eligibility. Aggregate eligible transactions to customer-period totals, then left-join those totals to the roster. A customer with no transactions can receive zero sales if the transaction system fully captures activity during the observation period. Zero should not replace a value that is missing because the customer was unobserved or the data feed failed.

A join should have a documented relationship: one-to-one, many-to-one, or one-to-many. Validate key uniqueness in the lookup table and inspect unmatched records. A match rate of 99% can still conceal a material problem if the unmatched 1% contains the highest-value customers or one entire channel. Report both counts and relevant value totals for unmatched observations.

Dates need similar attention. Convert timestamps to a consistent timezone before assigning day or week. Determine whether the date represents ordering, shipment, payment, or return. A promotion announced late in a period may affect orders immediately but recognized revenue later. Aligning metrics on an inappropriate date can create an apparent lag caused by the timing of revenue recognition.

Outliers should be investigated before removal. A $10,000 order could be a business customer, a data-entry error, or a legitimate event. A rule that trims all orders above a percentile changes the estimand to a restricted population. State that restriction and compare conclusions with and without the rule when it can affect the decision. Robust summaries such as medians and quantiles often reveal more than one mean with an undocumented exclusion.

## 2.3 Case Study: A Reversal Caused by Customer Mix

A marketing manager compares campaigns A and B using conversion. Both campaigns reach new and returning customers, but their audience composition differs. Assume the following customer counts and outcomes, with each customer belonging to one segment and appearing once.

| Campaign | New Customers | New Conversions | Returning Customers | Returning Conversions | Overall Conversion |
| --- | ---: | ---: | ---: | ---: | ---: |
| A | 100 | 9 | 100 | 80 | 89/200 = 44.5% |
| B | 200 | 20 | 100 | 81 | 101/300 = 33.7% |

Campaign B has higher conversion among new customers, 10% versus 9%, and among returning customers, 81% versus 80%. Campaign A nevertheless has the higher aggregate rate because half its audience consists of returning customers, compared with one-third for B. Returning customers convert much more frequently in both campaigns.

The aggregate rate is a weighted average of segment rates:

$$
\bar p_j=\sum_g w_{jg}p_{jg},\qquad \sum_g w_{jg}=1.
$$

Here $j$ indexes campaigns, $g$ indexes customer segments, $p_{jg}$ is the conversion fraction within a segment, and $w_{jg}$ is that segment's share of the campaign audience. The weights are part of the comparison. Holding them at 50% new and 50% returning gives standardized rates of 44.5% for A and 45.5% for B. This adjustment describes performance for the chosen common mix. It establishes a causal campaign effect only if the design supports that interpretation.

![Audience composition reverses the aggregate campaign ranking.](../figures/M02_mix_reversal.png)

B's small advantages within both segments coexist with A's aggregate advantage. A manager deciding where to send the next campaign needs to specify the future audience mix and whether customers were assigned comparably. An aggregate bar chart alone cannot answer that question.

## 2.4 Cohorts, Retention, and Customer Age

A cohort groups customers by a common starting event, such as first purchase or subscription activation. Retention at customer age $k$ is the fraction of the original eligible cohort meeting a stated activity criterion at that age. A cohort table separates calendar time from customer age: an October signup observed one month later is not comparable with an April signup observed seven months later unless the question explicitly concerns those different ages.

For cohort $c$, define $N_c$ as the number of eligible customers at entry and $A_{c,k}$ as the number active at age $k$. The descriptive retention rate is $R_{c,k}=A_{c,k}/N_c$. A later cohort may not yet have reached age $k$; that cell is unobserved, not zero. Omitting inactive customers from the denominator would turn retention into a different conditional measure.

| Signup Cohort | Entry Customers | Active at Month 1 | Active at Month 2 | Active at Month 3 |
| --- | ---: | ---: | ---: | ---: |
| January | 100 | 60 | 45 | 40 |
| February | 100 | 70 | 50 | Not yet observed |
| March | 100 | 80 | Not yet observed | Not yet observed |

Month-one retention rises from 60% for the January cohort to 80% for the March cohort. March customers have not yet reached the later observation windows, so their long-run retention remains unobserved. Comparing March's month one with January's month three would combine cohort quality with customer age. The right comparison depends on whether the decision concerns onboarding, long-term value, or a calendar-time change affecting all existing customers.

![A cohort's unobserved future is different from zero retention.](../figures/M02_cohort_triangle.png)

Unobserved future periods require forecasts from an explicit model. Coding those periods as zero would treat unavailable outcomes as observed failures and bias retention downward.

## 2.5 Visual Encodings Should Match the Question

Use position on a common scale when precise comparison matters. A dot plot can compare segment conversion rates more clearly than area-sized bubbles. A line chart is appropriate when the ordering of time is meaningful. A histogram or empirical cumulative distribution reveals skewness that a mean hides. A scatterplot supports examination of a relationship, with transparency or aggregation when observations overlap.

The scale changes the interpretation. A logarithmic sales axis emphasizes proportional differences; a linear axis emphasizes dollar differences. A truncated bar-chart axis exaggerates differences because bar length encodes magnitude from its baseline. A carefully labeled narrow axis can be useful for a line or dot plot when the scientific question concerns small differences. The choice should preserve the intended comparison and disclose the scale.

Uncertainty should be shown for an estimated comparison when it affects a decision. For an independent Bernoulli sample, a common large-sample standard error for a proportion is $\sqrt{\hat p(1-\hat p)/n}$. Near zero or one, or with small samples, use an interval appropriate to binomial data. With repeated observations per customer, treating every session as independent generally understates uncertainty. Resample or cluster at the unit that captures the relevant dependence.

Color can encode categories or highlight the comparison that matters. Use line styles, markers, and labels alongside color, and keep small text dark enough for contrast. A figure should remain interpretable when printed in grayscale or described to a student who cannot see it. Explain the axes, units, sample, and principal comparison in its caption or accompanying text.

## 2.6 Case Study: Online Grocery Baskets and Repeated Purchases

The grocery-shopping study [(Chintala et al., 2024)](https://doi.org/10.1287/mksc.2022.0292) compares online and offline baskets using household shopping records. It studies basket composition and repeated purchasing, with attention to differences in shopping-trip types. Larger baskets need not contain a wider range of categories, and a household's choice of channel can be related to the purpose of its trip.

Suppose one household buys the sets {milk, bread, apples, yogurt} and {milk, bread, apples, coffee} on successive trips. Each basket contains four distinct items. Their Jaccard similarity is

$$
J(A,B)=\frac{|A\cap B|}{|A\cup B|}=\frac{3}{5}=0.60.
$$

The numerator counts shared distinct items and the denominator counts all distinct items appearing in either trip. A different pair of four-item baskets with one shared item has similarity $1/7\approx0.143$. Basket size is identical in the two examples, while repeated purchasing differs substantially. Whether quantities or spending weights should enter the measure depends on the decision; set-based Jaccard treats one unit and ten units of an item alike.

A defensible descriptive study would define eligible grocery trips, compare channels within households when appropriate, and examine basket size, distinct categories, repeat-item overlap, and spending. It would inspect whether findings are driven by large restocking trips, small convenience trips, or particular retailers. Channel labels should not silently determine the definition of a “typical” trip when the objective is a comparable classification. Clustering can classify trips using their observed composition.

A retail recommendation might distinguish discovery from replenishment. High repetition can support convenient reordering while making it harder for unfamiliar products to receive attention. A proposed interface change should therefore specify both the desired outcome and the possible tradeoff. Its effect requires evaluation under an appropriate design, even when the descriptive pattern provides a strong reason to test it.

### 2.6.1 Variety Depends on Both Breadth and Concentration

Two customers can purchase the same number of categories while allocating spending very differently. One divides a basket equally between two categories; another assigns 90% to one and 10% to the other. A category count assigns both customers breadth two. To measure how evenly spending is distributed, define $V=1-\sum_c s_c^2$, where $s_c$ is category $c$'s share of the customer's spending within a stated basket or period. The shares must use a common denominator and sum to one. The two baskets have $V=0.50$ and $V=0.18$, respectively.

Food-consumption variety can be measured through item counts and a reverse-coded concentration measure based on calorie shares [(Nielsen et al., 2022)](https://doi.org/10.1086/720453). The underlying unit matters: spending shares, calorie shares, and purchase counts can rank the same baskets differently. A wider category definition also changes measured variety without changing consumption. Report the category mapping, observation window, and share denominator before interpreting a trend or segment difference. M7, Section 7.12, connects these measurements to recommendation design.

## 2.7 From Evidence to a Management Presentation

The Pyramid Principle organizes a recommendation around a decision-relevant answer, followed by a small number of supporting reasons and the evidence for each reason. This structure works when the answer's strength matches the analysis. A descriptive study can identify a pattern that warrants a test or a closer comparison before deployment.

For the campaign example, a clear opening is: “Compare the campaigns at a common customer mix before reallocating the budget.” The supporting reasons are that returning customers convert more often, the campaigns reached different mixes, and the within-segment ranking differs from the aggregate ranking. The supporting evidence should quantify each reason and connect it to the allocation decision.

An effective chart title can state the comparison, such as “Campaign A's aggregate advantage reflects its returning-customer share.” The caption should define the conversion denominator and identify the data as synthetic.

## 2.8 AI-Assisted Workflow and Practice

Ask an assistant to construct a customer-period table from a specified roster and transaction table, preserving customers with no observed purchases. Require a join assessment, a missing-data report, and a reconciliation of total sales. Next ask it to calculate the campaign table above and standardized rates under a 50/50 audience mix. Verify those small numbers before applying the same functions to a larger file.

For a chart request, specify the question, observation unit, axis units, ordering, and uncertainty representation. Ask the assistant to describe what visual pattern would change the recommendation. Compare its description with the plotted data. If it labels an observational channel difference as an effect, revise the interpretation and identify the design that would be needed to support the stronger claim.

For practice, change campaign B's audience to 100 new and 100 returning customers while keeping its segment conversion rates fixed. Its aggregate rate becomes 45.5%, and the reversal disappears. Next calculate month-two retention for the January and February cohorts: 45% and 50%. March has no observed month-two rate. Finally, compare a four-item basket with itself: Jaccard similarity is one, regardless of whether the quantities have changed. Each exercise tests a definition that should remain explicit in an automated analysis.

## 2.9 Readings

The visualization text [(Wilke, 2019)](https://clauswilke.com/dataviz/) offers a visual reference for distributions, comparisons, and uncertainty. The [pandas grouping documentation](https://pandas.pydata.org/docs/user_guide/groupby.html) supports implementation.

## 2.10 mHealth: Recorded Variety and Missing Days

The manager wants to know whether customers with broad recorded diets need different suggestions from customers who repeatedly log a few categories. Category count measures breadth. A calorie-share measure also distinguishes an even distribution from a day dominated by one category. For user $i$, day $t$, and recorded category $c$, define $k_{ict}$ as the sum of item calories in that category. On days with nonnegative observed item values and a positive item total, define

$$
s_{ict}=\frac{k_{ict}}{\sum_h k_{iht}},\qquad
V_{it}=1-\sum_c s_{ict}^2.
$$

The shares sum to one across recorded categories, including `Unclassified` where necessary. $V_{it}$ approaches zero when one category accounts for almost all recorded item calories. It rises when calorie shares become more evenly distributed across categories. Multiplying every item calorie value by the same positive constant leaves these shares unchanged. This scale invariance helps distinguish composition from recorded quantity, although omitted foods can still change composition.

Among the 76,780 eligible user-days, mean variety is 0.7834 when each day has equal weight and 0.7855 when each user first contributes a personal average. The small difference in these means does not make the weighting choices interchangeable. A day-weighted comparison gives frequent loggers more influence. A user-weighted comparison answers a question about the average observed user.

| Recorded Categories | Eligible Days | Mean Variety |
| --- | ---: | ---: |
| 1–5 | 11,861 | 0.5306 |
| 6–10 | 30,258 | 0.7895 |
| 11–20 | 32,492 | 0.8618 |
| 21 or More | 2,169 | 0.9046 |

Breadth and calorie-share variety rise together in these groups, partly because adding categories expands the possible distribution of shares. This is a descriptive relation among recorded days. It does not show that the app caused broader consumption or that greater category variety improved health. Source categories are not a validated diet-quality index.

The complete 2016 calendar contains 135,420 potential user-days for the selected users, of which 76,804 have food entries and 58,616 are unobserved. Filling absent calorie records with zero would treat an unobserved day as a day without consumption. For a logging outcome, however, zero can mean that no entry was observed on a specified calendar day. The appropriate treatment therefore follows from the variable's definition. This calendar describes potential observation days for users identified from the full-year file; account enrollment dates have not been verified.

The item sum is within one calorie unit of the reported daily total on 53,075 observed days. Using the reported total as the denominator of category shares would fail to make shares sum to one on many other days. The calculation below preserves both measures, constructs the observed-day summary, and builds the calendar separately.

Python source: [m02.py](../../03_Data_and_Code/mHealth/recurring_examples/m02.py). From its directory, run `python m02.py`.

```python
"""Measure recorded variety and separate observed days from calendar days."""

import json
import pandas as pd
from common import OUTPUT, load_inputs, save_result

food, daily, baskets = load_inputs()
eligible = daily.loc[daily.variety.notna()].copy()
eligible["breadth_group"] = pd.cut(
    eligible.category_count,
    [0, 5, 10, 20, 1000],
    labels=["1-5", "6-10", "11-20", "21+"],
)
table = eligible.groupby("breadth_group", observed=True).agg(
    days=("variety", "size"),
    mean_variety=("variety", "mean"),
    mean_recorded_calories=("food_calories", "mean"),
)
OUTPUT.mkdir(exist_ok=True)
table.to_csv(OUTPUT / "M02_breadth.csv")
assert int(table.days.sum()) == len(eligible)
calendar = pd.MultiIndex.from_product(
    [sorted(food.Userid.unique()), pd.date_range("2016-01-01", "2016-12-31")],
    names=["Userid", "date"],
)
panel = daily.set_index(["Userid", "date"]).reindex(calendar)
observed = panel.entries.notna()
result = {
    "eligible_days": len(eligible),
    "excluded_days": len(daily) - len(eligible),
    "calendar_user_days": len(panel),
    "observed_days": int(observed.sum()),
    "unobserved_days": int((~observed).sum()),
    "mean_variety_day_weighted": float(eligible.variety.mean()),
    "mean_variety_user_weighted": float(
        eligible.groupby("Userid").variety.mean().mean()
    ),
    "daily_total_equal_item_sum_within_one": int(
        (daily.food_calories - daily.item_calories).abs().le(1).sum()
    ),
    "daily_total_comparison_days": len(daily),
    "breadth": table.reset_index().to_dict(orient="records"),
}
save_result("M02", result)
print(json.dumps(result, indent=2))
```

## 2.11 mHealth: Nutrition Knowledge and Sample Restrictions

An mHealth analyst evaluating suggestions about diet must determine whether the records measure food selection, complete daily intake, or usual intake over a longer period. A day with one logged snack supplies evidence about that snack. It does not establish the person's total intake for the day. The National Cancer Institute's [food-record guidance](https://epi.grants.cancer.gov/dietary-assessment-primer/profiles/record/) identifies recording burden and reactivity as features of the measurement process. Its [usual-intake guidance](https://epi.grants.cancer.gov/dietary-assessment-primer/learn/usual.html) distinguishes day-to-day variation from a person's longer-run average. Repeated logs reduce some sampling variation while selective omissions can persist.

Nutrition studies often collect information that makes filtering more defensible. The [NHANES dietary codebook](https://wwwn.cdc.gov/Nchs/Data/Nhanes/Public/2021/DataFiles/DR1TOT_L.htm) documents recall reliability through `DR1DRSTZ`. mHealth has no corresponding completeness indicator. Several food entries or a positive calorie total cannot be substituted for that validation. NHANES also permits reliable records involving fasting or only water, so a zero total cannot universally be classified as erroneous. A ratio requiring a positive denominator nevertheless excludes zero totals by mathematical necessity.

For an adult descriptive analysis, the base sample requires age of at least 18 on January 1, positive finite reported daily calories, and a defined calorie-share variety measure. The fixed-age restriction removes users who were 17 at the reference date even if they turned 18 later in the year. It retains older adults; age 65 is not a general nutritional validity boundary. The combined restrictions retain 75,855 days from 367 users. They define the population and the calculations; they do not certify complete intake.

The National Cancer Institute's [outlier guidance](https://epi.grants.cancer.gov/dietary-assessment-primer/learn/outliers.html) supports examining extreme observations and comparing analyses under alternative exclusions. Short-term intake can genuinely vary substantially. A population percentile screen is therefore a sensitivity analysis. The 1st and 99th percentiles of positive adult daily totals in January through June are 209.01 and 3,534.11. Fixing those cutoffs using the earlier period prevents later observations from choosing their own reference range. A second screen uses an explicitly imposed 100–5,000 range; a third requires item totals and reported totals to agree within one calorie unit.

| Rule Applied to the Adult Base | Days Retained | Mean Reported Calories | Mean Variety |
| --- | ---: | ---: | ---: |
| Adult Positive Base | 75,855 | 1,541.82 | 0.7837 |
| Imposed 100–5,000 Range | 75,523 | 1,543.04 | 0.7863 |
| Earlier-Period 1st–99th Percentiles | 74,224 | 1,531.07 | 0.7916 |
| Item/Day Agreement Within One | 52,707 | 1,493.19 | 0.7671 |

Each row applies one screen independently to the same base. The agreement rule removes 23,148 days, far more than the percentile rule's 1,631. Its lower mean variety could reflect the kinds of records retained, including differences in logging intensity. Agreement is useful evidence about accounting consistency, but it does not prove nutritional completeness. A preference for cleaner-looking totals can therefore change the population being described.

![Alternative screens retain different samples and change measured variety.](../figures/M02_mhealth_screening.png)

The horizontal movement measures retention of adult base days; the vertical movement measures their mean recorded variety. The accounting-consistency restriction produces the largest movement in both dimensions. Treating it as a harmless technical correction would obscure a substantive change in the sample.

### 2.11.1 Energy Plausibility Requires Physiological Inputs

Energy-plausibility methods compare reported intake with expenditure or a model of requirements. Comparisons of fixed cutoffs and individualized methods identify different screening choices [(Banna et al., 2017)](https://doi.org/10.3389/fnut.2017.00045). Updated bounds for the Goldberg approach are available in Table 8 of the methodological review [(Black, 2000)](https://doi.org/10.1038/sj.ijo.0801376). For an individual under the method's energy-balance and measurement conditions, bounds for mean reported energy intake divided by basal metabolic rate are

$$
L,U=\operatorname{PAL}\exp\left(\mp 2\sqrt{\frac{(0.23)^2}{d}+(0.085)^2+(0.15)^2}\right).
$$

Here $d$ is the number of assessment days and PAL is total energy expenditure divided by basal metabolic rate. The coefficients represent the variation assumptions for intake, predicted basal metabolic rate, and activity. The factor 2 gives the paper's approximate 95% limits for an individual; the sample-size term is one. These are conditional screening bounds, not an individual's recommended intake. Appropriate PAL and basal-metabolic-rate inputs are essential.

With an imposed basal metabolic rate of 1,500 kcal/day and PAL of 1.55, the bounds are approximately 1,308–4,131 kcal/day for one assessment day and 1,580–3,421 for seven days. Raising PAL to 1.80 raises the seven-day bounds to 1,835–3,973. A hypothetical seven-day mean of 1,600 would fall within the first interval and below the second. The same intake can receive a different flag because of the activity assumption. Additional days reduce the intake-variation component while the other variance components remain.

![Assessment duration narrows an energy-plausibility interval while assumed activity shifts it.](../figures/M02_mhealth_goldberg.png)

The code calculates these hypothetical bounds separately from the real-data screens. mHealth does not supply validated activity, basal metabolic rate, complete assessment days, or a documented mapping of `Gender` to the sex variable required by common prediction equations. No participant is assigned an individualized Goldberg label. Weight-loss goals and perturbed weights also complicate an energy-balance interpretation. Applying the equations to invented physiological inputs would turn an assumption into an apparent observation.

An AI coding request should therefore name the assessment instrument, population, units, necessary inputs, and output flags. Require the program to preserve raw values, distinguish overlapping exclusions, and return the analysis with and without the screen. Ask it to explain why one-day outliers, genuine fasting, and incomplete logging require different interpretations. The [nutrition resource guide](../../01_Resources/12_Nutrition_and_Dietary_Data_Quality/README.md) supplies the original methods and downloadable readings.

Python source: [nutrition.py](../../03_Data_and_Code/mHealth/recurring_examples/nutrition.py). From its directory, run `python nutrition.py`.

```python
"""Domain-informed sample definitions and explicitly hypothetical energy screens."""

import json
import math
import numpy as np
from common import load_inputs, save_result


def goldberg_bounds(days, pal, cv_intake=23, cv_bmr=8.5, cv_pal=15):
    """Individual EI:BMR bounds with Black (2000) coefficients, z=2, n=1."""
    if days < 1 or pal <= 0:
        raise ValueError("Positive assessment duration and PAL are required")
    variation = math.sqrt(cv_intake**2 / days + cv_bmr**2 + cv_pal**2) / 100
    return pal * math.exp(-2 * variation), pal * math.exp(2 * variation)


def run_analysis():
    food, daily, baskets = load_inputs()
    age_counts = food.groupby("Userid").Age_at_2016_01_01.nunique(dropna=False)
    assert age_counts.eq(1).all()
    ages = food.groupby("Userid").Age_at_2016_01_01.first()
    daily["age"] = daily.Userid.map(ages)
    # Nonnegative category calories and a positive denominator define valid shares.
    base = daily.loc[
        daily.variety.notna()
        & daily.food_calories.gt(0)
        & np.isfinite(daily.food_calories)
        & daily.age.ge(18)
    ].copy()
    training = base.loc[base.date.lt("2016-07-01")]
    lower, upper = training.food_calories.quantile([0.01, 0.99])
    masks = {
        "adult_positive_base": base.food_calories.gt(0),
        "fixed_100_to_5000_sensitivity": base.food_calories.between(100, 5000),
        "prior_period_1st_to_99th_percentile": base.food_calories.between(lower, upper),
        "daily_item_agreement_within_one": (base.food_calories - base.item_calories)
        .abs()
        .le(1),
    }
    summaries = []
    for name, mask in masks.items():
        selected = base.loc[mask]
        summaries.append(
            {
                "rule": name,
                "days": len(selected),
                "users": int(selected.Userid.nunique()),
                "removed_from_base": len(base) - len(selected),
                "mean_recorded_calories": float(selected.food_calories.mean()),
                "mean_variety": float(selected.variety.mean()),
            }
        )
    # Hypothetical complete records, stable energy balance, and predicted BMR.
    # These BMR/PAL inputs are imposed; no mHealth participant is classified.
    scenario = []
    for days in [1, 7]:
        for pal in [1.55, 1.80]:
            lo, hi = goldberg_bounds(days, pal)
            scenario.append(
                {
                    "days": days,
                    "assumed_pal": pal,
                    "bmr_kcal": 1500,
                    "lower_ratio": lo,
                    "upper_ratio": hi,
                    "lower_kcal": 1500 * lo,
                    "upper_kcal": 1500 * hi,
                    "illustrative_1600_kcal_flag": 1600 / 1500 < lo,
                }
            )
    result = {
        "source_observed_days": len(daily),
        "base_days": len(base),
        "base_removed_days": len(daily) - len(base),
        "age_min": float(ages.min()),
        "age_max": float(ages.max()),
        "training_days": len(training),
        "quantile_lower": float(lower),
        "quantile_upper": float(upper),
        "sensitivity": summaries,
        "hypothetical_goldberg": scenario,
    }
    save_result("nutrition", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    run_analysis()
```

## 2.12 Python Calculations for the Synthetic Cases

Run the program below to write the synthetic examples to CSV and reproduce their calculations. Keep the script beside `example_helpers.py` in `03_Data_and_Code/Lecture_Examples`; the separate mHealth programs reproduce the observed-data results.

Python source: [m02_synthetic.py](../../03_Data_and_Code/Lecture_Examples/m02_synthetic.py). From its directory, run `python m02_synthetic.py`.

```python
"""Synthetic numerical examples for M2; run from any working directory."""

import itertools
import json
import math
from example_helpers import write_csv, ols_slope, shares

r = {}
campaigns = [
    ("A", "new", 100, 9),
    ("A", "returning", 100, 80),
    ("B", "new", 200, 20),
    ("B", "returning", 100, 81),
]
write_csv(
    "M02_campaigns_synthetic.csv",
    ["campaign", "customer_type", "assigned_customers", "conversions"],
    campaigns,
)
r["M02"] = {
    "observed_A": 89 / 200,
    "observed_B": 101 / 300,
    "common_mix_A": (0.09 + 0.80) / 2,
    "common_mix_B": (0.10 + 0.81) / 2,
    "basket_jaccard_high": 3 / 5,
    "basket_jaccard_low": 1 / 7,
}
assert r["M02"]["observed_A"] > r["M02"]["observed_B"]
assert r["M02"]["common_mix_B"] > r["M02"]["common_mix_A"]
variety_shares = {"equal": [0.5, 0.5], "concentrated": [0.9, 0.1]}
r["M02"]["variety"] = {
    name: 1 - sum(s * s for s in vals) for name, vals in variety_shares.items()
}
write_csv(
    "M02_variety_synthetic.csv",
    ["basket", "category", "spending_share"],
    [
        (name, f"C{i+1}", share)
        for name, vals in variety_shares.items()
        for i, share in enumerate(vals)
    ],
)
assert math.isclose(r["M02"]["variety"]["equal"], 0.5)
assert math.isclose(r["M02"]["variety"]["concentrated"], 0.18)
print(json.dumps(r, indent=2))
```

## 2.13 mHealth: Recency and Frequency at a Fixed Date

A manager considering a reminder campaign needs to distinguish a customer who logs frequently from one who logged recently. Both customers may have the same total number of records. Recency measures elapsed time since the last observed activity, while frequency measures repeated activity within a specified window. Their interpretation depends on the date at which the manager must make the decision.

For every user with a recorded day by June 30, define recency as the number of days from the most recent recorded day to June 30. Define frequency as distinct recorded days during June 1–30. A customer who last logged on June 30 has recency zero. A customer with no June logs has frequency zero and remains eligible because an earlier record establishes membership. July activity is an outcome and enters neither feature.

The 358 eligible users are grouped using prespecified recency boundaries of 7 and 30 days and a frequency boundary of 15 days. These cutoffs define a descriptive comparison; they have not been optimized for a campaign. The empty high-frequency, high-recency cell follows from the definitions: a customer whose last log was more than 30 days ago has zero June logging days.

| Recency on June 30 | June Logging Days | Users | Any July Log | Mean July Logging Days |
| --- | --- | ---: | ---: | ---: |
| 0–7 Days | 0–14 | 68 | 92.6% | 13.90 |
| 0–7 Days | 15–30 | 220 | 96.8% | 22.88 |
| 8–30 Days | 0–14 | 34 | 67.6% | 7.26 |
| 8–30 Days | 15–30 | 6 | 83.3% | 9.67 |
| 31+ Days | 0–14 | 30 | 50.0% | 5.70 |

Recent frequent loggers have a higher July logging rate in this cohort. The six-user cell warrants particular care because a single outcome changes its rate substantially. These rates describe future activity among known users; they do not identify which users would respond most to a reminder. Selecting recipients requires an incremental-effect comparison and a cost per contact.

The RFM example [(Correia, n.d.)](https://github.com/joaolcorreia/RFM-analysis) combines recency, frequency, and monetary value in transaction data. mHealth supports the first two dimensions. Calories, entry counts, and body weight have units different from spending and cannot supply monetary value. A commercial RFM table would need an actual monetary variable, a transaction definition, and a consistent observation window.

A coding assistant should receive the snapshot date and the eligible population explicitly. Ask it to verify that adding July rows leaves both June features unchanged, that repeated food entries on one day count only once toward frequency, and that zero-log members remain in the outcome denominator. Quantile bins require extra care when many customers share the same integer count; the fixed boundaries here avoid assigning tied counts to different groups.

Python source: [recency.py](../../03_Data_and_Code/mHealth/recurring_examples/recency.py). From its directory, run `python recency.py`.

```python
"""Describe later logging using features available at a fixed snapshot."""

import json
import pandas as pd
from common import OUTPUT, load_food, make_daily, save_result


def snapshot(daily, cutoff):
    cutoff = pd.Timestamp(cutoff)
    history = daily.loc[daily.date <= cutoff]
    last = history.groupby("Userid").date.max()
    recent = history.loc[history.date > cutoff - pd.Timedelta(days=30)]
    counts = recent.groupby("Userid").date.nunique().reindex(last.index, fill_value=0)
    return pd.DataFrame(
        {"recency_days": (cutoff - last).dt.days, "frequency_30d": counts}
    )


if __name__ == "__main__":
    daily = make_daily(load_food())
    customers = snapshot(daily, "2016-06-30")
    customers["recency_group"] = pd.cut(
        customers.recency_days,
        [-1, 7, 30, float("inf")],
        labels=["0-7 days", "8-30 days", "31+ days"],
    )
    customers["frequency_group"] = customers.frequency_30d.ge(15).map(
        {True: "15-30 days", False: "0-14 days"}
    )
    july = daily.loc[daily.date.between("2016-07-01", "2016-07-31")]
    customers["july_days"] = (
        july.groupby("Userid").date.nunique().reindex(customers.index, fill_value=0)
    )
    customers["july_any_log"] = customers.july_days.gt(0)
    assert customers.frequency_30d.between(0, 30).all()
    summary = (
        customers.groupby(["recency_group", "frequency_group"], observed=True)
        .agg(
            users=("july_days", "size"),
            july_users=("july_any_log", "sum"),
            july_logging_probability=("july_any_log", "mean"),
            mean_july_days=("july_days", "mean"),
        )
        .reset_index()
    )
    result = {
        "snapshot": "2016-06-30",
        "users": len(customers),
        "groups": summary.to_dict(orient="records"),
    }
    save_result("recency", result)
    summary.to_csv(OUTPUT / "recency.csv", index=False)
    print(json.dumps(result, indent=2))
```

## 2.14 mHealth: Chart Choice, Denominators, and Customer Differences

A manager sees nearly unchanged activity on days when customers record food and considers reducing attention to retention. That comparison conditions on having a recorded day. A customer who stops logging disappears from the conditional average. A useful business review therefore distinguishes the frequency of recorded days from the amount of activity on those days, with the eligible population fixed before either reporting month.

The comparison retains the 340 users with at least one observed day before May 1, 2016. Each user contributes all 31 May days and all 30 June days to the logging denominator. Repeated food entries on one day count once toward logging coverage. A calendar day without a food entry receives zero for the logging indicator. Its food consumption remains unobserved. Food-entry counts retain the recorded rows and describe recording intensity.

| Measure | May | June |
| --- | ---: | ---: |
| Eligible Users | 340 | 340 |
| Users With Logs | 317 | 313 |
| Eligible Calendar User-Days | 10,540 | 10,200 |
| Days With Logs | 7,082 | 6,331 |
| Days With Logs / Eligible Days | 67.19% | 62.07% |
| Days With Logs / Logger Calendar Days | 72.07% | 67.42% |
| Entries per Recorded Day | 11.80 | 11.69 |

The conditional logging rate divides by calendar days for users who logged at least once in that month. Its denominator changes with the outcome: May contains 317 such users and June contains 313. Both conditional rates exceed the corresponding fixed-population rates. Logging coverage in the fixed population falls by 5.12 percentage points, while entries per recorded day change little. Stable recording intensity among observed days can coexist with declining coverage of the eligible population. These patterns support examining disengagement and recording behavior; they do not identify a change in dietary intake or an effect of a reminder.

![The same logged days produce different rates when the denominator excludes users with no logs.](../figures/M02_logging_denominators.png)

### 2.14.1 Match the Display to the Decision

The [Financial Times Visual Vocabulary](https://github.com/Financial-Times/chart-doctor/blob/main/visual-vocabulary/README.md) organizes displays by the relationship the reader needs to assess. The first choice is the comparison. A list of available plotting functions provides little guidance about whether the manager needs a ranking, a distribution, a trend, or an estimated contrast.

| Analytical Question | Useful Display | Essential Check |
| --- | --- | --- |
| Which segment is larger? | Sorted bars or dots | Common units and base |
| Where is the distribution concentrated? | Histogram or ECDF | Bins, ties, and weights |
| How does a metric change over time? | Line or paired dots | Calendar and membership |
| How do two variables move together? | Scatterplot or hexagons | Support and overlap |
| What share belongs to each category? | Aligned shares or bars | Common denominator |
| How uncertain is a contrast? | Point and interval | Estimand and sampling unit |

A bar encodes its magnitude through length from a baseline, so the logging-rate bars start at zero. Two percentage axes with different limits would change the visual comparison even when the data are identical. A dot-and-interval plot can use a narrower, explicitly labeled scale because the position represents the estimate and the interval represents its uncertainty. For dense scatterplots, transparency, hexagonal bins, or a documented sample can reveal concentrations that overlapping opaque points hide. Bin boundaries and color limits should stay fixed when comparing customer groups.

Use Illinois Blue and Illini Orange to distinguish the principal series, with labels and line styles carrying the same information. A heatmap of a nonnegative count needs an ordered light-to-dark scale. A signed deviation needs a meaningful center, usually zero, with comparable positive and negative distances. Unobserved cells need a separate label or pattern so that a reader can distinguish them from observed zeros. Small multiples should retain a common scale when the decision depends on cross-panel magnitudes.

### 2.14.2 An Average Decline Can Coexist with No Median Change

The user-level outcome is the fraction of a month's calendar days with a log. For a value $x$ between zero and one, its empirical cumulative distribution is

$$
\widehat F_m(x)=\frac{1}{N}\sum_{i=1}^{N}\mathbf{1}\{p_{im}\leq x\},
$$

where $p_{im}$ is user $i$'s logging fraction in month $m$ and $N$ is the fixed eligible-user count. The height at $x$ is the fraction of users whose logging frequency is at or below that value. Each user has equal weight. Ties produce jumps, including the jump at zero for users without a recorded day. The curve avoids a histogram's bin-width choice, while its denominator and observation unit still require an explicit definition.

![The logging-frequency distributions retain users at zero and reveal the concentration near daily recording.](../figures/M02_logging_distribution.png)

The zero-logging share is 6.76% in May and 7.94% in June. At the other endpoint, 105 users log on every May day and 89 log on every June day. The median user's June-minus-May change is zero, while the mean change is negative. The middle half of individual changes spans approximately $-17.58$ to $+3.36$ percentage points. A mean decline therefore describes an aggregate change that is distributed unevenly across customers. It does not imply that every user reduced logging by five percentage points.

Histograms remain useful when the shape of a distribution matters. Compare several defensible bin widths and align bins across groups. A smooth density estimate requires extra care for bounded fractions with substantial mass at zero and one; smoothing can suggest observations outside the feasible range or conceal endpoint masses. The [seaborn distribution tutorial](https://seaborn.pydata.org/tutorial/distributions.html) discusses these choices. A distribution's spread and an estimate's uncertainty answer different questions, as the [error-bar tutorial](https://seaborn.pydata.org/tutorial/error_bars.html) makes explicit. M3, Section 3.6, calculates uncertainty for the average paired change.

### 2.14.3 Reproduce the Comparison

The program selects membership before May, counts distinct logged days, creates complete user-month pairs, and exports only aggregate tables. It also calculates the paired-user interval used in M3. Missing-month users remain in the logging calculation. The 5,000 bootstrap draws resample users with both monthly outcomes together. The deliberately incorrect independent-day interval is retained with its assumption stated in its name.

Python source: [visualization.py](../../03_Data_and_Code/mHealth/recurring_examples/visualization.py). From its directory, run `python visualization.py`.

```python
"""Prepare aggregate chart data and paired uncertainty for May and June."""

import json
import numpy as np
import pandas as pd
from common import OUTPUT, ROOT, SEED, load_food, save_result

MONTHS = ["2016-05", "2016-06"]


def prepare(food):
    # Membership is fixed before May; an absent log is zero logging only.
    members = sorted(food.loc[food.date < "2016-05-01", "Userid"].unique())
    if not members:
        raise ValueError("No users observed before May")
    rates = pd.DataFrame(index=members)
    rows = []
    for month in MONTHS:
        period = pd.Period(month, freq="M")
        part = food.loc[
            food.Userid.isin(members) & food.date.dt.to_period("M").eq(period)
        ]
        counts = (
            part[["Userid", "date"]].drop_duplicates().groupby("Userid").size()
            .reindex(members, fill_value=0)
        )
        rates[month] = counts / period.days_in_month
        observed = int(counts.sum())
        active = int(counts.gt(0).sum())
        assert counts.between(0, period.days_in_month).all()
        rows.append({
            "period": month, "eligible_users": len(members),
            "users_with_logs": active, "observed_user_days": observed,
            "calendar_user_days": len(members) * period.days_in_month,
            "logger_calendar_days": active * period.days_in_month,
            "food_entries": len(part),
            "logging_percent": 100 * rates[month].mean(),
            "conditional_logging_percent": (
                100 * observed / (active * period.days_in_month) if active else None
            ),
            "entries_per_observed_day": len(part) / observed if observed else None,
        })
    return rates, pd.DataFrame(rows)


def ecdf(values):
    """Exact right-continuous CDF; tied values contribute their full mass."""
    values = np.asarray(values, dtype=float)
    if len(values) == 0 or not np.isfinite(values).all():
        raise ValueError("A nonempty finite sample is required")
    x, count = np.unique(values, return_counts=True)
    return pd.DataFrame({
        "logging_percent": 100 * x, "users_at_value": count,
        "cumulative_percent": 100 * count.cumsum() / len(values),
        "eligible_users": len(values),
    })


def paired_summary(rates, draws=5000):
    # Each sampled index carries both months for the same user.
    difference = rates[MONTHS[1]].to_numpy() - rates[MONTHS[0]].to_numpy()
    if len(difference) < 2 or not np.isfinite(difference).all():
        raise ValueError("At least two complete user pairs are required")
    rng = np.random.default_rng(SEED)
    indices = rng.integers(0, len(difference), size=(draws, len(difference)))
    bootstrap = difference[indices].mean(axis=1)
    low, high = np.quantile(bootstrap, [0.025, 0.975])
    return {
        "users": len(difference), "bootstrap_draws": draws, "seed": SEED,
        "change_pp": float(100 * difference.mean()),
        "ci_low_pp": float(100 * low), "ci_high_pp": float(100 * high),
        "paired_se_pp": float(100 * difference.std(ddof=1) / np.sqrt(len(difference))),
        "individual_change_q25_pp": float(100 * np.quantile(difference, 0.25)),
        "individual_change_median_pp": float(100 * np.median(difference)),
        "individual_change_q75_pp": float(100 * np.quantile(difference, 0.75)),
    }


def main():
    rates, monthly = prepare(load_food())
    comparison = paired_summary(rates)
    # Deliberately wrong independence assumption, retained as a teaching contrast.
    p = monthly.logging_percent.to_numpy() / 100
    n = monthly.calendar_user_days.to_numpy()
    naive_se = float(100 * np.sqrt(np.sum(p * (1 - p) / n)))
    comparison.update({
        "naive_independent_days_se_pp": naive_se,
        "naive_ci_low_pp": comparison["change_pp"] - 1.96 * naive_se,
        "naive_ci_high_pp": comparison["change_pp"] + 1.96 * naive_se,
    })
    cdf = pd.concat([ecdf(rates[m]).assign(period=m) for m in MONTHS], ignore_index=True)
    assert np.allclose(monthly.logging_percent,
                       100 * monthly.observed_user_days / monthly.calendar_user_days)
    assert cdf.groupby("period").users_at_value.sum().eq(len(rates)).all()
    OUTPUT.mkdir(exist_ok=True)
    monthly.to_csv(OUTPUT / "visualization_monthly.csv", index=False)
    cdf.to_csv(OUTPUT / "visualization_ecdf.csv", index=False)
    manifest = json.loads((ROOT.parent / "manifest.json").read_text())
    result = {
        "source_sha256": manifest["files"]["food_entries.csv.gz"]["sha256"],
        "membership": "At least one observed day before 2016-05-01",
        "observation": "user-month; fraction of calendar days with a food entry",
        "interpretation": "descriptive within the selected cohort",
        "months": monthly.to_dict(orient="records"), "paired_change": comparison,
    }
    save_result("visualization", result)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

## 2.15 Interactive Charts Must Preserve the Comparison

An interactive display can help a manager inspect alternative denominators and distribution shapes. Each control also changes the information being presented. A month selector should update the numerator, denominator, labels, and distribution together. Retaining a stale count after filtering would make a correct plotted height describe the wrong population. Holding axes at 0–100% makes changes across selections comparable.

The [mHealth chart](../../03_Data_and_Code/mHealth/recurring_examples/results/visualization_interactive.html) compares the all-user and observed-logger denominators for a selected month. Its second panel displays the selected month's distribution across the full eligible cohort. The data table remains visible below the chart, with the observation counts and denominators for both months. Hover labels supplement the table. A reader can verify each rate without inferring a value from a bar's height.

[Altair's tutorial](https://github.com/altair-viz/altair-tutorial) provides a declarative approach in which the chart specifies data fields, visual encodings, and interactions. The runnable example specifies Altair 5.5.0, a bound parameter, and fixed scales; the older tutorial uses a different selection syntax. [The widget documentation](https://altair-viz.github.io/user_guide/interactions/bindings_widgets.html) and [HTML-export documentation](https://altair-viz.github.io/user_guide/saving_charts.html) describe these operations. The exported HTML contains aggregate data and runs without a Python server. Its JavaScript libraries load from a public CDN, so chart rendering requires internet access.

Static figures and interactive views should agree on every plotted value. Run `visualization.py` before `visualization_charts.py`. The chart program checks the monthly table against the saved numerical results and uses the same aggregate data for both forms of display.

Python source: [visualization_charts.py](../../03_Data_and_Code/mHealth/recurring_examples/visualization_charts.py). From its directory, run `python visualization_charts.py`.

```python
"""Build TikZ figures and a browser chart from verified aggregate tables."""

import json
import altair as alt
import pandas as pd
from common import OUTPUT, ROOT
from visualization import MONTHS

FIGURES = ROOT.parents[2] / "06_Lecture_Notes" / "figures"
BLUE, ORANGE = "#13294B", "#FF5F05"


def coordinates(x, y):
    return " ".join(f"({a:.8f},{b:.8f})" for a, b in zip(x, y))


def tikz_figures(monthly, cdf, result):
    FIGURES.mkdir(exist_ok=True)
    bars = r"""\begin{tikzpicture}
\begin{axis}[ybar,bar width=22pt,width=12.5cm,height=6.3cm,
 ymin=0,ymax=100,ylabel={Calendar Days With Logs (\%)},
 xtick={0,1},xticklabels={May,June},enlarge x limits=0.6,
 legend style={at={(0.5,-0.17)},anchor=north,legend columns=2,column sep=10pt},
 nodes near coords,point meta=y,
 every node near coord/.append style={font=\footnotesize,/pgf/number format/fixed,/pgf/number format/precision=1}]
\addplot[draw=IlliniBlue,fill=IlliniBlue!18] coordinates {ALL};
\addplot[draw=IlliniOrange,fill=IlliniOrange!18] coordinates {CONDITIONAL};
\legend{All eligible users,Users with logs that month}
\end{axis}
\end{tikzpicture}
"""
    bars = bars.replace("ALL", coordinates([0, 1], monthly.logging_percent))
    bars = bars.replace("CONDITIONAL", coordinates([0, 1], monthly.conditional_logging_percent))
    (FIGURES / "M02_logging_denominators.tex").write_text(bars)
    distribution = r"""\begin{tikzpicture}
\begin{axis}[width=12.5cm,height=6.5cm,xmin=0,xmax=100,ymin=0,ymax=100,
 xlabel={User's Calendar Days With Logs (\%)},ylabel={Users at or Below That Value (\%)},
 legend style={at={(0.03,0.97)},anchor=north west},grid=major]
"""
    for month, style in zip(MONTHS, ["IlliniBlue,solid", "IlliniOrange,dashed"]):
        part = cdf.loc[cdf.period.eq(month)]
        points = "(0,0) " + coordinates(part.logging_percent, part.cumulative_percent)
        distribution += rf"\addplot[{style},const plot] coordinates {{{points}}};" + "\n"
    distribution += "\\legend{May,June}\n\\end{axis}\n\\end{tikzpicture}\n"
    (FIGURES / "M02_logging_distribution.tex").write_text(distribution)
    comparison = result["paired_change"]
    intervals = r"""\begin{tikzpicture}
\begin{axis}[width=11cm,height=5.5cm,xmin=-10,xmax=1,ymin=-0.6,ymax=1.6,
 xlabel={June Minus May (Percentage Points)},ytick={0,1},
 yticklabels={{Independent days (incorrect)},{Paired user bootstrap}},
 grid=major]
\addplot[Storm,dashed] coordinates {(0,-0.5) (0,1.5)};
"""
    for y, low, high, color in [
        (1, comparison["ci_low_pp"], comparison["ci_high_pp"], "IlliniBlue"),
        (0, comparison["naive_ci_low_pp"], comparison["naive_ci_high_pp"], "Storm"),
    ]:
        points = coordinates([low, high], [y, y])
        intervals += rf"\addplot[{color},very thick,mark=|,mark size=5pt] coordinates {{{points}}};" + "\n"
        intervals += rf"\addplot[{color},only marks,mark=*] coordinates {{({comparison['change_pp']:.8f},{y})}};" + "\n"
    intervals += "\\end{axis}\n\\end{tikzpicture}\n"
    (FIGURES / "M03_logging_uncertainty.tex").write_text(intervals)


def interactive_chart(monthly, cdf):
    records = []
    for row in monthly.to_dict(orient="records"):
        for population, users, denominator, value in [
            ("All eligible users", row["eligible_users"], row["calendar_user_days"], row["logging_percent"]),
            ("Users with logs", row["users_with_logs"], row["logger_calendar_days"], row["conditional_logging_percent"]),
        ]:
            records.append({"period": row["period"], "population": population,
                            "users": users, "calendar_days": denominator,
                            "observed_days": row["observed_user_days"], "percent": value})
    table = pd.DataFrame(records)
    month = alt.param(name="month", value=MONTHS[0],
                      bind=alt.binding_select(options=MONTHS, name="Month: "))
    bars = alt.Chart(table).transform_filter(alt.datum.period == month).mark_bar().encode(
        x=alt.X("population:N", title=None, axis=alt.Axis(labelAngle=0)),
        y=alt.Y("percent:Q", title="Calendar Days With Logs (%)", scale=alt.Scale(domain=[0, 100])),
        color=alt.Color("population:N", scale=alt.Scale(range=[BLUE, ORANGE]), legend=None),
        tooltip=[alt.Tooltip("population:N"), alt.Tooltip("percent:Q", format=".2f"),
                 "users:Q", "observed_days:Q", "calendar_days:Q"],
    ).properties(width=320, height=300, title="The Denominator Changes the Rate")
    curve = alt.Chart(cdf).transform_filter(alt.datum.period == month).mark_line(
        interpolate="step-after", color=BLUE
    ).encode(
        x=alt.X("logging_percent:Q", title="User's Days With Logs (%)", scale=alt.Scale(domain=[0, 100])),
        y=alt.Y("cumulative_percent:Q", title="Users at or Below (%)", scale=alt.Scale(domain=[0, 100])),
        order="logging_percent:Q",
        tooltip=[alt.Tooltip("logging_percent:Q", format=".2f"),
                 alt.Tooltip("cumulative_percent:Q", format=".2f"), "users_at_value:Q", "eligible_users:Q"],
    ).properties(width=320, height=300, title="Distribution Across All Eligible Users")
    chart = alt.hconcat(bars, curve).add_params(month).configure_axis(
        labelColor=BLUE, titleColor=BLUE, labelFontSize=12, titleFontSize=12
    ).configure_title(color=BLUE, fontSize=15).configure_view(stroke=None)
    chart.save(OUTPUT / "visualization_interactive.vl.json")
    html = chart.to_html(embed_options={"renderer": "svg", "actions": False})
    table_text = table.rename(columns={
        "period": "Month", "population": "Population", "users": "Users",
        "calendar_days": "Calendar User-Days", "observed_days": "Days With Logs",
        "percent": "Days With Logs (%)",
    }).to_html(index=False, float_format=lambda x: f"{x:.2f}", border=0)
    n = int(monthly.eligible_users.iloc[0])
    introduction = (
        "<main><h1>mHealth: Logging Coverage</h1><p>Marketing Analytics · By Nathan Yang</p>"
        f"<p>{n} users observed before May 2016. The left chart compares two denominators. "
        "The right chart retains every eligible user, including users with no recorded days. "
        "Change the month to inspect both views. Both axes retain the same scales.</p>"
    )
    description = (
        "<h2>Chart Data</h2><p>Calendar user-days equal users multiplied by days in the month. "
        "No logged day means no observed food entry, without implying zero consumption. "
        "These descriptive comparisons do not estimate a treatment effect.</p>"
        + table_text
        + "<p>Internet access is required to display the charts. "
        "The data table remains available offline.</p></main>"
    )
    css = """<style>body{font:16px system-ui;color:#13294B;max-width:1000px;margin:32px auto;padding:0 24px}
    h1{border-bottom:3px solid #FF5F05;padding-bottom:12px}p{line-height:1.55;max-width:850px}
    table{border-collapse:collapse;font-size:14px}td,th{padding:10px;border-bottom:1px solid #C6C7C6;text-align:right}
    #vis{max-width:100%;overflow-x:auto}th{background:#EEF1F5}select{font-size:16px;padding:6px}.vega-bindings{margin:15px 0}</style>"""
    html = html.replace("</head>", css + "</head>").replace("<body>", "<body>" + introduction)
    html = html.replace("</body>", description + "</body>")
    (OUTPUT / "visualization_interactive.html").write_text(html)


if __name__ == "__main__":
    monthly = pd.read_csv(OUTPUT / "visualization_monthly.csv")
    cdf = pd.read_csv(OUTPUT / "visualization_ecdf.csv")
    result = json.loads((OUTPUT / "visualization.json").read_text())
    pd.testing.assert_frame_equal(monthly, pd.DataFrame(result["months"]), check_dtype=False)
    assert cdf.groupby("period").users_at_value.sum().eq(result["paired_change"]["users"]).all()
    tikz_figures(monthly, cdf, result)
    interactive_chart(monthly, cdf)
    print("Built three TikZ figures, the Vega-Lite specification, and interactive HTML.")
```

## 2.16 McDonald's: Measuring Ice-Cream Availability

\noindent A restaurant manager deciding where to investigate service interruptions needs to know which customers could not obtain the advertised product. A digital ordering system supplies one observation of availability. McBroken records an indicator named `is_broken` from the ordering channel. An unavailable item can reflect equipment failure, cleaning, a closed restaurant, depleted inventory, or a problem in the ordering system. A verification call can distinguish these mechanisms before a manager sends a technician or changes a promotion. The analytical outcome is therefore **recorded order unavailability**. A repair log would supply a different outcome.

The supplied [McBroken collection](../../01_Resources/02_M2_Customer_Data_and_Visualization/mcbroken_api_lab/README.md) contains US records from October 25, 2025, through October 24, 2026, plus a longer weekly country series. The underlying source is McBroken [(Zahid, n.d.)](https://mcbroken.com/); a snapshot archive [(MrFlynn, n.d.)](https://github.com/MrFlynn/mcbroken-archive) preserves successive snapshots. The archive's inspected workflow selects records with a reported check age below 61 minutes. Its older README describes a different freshness window, so the retrieval rule and version matter. An archive commit time records when a file was saved. The estimated check time also depends on the reported check age.

### 2.16.1 Coverage Determines the Population Behind a Percentage

\noindent Let $R_{it}$ indicate that address key $i$ appears in the selected snapshot on date $t$, and let $U_{it}$ equal one when that record reports unavailability. The observed daily percentage is

$$
100\widehat p_t=100\frac{\sum_i R_{it}U_{it}}{\sum_i R_{it}}.
$$

The denominator counts records observed in that snapshot. An absent record has an unknown status. It contributes to neither the numerator nor the denominator. Counting absence as availability would lower the reported percentage whenever collection coverage falls. The fraction also differs from the share of customer visits that encounter an unavailable item: customer arrivals and purchases supply the weights for that managerial outcome.

The assessment reconciles the store panel with the supplied national totals and verifies unique store-date keys. The 365-date calendar contains US records on 356 dates, including three dates with fewer than 2,000 records. Nine dates have no US observations. The July 24, 2026, snapshot has only two US records, both reporting availability. Its zero percentage describes those two records. The missing dates remain missing in the course table.

![US record counts and recorded unavailability follow different series. The dashed count threshold is an imposed sensitivity screen, and gaps remain missing.](../figures/M02_mcbroken_coverage.png)

An equal-day average gives each observed date the same weight. A pooled fraction gives greater weight to dates with more records. For these data, the equal-day average is 13.18% and the pooled record fraction is 13.37%. Restricting the calculation to dates with at least 2,000 records gives 13.22% and 13.37%, respectively. Requiring 5,000 records leaves 279 dates and gives 13.48% and 13.47%. These comparisons measure sensitivity to coverage restrictions; a count threshold alone does not make the retained sample representative. The 2,000-record rule is an explicit teaching choice.

\FloatBarrier

### 2.16.2 Address Keys and Restaurant Identity

\noindent The supplied dimension table contains 29,123 address-based keys and 13,821 exact coordinate pairs. Changes in street spelling can create a new key at the same coordinates. The discrepancy is a useful linkage diagnostic, although a coordinate match by itself does not establish that two records describe the same restaurant. Nearby outlets, rounded coordinates, and corrected locations require additional review. The calculations retain the supplied keys and record the coordinate count without merging outlets automatically.

The median key appears on 112 dates. Among 3,024,184 successive within-key record pairs, 929,451 span more than one calendar day. A row shift would silently describe many irregular intervals as one-day transitions. An exact join on key and next calendar date preserves the intended horizon. A key that changes spelling between those dates then lacks a linked outcome. This linkage choice narrows the forecast population and makes the missing-label count economically relevant.

### 2.16.3 Verify the Parser Before Treating a Status as Observed

\noindent JSON booleans, missing fields, and text strings require separate treatment. In Python, `bool(None)` returns `False`, whereas `bool("false")` returns `True`. Either conversion can produce a plausible but incorrect status if the input schema changes. An unrecognized check-age string also leaves the check time unknown; substituting zero minutes makes the observation appear newly collected. The parser below uses constructed edge cases to preserve these distinctions. The supplied CSV status column passes a binary-value check, but that check cannot recover information already lost during its original conversion.

Python source: [api_checks.py](../../03_Data_and_Code/McBroken/api_checks.py). From its directory, run `python api_checks.py`.

```python
"""Preserve unknown API values instead of inventing a working machine or check time."""
import re

import pandas as pd


def status(value):
    if value is True:
        return 1
    if value is False:
        return 0
    if value is None:
        return pd.NA
    raise ValueError(f"Expected a JSON boolean or null, received {value!r}")


def check_time(snapshot_utc, text):
    match = re.fullmatch(r"Checked (\d+) minutes? ago", text or "")
    if match is None:
        return pd.NaT
    return pd.Timestamp(snapshot_utc) - pd.Timedelta(minutes=int(match.group(1)))


if __name__ == "__main__":
    # Constructed edge cases for an AI-generated parser, not observed store data.
    values = pd.Series([status(v) for v in [True, False, None]], dtype="Int64")
    assert values.iloc[0] == 1 and values.iloc[1] == 0 and pd.isna(values.iloc[2])
    assert pd.isna(check_time("2026-10-24T18:00:00Z", None))
    try:
        status("false")
    except ValueError:
        print("A string status requires schema review; an unknown status remains missing.")
    else:
        raise AssertionError("String status was silently accepted")
```

### 2.16.4 Assess and Reproduce the Availability Comparisons

\noindent The preparation program checks unique keys, join coverage, status values, check ages, national totals, and the dimension table's observed-date counts. It creates a complete calendar before calculating rates. It also constructs exact next-day matches for Section 7.18, retaining the number of eligible origins when their next-day outcome is missing. The source-file hashes and selected archive commit identifiers keep the calculations traceable. The source bundle is required to rebuild these aggregates; the released aggregate tables support the subsequent programs directly.

Python source: [prepare.py](../../03_Data_and_Code/McBroken/prepare.py). From its directory, run `python prepare.py`. The default input is the supplied resource bundle; `--source PATH` selects another copy of its data directory.

```python
"""Assess supplied McBroken tables and build aggregate, offline teaching inputs."""
import argparse
import hashlib
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
DEFAULT_SOURCE = (ROOT.parents[1] / "01_Resources" /
                  "02_M2_Customer_Data_and_Visualization/mcbroken_api_lab/data")
PREFIX = "mcbroken_daily_2025-10_2026-10_"


def validate_panel(panel, dimension):
    if panel.duplicated(["date", "store_key"]).any():
        raise ValueError("Duplicate store-date records")
    if dimension.store_key.duplicated().any():
        raise ValueError("Duplicate dimension keys")
    if not panel.is_broken.isin([0, 1]).all():
        raise ValueError("Missing or nonbinary status")
    if not panel.store_key.isin(dimension.store_key).all():
        raise ValueError("Unmatched store key")
    if not panel.last_checked_min.between(0, 60).all():
        raise ValueError("Check age outside the supplied archive's range")


def make_transitions(panel, daily):
    """Match exact next calendar dates; retain the count of unlabeled origins."""
    good = daily.n_checked.ge(2000) & daily.offset_hours.abs().le(3)
    origin = panel[panel.date.isin(daily.loc[good, "date"])].copy()
    origin["date"] += pd.Timedelta(days=1)
    origin = origin[origin.date.le(daily.date.max())]
    origin = origin.rename(columns={"is_broken": "previous_unavailable"})
    target = panel[panel.date.isin(daily.loc[good, "date"])][
        ["date", "store_key", "is_broken"]]
    pairs = origin.merge(target, on=["date", "store_key"], how="left",
                         validate="one_to_one")
    return (pairs.groupby(["date", "previous_unavailable"]).is_broken
            .agg(n_origins="size", n_labeled="count", n_unavailable="sum")
            .reset_index())


def main(source):
    source = Path(source)
    used = []
    def read(name, **kwargs):
        path = source / name
        used.append(path)
        return pd.read_csv(path, **kwargs)

    panel = read(PREFIX + "stores_us_panel.csv.gz", parse_dates=["date"])
    dim = read(PREFIX + "stores_us_dim.csv")
    country = read(PREFIX + "country.csv", parse_dates=["date"])
    snaps = read(PREFIX + "snapshots_used.csv")
    weekly = read("mcbroken_weekly_2020_2026_country.csv", parse_dates=["date"])
    weekly_snaps = read("mcbroken_weekly_2020_2026_snapshots_used.csv")
    validate_panel(panel, dim)
    us = country[country.country.eq("USA")].copy()
    if us.date.duplicated().any():
        raise ValueError("Duplicate US snapshot dates")
    actual = panel.groupby("date").is_broken.agg(n_checked="size", n_broken="sum")
    pd.testing.assert_frame_equal(actual.sort_index(),
        us.set_index("date")[["n_checked", "n_broken"]].sort_index(),
        check_dtype=False, check_freq=False)
    days = panel.groupby("store_key").date.nunique()
    pd.testing.assert_series_equal(days.sort_index(),
        dim.set_index("store_key").n_days.sort_index(), check_names=False)
    snaps["snapshot_utc"] = pd.to_datetime(snaps.ts, utc=True)
    snaps["date"] = snaps.snapshot_utc.dt.tz_localize(None).dt.normalize()
    if snaps.date.duplicated().any():
        raise ValueError("Multiple selected snapshots per calendar date")
    daily = pd.DataFrame({"date": pd.date_range(snaps.date.min(), snaps.date.max())})
    daily = daily.merge(snaps[["date", "snapshot_utc", "sha"]], on="date",
                        how="left", validate="one_to_one")
    daily = daily.merge(us[["date", "n_checked", "n_broken"]], on="date",
                        how="left", validate="one_to_one")
    daily["share_unavailable"] = daily.n_broken / daily.n_checked
    target = daily.date.dt.tz_localize("UTC") + pd.Timedelta(hours=18)
    daily["offset_hours"] = (daily.snapshot_utc - target).dt.total_seconds() / 3600
    transitions = make_transitions(panel, daily)
    for col in ["n_origins", "n_labeled", "n_unavailable"]:
        transitions[col] = transitions[col].astype(int)
    assert (transitions.n_unavailable <= transitions.n_labeled).all()
    assert (transitions.n_labeled <= transitions.n_origins).all()

    ordered = panel.sort_values(["store_key", "date"])
    gaps = ordered.groupby("store_key").date.diff().dt.days
    event = pd.Timestamp("2024-10-28")
    weekly["event_week"] = (weekly.date - event).dt.days // 7
    event_data = weekly[weekly.event_week.between(-12, 12)
                        & weekly.country.isin(["USA", "UK", "CA"])].copy()
    event_data = event_data.merge(weekly_snaps[["period", "sha"]], on="period",
                                  validate="many_to_one")
    assert event_data.commit.eq(event_data.sha.str[:12]).all()
    event_data["share_unavailable"] = event_data.n_broken / event_data.n_checked
    out = ROOT / "data"
    out.mkdir(exist_ok=True)
    daily.to_csv(out / "daily_us.csv", index=False)
    transitions.to_csv(out / "transitions.csv", index=False)
    event_data.drop(columns="share_broken").to_csv(out / "policy_window.csv", index=False)
    assessment = {
        "source_rows": len(panel), "address_keys": len(dim),
        "exact_coordinate_pairs": len(dim[["lat", "lon"]].drop_duplicates()),
        "calendar_days": len(daily), "us_observed_days": len(us),
        "missing_us_days": int(daily.n_checked.isna().sum()),
        "low_coverage_days": int(daily.n_checked.lt(2000).sum()),
        "successive_key_records": int(gaps.notna().sum()),
        "consecutive_day_pairs": int(gaps.eq(1).sum()),
        "long_gap_pairs": int(gaps.gt(1).sum()),
        "median_days_per_key": float(dim.n_days.median()),
        "snapshot_abs_offset_hours_max": float(daily.offset_hours.abs().max()),
        "duplicate_store_dates": 0, "unmatched_keys": 0,
        "country_counts_reconciled": True, "dimension_days_reconciled": True,
        "matching": "Original address keys define the merge; coordinates provide a consistency check.",
        "transition_screen": "Both dates: >=2000 US records and within 3 hours of 18:00 UTC.",
        "status_scope": "The supplied binary field was validated; raw API missingness cannot be recovered from these CSVs.",
    }
    (out / "assessment.json").write_text(json.dumps(assessment, indent=2) + "\n")
    manifest = {
        "source": "Rashiq Zahid, McBroken; snapshots via MrFlynn/mcbroken-archive",
        "urls": ["https://mcbroken.com", "https://github.com/MrFlynn/mcbroken-archive"],
        "files": {p.name: {"sha256": hashlib.sha256(p.read_bytes()).hexdigest(),
                            "bytes": p.stat().st_size} for p in used},
        "rights": "Upstream archive software uses Unlicense; no separate McBroken data license was established. Public teaching outputs are attributed aggregate calculations.",
    }
    (ROOT / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(assessment, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--source", type=Path, default=DEFAULT_SOURCE)
    main(parser.parse_args().source)
```

\noindent The coverage program reads the released calendar table, reports the sensitivity calculations, and generates the two-panel TikZ figure. Both panels use the same calendar. The percentage axis starts at zero and retains its full 0--100 range, so a change in the number observed remains visually distinct from a change in the observed fraction.

Python source: [coverage.py](../../03_Data_and_Code/McBroken/coverage.py). From its directory, run `python coverage.py`.

```python
"""Compare availability denominators and draw the observed US time series."""
import json
from pathlib import Path

import pandas as pd

ROOT = Path(__file__).resolve().parent
FIGURES = ROOT.parents[1] / "06_Lecture_Notes/figures"


def main():
    daily = pd.read_csv(ROOT / "data/daily_us.csv", parse_dates=["date"])
    results = ROOT / "results"
    results.mkdir(exist_ok=True)
    rows = []
    for threshold in [0, 1000, 2000, 5000]:
        sample = daily[daily.n_checked.notna() & daily.n_checked.ge(threshold)]
        rows.append({"minimum_checked": threshold, "days": len(sample),
                     "checked_records": int(sample.n_checked.sum()),
                     "unavailable_records": int(sample.n_broken.sum()),
                     "equal_day_percent": 100 * (sample.n_broken / sample.n_checked).mean(),
                     "pooled_record_percent": 100 * sample.n_broken.sum() / sample.n_checked.sum()})
    pd.DataFrame(rows).to_csv(results / "coverage_sensitivity.csv", index=False)
    (results / "coverage.json").write_text(json.dumps({
        "missing_us_dates": daily.loc[daily.n_checked.isna(), "date"].dt.strftime("%Y-%m-%d").tolist(),
        "low_coverage_dates": daily.loc[daily.n_checked.lt(2000), "date"].dt.strftime("%Y-%m-%d").tolist(),
        "sensitivity": rows}, indent=2) + "\n")
    daily["day"] = (daily.date - daily.date.min()).dt.days
    def points(column, scale):
        return " ".join(f"({r.day},{getattr(r, column) * scale:.6f})"
                        if pd.notna(getattr(r, column)) else f"({r.day},nan)"
                        for r in daily.itertuples())
    figure = r"""\begin{tikzpicture}
\begin{axis}[name=counts,width=12.5cm,height=4.7cm,xmin=0,xmax=364,
 ymin=0,ymax=15000,ylabel={US Records},xtick=\empty,scaled y ticks=false,
 ytick={0,5000,10000,15000},unbounded coords=jump]
\addplot[IlliniBlue] coordinates {COUNTS};
\addplot[Storm,dashed] coordinates {(0,2000) (364,2000)};
\end{axis}
\begin{axis}[at={(counts.south west)},anchor=north west,yshift=-0.55cm,
 width=12.5cm,height=4.7cm,xmin=0,xmax=364,ymin=0,ymax=100,
 ylabel={Unavailable (\%)},xlabel={Days Since October 25, 2025},
 xtick={0,90,180,270,364},unbounded coords=jump]
\addplot[IlliniOrange] coordinates {RATES};
\end{axis}
\end{tikzpicture}
"""
    (FIGURES / "M02_mcbroken_coverage.tex").write_text(
        figure.replace("COUNTS", points("n_checked", 1))
              .replace("RATES", points("share_unavailable", 100)))
    print(pd.DataFrame(rows).to_string(index=False))


if __name__ == "__main__":
    main()
```


## 2.17 Public Signals of Demand for Generative AI

A subscription provider deciding where to invest in acquisition needs to distinguish public attention, product use, and payment. A high position in an app chart establishes an ordering within that chart. It supplies neither the number of downloads nor the fraction of consumers who pay. A pricing page describes the offers available at a particular date, while transactions reveal which offers customers purchase. Combining these sources is useful when each measure retains its observation unit and population.

| Source | Recorded Object | Relevant Interpretation |
| --- | --- | --- |
| App Store top-free chart | App rank in one storefront and capture | Ordinal position among listed apps; absence means outside the returned list or otherwise absent from the feed |
| Wikipedia pageviews | View events for a title, project, access method, and agent category | Attention to selected pages; repeated views and unpaid users can contribute |
| OpenRouter model list | Listed model, listing timestamp, and posted token prices | Available API offers at capture; neither realized token demand nor verified public launch dates |
| Ramp AI Index | Paid-AI adoption among businesses in its stated transaction sample | Business spending, with a population different from consumers and app users |
| Consumer subscription panel | Consumer-provider-month payment status | Adoption, simultaneous subscriptions, and transitions under the panel's coverage rules |

The supplied [generative-AI resource bundle](../../01_Resources/08_M8_Current_Topics_in_Marketing/genai_demand_lab/README.md) contains dated public captures and a separate simulated subscription panel. The captures are historical snapshots. The simulated panel's counts describe its imposed population and behavioral rules.

### 2.17.1 Title Changes and Apparent Demand Declines

A measurement system can record a substantial decline when attention moves between page titles. The supplied English Wikipedia capture contains two Claude titles, `Claude_(language_model)` and `Claude_(AI)`. The [Wikimedia definition](https://doc.wikimedia.org/generated-data-platform/aqs/analytics-api/concepts/page-views.html) distinguishes view events from people and explains that redirects are not automatically added to the target page's views. A title-specific series therefore requires a stable definition of the pages being counted.

Restrict the comparison to June through September 2026 and the two named titles. Both title counts are present on all 122 calendar days. Within each month, sum the recorded daily events for each title exactly once. June and September each contain 30 days, so the endpoint comparison uses equally long windows.

| Month | Older Title | Newer Title | Sum of Selected Titles |
| --- | ---: | ---: | ---: |
| June 2026 | 173,190 | 52,103 | 225,293 |
| July 2026 | 25,873 | 148,027 | 173,900 |
| August 2026 | 19,768 | 132,501 | 152,269 |
| September 2026 | 25,872 | 161,884 | 187,756 |

The older title falls 85.1% between June and September. Summing the two selected titles yields a 16.7% decline. The difference changes the managerial interpretation of the apparent loss of attention. The combined series remains a count of events on these pages. It supplies no conversion rate from readers to subscribers, and a person can generate multiple events across titles.

![Recorded Wikipedia views indexed to June 2026. The older-title index falls to 14.9 in September, while the sum of the two selected titles falls to 83.3. Monthly totals use the supplied capture; both titles have complete daily records in the selected window.](../figures/M02_genai_titles.png)

### 2.17.2 Completeness, Identity, and AI-Assisted Extraction

An API response and a successful parser provide separate pieces of evidence. Repeated requests through different aliases can return the same title-date observation. Deduplicate by the returned title and date, verify that repeated values agree, and count the observation once. Preserve the retrieval status separately from the value: a failed request or an absent record does not by itself establish zero views. The code below builds the full calendar and returns an unknown combined count whenever either required title-day is missing.

For a public-price table, retain the model or plan identifier, currency, billing period, region, and capture date. Separate a monthly subscription amount from USD per million input or output tokens. A missing price remains unknown, and a routing service's variable price needs a separate status. A listing timestamp identifies inclusion in that marketplace; an event study of public releases needs independently checked announcement dates and access conditions.

An AI-generated collector should be tested with three small inputs: a repeated title-date, conflicting values for that key, and a day on which one title is absent. The expected behavior follows from the observation unit. It should deduplicate the first case, reject the conflict, and preserve the missing value in the third. A plausible-looking chart is insufficient evidence that these rules were implemented.


Python source: [measurement.py](../../03_Data_and_Code/GenAI_Demand/measurement.py). From the script's folder, run `python3 measurement.py`. Inputs are read from the supplied local bundle; output tables are written beside the course scripts.

```python
"""Assess the supplied Wikipedia capture without making network requests."""
from pathlib import Path
import json

import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "01_Resources/08_M8_Current_Topics_in_Marketing/genai_demand_lab/data"
OUTPUT = HERE / "results"
TITLES = ["Claude_(language_model)", "Claude_(AI)"]


def unique_views(frame):
    """Count each title-date once; reject conflicting repeated responses."""
    keys = ["date", "article"]
    if frame[keys + ["provider", "views"]].isna().any().any():
        raise ValueError("Missing title, date, provider, or view count")
    if not np.isfinite(frame.views).all() or (frame.views < 0).any():
        raise ValueError("View counts must be finite and nonnegative")
    if (frame.views % 1 != 0).any():
        raise ValueError("View counts must be integers")
    conflicts = frame.groupby(keys)[["provider", "views"]].nunique()
    if (conflicts > 1).any().any():
        raise ValueError("Conflicting repeated title-date responses")
    return frame.drop_duplicates(keys).copy()


def title_calendar(frame, titles, start, end):
    """A missing title-day remains unknown; zero must be explicitly recorded."""
    frame = unique_views(frame)
    dates = pd.date_range(start, end, freq="D")
    selected = frame.loc[frame.article.isin(titles)]
    wide = selected.pivot(index="date", columns="article", values="views")
    wide = wide.reindex(index=dates, columns=titles)
    wide["observed_titles"] = wide[titles].notna().sum(axis=1)
    wide["selected_title_views"] = wide[titles].sum(axis=1, min_count=len(titles))
    wide.index.name = "date"
    return wide


def main():
    raw = pd.read_csv(SOURCE / "wikipedia_pageviews_daily_2026-10-26.csv", parse_dates=["date"])
    clean = unique_views(raw)
    daily = title_calendar(clean, TITLES, "2026-06-01", "2026-09-30")
    rows = []
    for month, group in daily.groupby(daily.index.to_period("M")):
        row = {"month": str(month), "calendar_days": len(group),
               "complete_days": int(group.selected_title_views.notna().sum())}
        for column in TITLES + ["selected_title_views"]:
            # Full-month totals are missing if even one title-day is unknown.
            row[column] = group[column].sum(min_count=len(group))
        rows.append(row)
    monthly = pd.DataFrame(rows)
    assert monthly.complete_days.eq(monthly.calendar_days).all()
    june, september = monthly.iloc[0], monthly.iloc[-1]
    result = {
        "input_rows": len(raw), "unique_title_days": len(clean),
        "exact_duplicates_removed": len(raw) - len(clean),
        "selected_titles": TITLES, "complete_days": int(daily.selected_title_views.notna().sum()),
        "old_title_change_pct": 100 * (september[TITLES[0]] / june[TITLES[0]] - 1),
        "selected_titles_change_pct": 100 * (september.selected_title_views / june.selected_title_views - 1),
        "measurement": "Recorded pageview events for two selected English Wikipedia titles; not unique people or payments",
        "capture_status": "Supplied dated CSV, not a new retrieval; API responses and rename history were not re-collected",
    }
    # Independent aggregate check using the long input rather than the pivot.
    selected = clean.loc[clean.article.isin(TITLES) & clean.date.between(daily.index.min(), daily.index.max())]
    direct = selected.groupby(selected.date.dt.to_period("M")).views.sum().to_numpy()
    np.testing.assert_array_equal(monthly.selected_title_views, direct)
    OUTPUT.mkdir(exist_ok=True)
    daily.to_csv(OUTPUT / "wikipedia_title_days.csv", float_format="%.8f")
    monthly.to_csv(OUTPUT / "wikipedia_months.csv", index=False, float_format="%.8f")
    (OUTPUT / "measurement.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

## 2.18 Sample Restrictions and Customer Representation

\noindent A manager comparing engagement across customer groups needs to know which customers remain in the analysis. A filter that removes incomplete records can disproportionately exclude customers who use the service intermittently or record information in a different way. The resulting estimate describes the retained population. Its relevance to a broader campaign depends on the relationship between inclusion and the outcome of interest.

Keep a flag for each restriction and report the denominator before and after applying it. In the mHealth example, a calorie-range screen changes the set of recorded days; it does not classify the excluded users as unhealthy or unreliable. Compare logging frequency, missingness, and the available earlier-period characteristics of retained and excluded records. Keep unavailable physiological information missing. A more elaborate formula does not compensate for an unobserved input.

The same principle applies to a chart. A segment with no observed outcomes should remain visible as a coverage issue when it belongs to the target population. Treating an unobserved response as zero changes the estimand. Removing that segment from the denominator can change the apparent success rate. A useful chart therefore pairs its outcome with a count or coverage measure and keeps the analysis population explicit.

For an AI-assisted cleaning request, specify which transformations are mechanical corrections and which are analytical restrictions. Ask for a row-count reconciliation by reason, inspect several affected records locally, and compare the substantive result under reasonable alternative screens. The decision concerns whether the marketing recommendation remains supported for the intended customers.

## 2.19 Earnings Calls: Disclosure Requires an Observed Document

\noindent A retail communications manager wants to identify firms whose public pricing statements merit closer reading. The relevant population is the set of firms and calls available for review. Starting from a table of extracted matches selects documents on the outcome and overstates how frequently the topic appears. A firm roster, a call table, and a match table answer different questions and must retain their separate observation units.

The supplied snapshot spans November 2, 2021 through November 2, 2026 and includes current-index constituents plus selected comparison firms. Its roster contains one firm, Winmark, with no supplied calls. Its Dollar Tree call dated September 3, 2025 has 53 recorded turns but zero recorded words. That record establishes an extraction problem requiring review; its zero dictionary count supplies no observed negative language outcome. The analysis preserves the record and assigns unknown language presence. All other supplied calls have positive word counts, although positive length alone does not establish transcript completeness.

For observed call $c$, define $D_c=1$ when at least one core dictionary term occurs and $D_c=0$ otherwise. For a set of observed calls $\mathcal C$, the descriptive incidence is

$$
\widehat p_{\mathcal C}=\frac{\sum_{c\in\mathcal C}D_c}{|\mathcal C|}.
$$

The numerator counts calls once regardless of repeated occurrences. The denominator counts observed calls, including calls with no matches. Core terms occur in 112 of 2,325 observed calls, or 4.82%. Restricting the denominator to the 445 calls containing any core or broad term produces 25.17%. Both calculations use the same numerator. The latter measures a conditional share among already-retrieved documents and is unsuitable as the overall disclosure frequency.

![The same 112 core-positive calls yield 4.82 percent among 2,325 observed calls and 25.17 percent among 445 calls with any dictionary match. Selecting documents on a match changes the population.](../figures/M02_calls_denominator.png)

A match-level merge would repeat the call's word count once per occurrence. Aggregate occurrences to call before joining, verify the keys, and reconcile every term count against the supplied call totals. The roster summary distinguishes firms with observed zero-match calls from a firm with no observed calls. The supplied sectors and current-index selection also make the results descriptive of this corpus; a comparison across sectors does not estimate market-wide adoption.

The [earnings-call data dictionary](../../03_Data_and_Code/Earnings_Calls/DATA_DICTIONARY.md) records units, flags, and provenance. The following program verifies identifiers, group membership, dictionary counts, word totals, and roster coverage before computing the denominator comparison. Its flags preserve the original records.

Python source: [assessment.py](../../03_Data_and_Code/Earnings_Calls/assessment.py). From `03_Data_and_Code/Earnings_Calls`, run `python assessment.py`. Python, pandas, and NumPy are required; the committed metadata supply all inputs.

```python
"""Assess keys, counts, coverage, and missing text before measuring disclosure."""
from pathlib import Path
import json
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent


def load_checked():
    calls = pd.read_csv(HERE / 'data/calls.csv', parse_dates=['call_date'])
    mentions = pd.read_csv(HERE / 'data/mentions.csv', parse_dates=['call_date'])
    firms = pd.read_csv(HERE / 'data/firms.csv')
    dictionary = pd.read_csv(HERE / 'data/dictionary.csv')
    for frame, key in [(calls, 'call_id'), (mentions, 'mention_id'),
                       (firms, 'ticker'), (dictionary, 'term_id')]:
        assert frame[key].notna().all() and frame[key].is_unique, key
    assert set(calls.ticker) <= set(firms.ticker)
    assert set(mentions.call_id) <= set(calls.call_id)
    assert set(mentions.term_id) <= set(dictionary.term_id)
    counts = [x for x in calls if x.startswith(('n_', 'words_'))]
    assert calls[counts].notna().all().all()
    assert (calls[counts] >= 0).all().all()
    assert (calls[counts] % 1 == 0).all().all()
    assert (calls.words_management + calls.words_analyst <= calls.words_total).all()
    merged = mentions.merge(calls[['call_id', 'ticker', 'call_date']],
                            on='call_id', validate='many_to_one', suffixes=('', '_call'))
    assert merged.ticker.eq(merged.ticker_call).all()
    assert merged.call_date.eq(merged.call_date_call).all()
    labels = mentions.merge(dictionary[['term_id', 'tier', 'category']],
                            on='term_id', validate='many_to_one', suffixes=('', '_dict'))
    assert labels.tier.eq(labels.tier_dict).all()
    assert labels.category.eq(labels.category_dict).all()
    actual = mentions.groupby(['call_id', 'term_id']).size().unstack(fill_value=0)
    actual = actual.reindex(index=calls.call_id, columns=dictionary.term_id, fill_value=0)
    expected = calls.set_index('call_id')[['n_' + x for x in dictionary.term_id]]
    assert np.array_equal(actual.to_numpy(), expected.to_numpy())
    for tier in ['core', 'broad']:
        terms = dictionary.loc[dictionary.tier.eq(tier), 'term_id']
        assert np.array_equal(actual[terms].sum(axis=1), calls['n_' + tier])
    roster_count = calls.groupby('ticker').size().reindex(firms.ticker, fill_value=0)
    assert np.array_equal(roster_count, firms.n_calls_in_window)
    calls['text_observed'] = calls.words_total.gt(0)
    calls['qa_detected'] = calls.qa_start_turn.ge(0)
    calls['has_core'] = calls.n_core.gt(0).astype(float).where(calls.text_observed)
    calls['has_any'] = (calls.n_core + calls.n_broad).gt(0)
    assert calls.loc[~calls.text_observed, ['n_core', 'n_broad']].eq(0).all().all()
    return calls, mentions, firms, dictionary


def firm_coverage(calls, firms):
    summary = calls.groupby('ticker').agg(
        calls_supplied=('call_id', 'size'), calls_observed=('text_observed', 'sum'),
        core_positive_calls=('has_core', 'sum'))
    output = firms[['ticker', 'company', 'group']].merge(
        summary, on='ticker', how='left', validate='one_to_one')
    cols = ['calls_supplied', 'calls_observed', 'core_positive_calls']
    output[cols] = output[cols].fillna(0).astype(int)
    output['core_call_rate'] = output.core_positive_calls.div(
        output.calls_observed.replace(0, np.nan))
    return output


def main():
    calls, mentions, firms, dictionary = load_checked()
    out = HERE / 'results'; out.mkdir(exist_ok=True)
    calls[['call_id', 'text_observed', 'qa_detected', 'has_core']].to_csv(
        out / 'call_status.csv', index=False)
    firm_coverage(calls, firms).to_csv(out / 'firm_coverage.csv', index=False)
    report = {
        'supplied_calls': len(calls), 'observed_calls': int(calls.text_observed.sum()),
        'missing_text_ids': calls.loc[~calls.text_observed, 'call_id'].tolist(),
        'undetected_qa_calls': int((~calls.qa_detected).sum()),
        'core_positive_calls': int(calls.has_core.sum()), 'matches': len(mentions),
        'core_matches': int(mentions.tier.eq('core').sum()),
        'firms_in_roster': len(firms), 'firms_with_calls': calls.ticker.nunique(),
        'positive_only_denominator': int(calls.has_any.sum()),
        'wrong_positive_only_rate': float(calls.loc[calls.has_any, 'has_core'].mean()),
        'observed_call_rate': float(calls.has_core.mean()),
        'dictionary_terms': len(dictionary),
    }
    (out / 'assessment.json').write_text(json.dumps(report, indent=2) + '\n')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
```

## 2.20 Access to Evidence Changes the Review Sample

\noindent A marketing team evaluating subscription practices may ask which consumer-agency mechanisms appear most often in recent research. The observation unit is a paper identified by its DOI. The target collection includes Journal of Marketing, Journal of Marketing Research, and Marketing Science records with an online or issue-publication date from January 2023 through November 5, 2026. A paper published online before 2023 can enter through its later issue date. Deduplication prevents counting it twice.

The Crossref census contains 886 DOI records. Excluding 62 notices and related front matter leaves 824 eligible records, including substantive commentaries. Retrieval produced 103 full texts or related earlier versions. The review covers those 103 records and 41 additional papers selected for their relevance from available abstracts. Access and purposeful selection determine which mechanisms can be examined in depth. A metadata census does not establish a complete full-text review.

| Journal | Eligible | Retrieved | Reviewed |
| --- | --- | --- | --- |
| Journal of Marketing | 273 | 48 | 63 |
| Journal of Marketing Research | 262 | 25 | 43 |
| Marketing Science | 289 | 30 | 38 |
| Total | 824 | 103 | 144 |

![The DOI census passes through eligibility, retrieval, and mechanism coding. Each restriction changes the denominator.](../figures/M02_literature_selection.png)

The retrieval rates differ across journals. Papers without an accessible copy can differ in topic, publication date, and author deposit practices. Coding an inaccessible paper as having no agency mechanism would convert missing evidence into a substantive conclusion. The catalog instead preserves an unreviewed status and missing indicators.

A simple bound makes the resulting uncertainty concrete. Across the 824 eligible records, 29 reviewed papers receive the social-cue code and 680 remain unreviewed. If every unknown record eventually receives zero for that code, its share is 29/824, or 3.5%. If every unknown record receives one, its share is 709/824, or 86.0%. These are bounds on an eventual literature code, holding reviewed labels fixed. They do not measure the prevalence of harmful conduct. Their width shows how little a selected review alone determines a population-wide ranking.

Reconciliation starts with the public catalog, DOI uniqueness, coverage, and journal totals. The calculation preserves existing review labels and leaves missing labels unresolved. The [collection protocol](../../01_Resources/13_Consumer_Agency_and_Recent_Research/README.md) records dates, versions, retrieval attempts, and access gaps.

Python source: [assess_coverage.py](../../03_Data_and_Code/Consumer_Agency_Literature/assess_coverage.py).

```python
"""Reconcile the journal census, full-text availability, and review denominators."""
from pathlib import Path
import json
import pandas as pd

HERE = Path(__file__).resolve().parent
LIBRARY = HERE.parents[1] / "01_Resources/13_Consumer_Agency_and_Recent_Research"


def main():
    data = pd.DataFrame(json.loads((LIBRARY / "catalog.json").read_text())["resources"])
    assert data.doi.is_unique and data.id.is_unique
    eligible = data.research_screen_eligible.eq(True)
    downloaded = data.download_status.eq("downloaded")
    reviewed = data.review_status.ne("not_reviewed")
    assert not (downloaded & ~eligible).any()
    assert not (downloaded & ~reviewed).any()
    table = data.assign(eligible=eligible.astype(int), downloaded=downloaded.astype(int),
                        reviewed=reviewed.astype(int)).groupby("journal").agg(
        doi_records=("doi", "size"), eligible=("eligible", "sum"),
        downloaded=("downloaded", "sum"), reviewed=("reviewed", "sum"))
    table["access_gaps"] = table.eligible - table.downloaded
    table["download_share_of_eligible"] = table.downloaded / table.eligible
    assert table.doi_records.sum() == len(data)
    assert table.access_gaps.sum() == sum(eligible & ~downloaded)
    # Worst-case bounds use the same eligible-record denominator at both ends.
    # They concern the eventual coding label, not the prevalence of actual harm.
    feature = "social_cues"
    known_positive = int(pd.to_numeric(data.loc[eligible & reviewed, feature]).sum())
    unknown = int(sum(eligible & ~reviewed))
    denominator = int(eligible.sum())
    bounds = {"feature": feature, "eligible": denominator, "reviewed_positive": known_positive,
              "unreviewed": unknown, "lower_bound": known_positive / denominator,
              "upper_bound": (known_positive + unknown) / denominator}
    output = HERE / "results"
    output.mkdir(exist_ok=True)
    table.to_csv(output / "coverage_by_journal.csv")
    (output / "missing_evidence_bounds.json").write_text(json.dumps(bounds, indent=2) + "\n")
    print(table.to_string())
    print(json.dumps(bounds, indent=2))


if __name__ == "__main__":
    main()
```

## 2.21 Follow-up Time and the Shelf Life of AI Findings

\noindent A manager deciding whether to rely on an earlier AI result needs to distinguish the age of the evidence from evidence that its effect has changed. A selected panel contains fifty claims and twenty models [(Queen and Zou, 2026)](https://zou-group.github.io/llm-claims-shelf-life/). The released classifications contain 22 expired, seventeen weakened, eight persistent, and three strengthened findings. Eight of the 1,000 model-claim comparisons are flagged as unreliable. The selection of claims, tested configurations, and classification rule define the population behind these counts.

The study puts different outcomes on a relative-effect scale. For an outcome $v$ with reference value $a$ and claim-absent value $v_0$, the transformation is $e=(v-v_0)/(a-v_0)$. An effect of one matches the reference magnitude; zero matches the specified null. The reference and null must be distinct and measured in the same units. Relative effects preserve change within a defined metric. They do not put the commercial costs of different failures on a common scale.

The mean time from publication to estimated expiration is 15.75 months among the 22 expired claims. This conditions on having reached the event. The other 28 observations provide information about how long a finding remained unexpired before observation ended. Removing them selects findings that expired soon enough to be observed. Treating their follow-up times as expiration dates would instead invent events.

### 2.21.1 Censoring and Comparable Follow-up

\noindent Let $t_j$ be a distinct estimated expiration time measured in months after publication. Let $n_j$ count claims still observed and unexpired immediately before $t_j$, and let $d_j$ count expirations at that time. The Kaplan-Meier estimate of the share that remains unexpired through month $t$ is

$$
\widehat S(t)=\prod_{t_j\leq t}\left(1-\frac{d_j}{n_j}\right).
$$

An unexpired claim leaves the risk set at its last follow-up date without contributing an expiration. Events are counted before censoring at tied times. Comparing $1-\widehat S(t)$ at a common horizon separates elapsed follow-up from the snapshot's mixture of older and newer papers. A population survival interpretation requires censoring that is independent of event time under the chosen conditioning variables. Publication cohorts and purposeful selection can challenge that condition.

![Estimated expiration shares are 4.0% at six months, 16.0% at twelve months, and 38.9% at twenty-four months. The step calculation retains all fifty selected claims, with 28 right-censored observations. Published estimated dates are treated as fixed.](../figures/M02_claim_followup.png)

The displayed curve reuses the released point estimates. Several expiration dates are estimated within intervals, and two follow a count of recent models. The calculation does not propagate date uncertainty or fit an interval-censoring model. A smooth trend across model releases compares configurations with different default reasoning budgets. It therefore describes changes across those configurations, with calendar time and model design varying together. The [source record](../../01_Resources/14_LLM_Evidence_and_Revalidation/README.md) retains these distinctions.

### 2.21.2 Reproduce the Published Summary

\noindent A valid summary requires unique claim-model identifiers, preserved unreliable comparisons, and classifications that agree across the released files. Follow-up calculations use the pinned public snapshot and the published estimated dates. Model-level threshold counts concern individual point estimates; the source's fitted classifications use additional rules and uncertainty.


Python source: [summarize_snapshot.py](../../03_Data_and_Code/LLM_Revalidation/summarize_snapshot.py).

```python
"""Summarize published LLM claim results; no model calls or trend refitting."""
from pathlib import Path
from datetime import date
from collections import Counter
import csv
import json
import statistics

HERE = Path(__file__).resolve().parent
SOURCE = HERE.parents[1] / "01_Resources/14_LLM_Evidence_and_Revalidation/source_tables"
END = date(2026, 9, 30)
MONTH = 365.25 / 12


def survival(times, events, horizon):
    """Kaplan-Meier survival, with events before censoring at tied times."""
    if len(times) != len(events) or not times:
        raise ValueError("Equal nonempty time and event lists are required")
    if any(t < 0 for t in times) or any(e not in (0, 1) for e in events):
        raise ValueError("Invalid follow-up time or event indicator")
    result = 1.0
    for time in sorted(set(t for t in times if t <= horizon)):
        at_risk = sum(t >= time for t in times)
        events_now = sum(e for t, e in zip(times, events) if t == time)
        result *= 1 - events_now / at_risk
    return result


def write_csv(path, rows):
    with path.open("w", newline="") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def main():
    claims = list(csv.DictReader((SOURCE / "claims.csv").open()))
    panel = list(csv.DictReader((SOURCE / "panel_values.csv").open()))
    fitted = json.loads((SOURCE / "post_results.json").read_text())["claims"]
    assert len({c["blog_id"] for c in claims}) == len(claims) == 50
    assert len({(r["blog_id"], r["model"]) for r in panel}) == len(panel) == 1000
    assert len({r["model"] for r in panel}) == 20
    assert {r["reliable"] for r in panel} <= {"True", "False"}
    assert all(sum(r["blog_id"] == c["blog_id"] for r in panel) == 20 for c in claims)
    aliases = {"dead": "expired", "attenuated": "weakened"}
    labels = {c["blog_id"]: aliases.get(c["verdict"], c["verdict"]) for c in claims}
    assert set(labels) == {c["id"] for c in fitted}
    assert all(labels[c["id"]] == aliases.get(c["category"], c["category"]) for c in fitted)
    counts = Counter(labels.values())
    lifetimes = []
    for claim in sorted(fitted, key=lambda c: int(c["id"][1:])):
        start = date.fromisoformat(claim["paper_date"])
        event = int(labels[claim["id"]] == "expired")
        stop = date.fromisoformat(claim["death"]) if event else END
        assert start <= stop <= END
        lifetimes.append(dict(claim_id=claim["id"], paper_date=str(start),
            endpoint=str(stop), months=(stop - start).days / MONTH, event=event,
            endpoint_kind=claim["death_kind"] if event else "right_censored"))
    times = [r["months"] for r in lifetimes]
    events = [r["event"] for r in lifetimes]
    expired = [t for t, e in zip(times, events) if e]
    horizons = [dict(months=h, estimated_expired_share=1-survival(times, events, h))
                for h in (6, 12, 24)]
    curve = [dict(months=h, estimated_expired_share=1-survival(times, events, h))
             for h in sorted({0.0, 24.0} | {t for t in times if t <= 24})]
    verdict_rows = [dict(verdict=k, claims=counts[k], share=counts[k]/len(claims))
                    for k in ("expired", "weakened", "persists", "strengthened")]
    model_rows = []
    for model in sorted({r["model"] for r in panel}):
        selected = [r for r in panel if r["model"] == model]
        reliable = [r for r in selected if r["reliable"] == "True"]
        model_rows.append(dict(model=model, name=selected[0]["model_name"],
            reliable_pairs=len(reliable), unscorable_pairs=len(selected)-len(reliable),
            effects_at_or_below_point_two=sum(float(r["e"]) <= .2 for r in reliable)))
    citation_rows = [dict(model=r["model_name"], release=r["release"],
        fabricated_fraction=float(r["value"]), relative_effect=float(r["e"]),
        reliable=r["reliable"]) for r in panel if r["blog_id"] == "C11"]
    summary = dict(claims=len(claims), models=len(model_rows), pairs=len(panel),
        unreliable_pairs=sum(r["reliable"] == "False" for r in panel), verdicts=counts,
        expired_only_mean_months=statistics.mean(expired),
        expired_only_median_months=statistics.median(expired), horizons=horizons,
        observation_end=str(END),
        scope="Published fitted dates treated as fixed; no model runs, refits, or date-uncertainty propagation")
    output = HERE / "results"
    output.mkdir(exist_ok=True)
    for name, rows in [("verdicts", verdict_rows), ("lifetimes", lifetimes),
                       ("horizons", horizons), ("followup_curve", curve), ("model_counts", model_rows),
                       ("citation_fabrication", citation_rows)]:
        write_csv(output / (name + ".csv"), rows)
    (output / "snapshot_summary.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
```

## 2.22 Customer Differences and Changes Within Customers

\noindent A retailer deciding whether to revise its retention program needs to know how spending changes for the same customers. A distribution of spending levels answers a different question about the customer base. High-spending customers can remain far above low-spending customers while both groups change by nearly the same amount. Linking repeated observations preserves this distinction. The PyStatlas paired-comparison and estimation graphics [(Warin, n.d.)](https://warint.github.io/pystatlas/group-comparisons/) combine individual observations with the comparison of interest.

Consider eight synthetic customers observed in two complete one-month windows. Their initial spending is $20, $35, $50, $65, $80, $95, $110, and $125. The corresponding changes are $4, $6, $5, $5, $4, $6, $5, and $5. Every customer remains in the comparison, with equal weight. Mean spending rises from $72.50 to $77.50 per customer per month. The $5 increase is descriptive; these observations contain no untreated comparison from which to identify the program's causal effect.

For customer $i$, define the change as $d_i=y_{i,\mathrm{after}}-y_{i,\mathrm{before}}$. The average change and its estimated standard error under independent sampling of customer pairs are

$$
\bar d=\frac{1}{n}\sum_{i=1}^{n}d_i,
\qquad
\widehat{\mathrm{SE}}(\bar d)=\frac{s_d}{\sqrt n},
\qquad
s_d^2=s_{\mathrm{after}}^2+s_{\mathrm{before}}^2-2s_{\mathrm{before,after}}.
$$

Here $n$ counts customers, each variance uses denominator $n-1$, and $s_{\mathrm{before,after}}$ is the sample covariance of spending across the two windows. The covariance is positive because customers largely preserve their relative spending levels. Omitting it discards the information in the pairing. In these imposed observations, $s_d^2=4/7$ dollars squared and the paired standard error is $0.267. Treating the two windows as independent samples produces $18.402. That independence calculation is inapplicable to this paired design.

![Eight synthetic customers have spending levels between 20 and 130 dollars, with individual changes of 4, 5, or 6 dollars. Thin lines join each customer's two observations. The right panel plots all eight changes and their mean of 5 dollars, with a conditional 95% t interval from 4.368 to 5.632 dollars. The panels label their distinct quantities.](../figures/M02_paired_spending.png)

A 95% t interval is $\bar d\pm t_{0.975,n-1}s_d/\sqrt n$. Its exact sampling interpretation assumes independent normally distributed customer differences. Under that hypothetical model, the interval is [$4.368, $5.632]. The imposed observations themselves have no sampling uncertainty; the interval demonstrates what the stated sampling model would imply. With observed customer data, repeated households, store-level assignment, missing second-window records, and a small number of independent units require separate attention. A bootstrap should resample whole customer pairs when customers are the independent sampling unit.

### 2.22.1 Reproduce the Paired Comparison

\noindent The input contains one unique customer identifier and two dollar amounts per row. Empty values, nonfinite amounts, negative spending, and duplicate identifiers fail validation. The calculation preserves the complete pairs and exports the individual changes used in the right panel. Reordering complete rows preserves the result; rearranging only the second-period amounts changes the pairing and its uncertainty.

Python source: [paired_changes.py](../../03_Data_and_Code/Statistical_Graphics/paired_changes.py). From its directory, run `python paired_changes.py`. Input: `inputs/paired_spending.csv`; dependency: SciPy for the t critical value.

```python
"""Synthetic customer spending: preserve pairs when estimating mean change."""
from pathlib import Path
import csv
import json
import math
import statistics as st
from scipy.stats import t

HERE = Path(__file__).resolve().parent


def evaluate(rows):
    if len(rows) < 2:
        raise ValueError("At least two complete customer pairs are required")
    ids = [row["customer_id"] for row in rows]
    if any(not value for value in ids) or len(set(ids)) != len(ids):
        raise ValueError("Customer IDs must be nonempty and unique")
    before = [float(row["before_dollars"]) for row in rows]
    after = [float(row["after_dollars"]) for row in rows]
    if any(not math.isfinite(x) or x < 0 for x in before + after):
        raise ValueError("Spending must be finite and nonnegative")
    change = [b - a for a, b in zip(before, after)]
    n = len(rows)
    mean = st.mean(change)
    se = st.stdev(change) / math.sqrt(n)
    covariance = sum((a - st.mean(before)) * (b - st.mean(after))
                     for a, b in zip(before, after)) / (n - 1)
    independent_se = math.sqrt((st.variance(before) + st.variance(after)) / n)
    margin = float(t.ppf(0.975, df=n - 1)) * se
    return dict(customers=n, mean_before=st.mean(before),
                mean_after=st.mean(after), mean_change=mean,
                paired_standard_error=se, covariance=covariance,
                independent_standard_error=independent_se,
                ci_lower=mean - margin, ci_upper=mean + margin,
                ci_scope="Hypothetical iid normal customer differences; 95% t interval",
                data_scope="Eight imposed pairs; descriptive change, no causal effect")


def main():
    with (HERE / "inputs/paired_spending.csv").open(newline="") as stream:
        rows = list(csv.DictReader(stream))
    result = evaluate(rows)
    output = HERE / "results"
    output.mkdir(exist_ok=True)
    (output / "paired_changes.json").write_text(json.dumps(result, indent=2) + "\n")
    with (output / "customer_changes.csv").open("w", newline="") as stream:
        writer = csv.writer(stream, lineterminator="\n")
        writer.writerow(["customer_id", "change_dollars"])
        writer.writerows((r["customer_id"], float(r["after_dollars"])
                         - float(r["before_dollars"])) for r in rows)
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```

## 2.23 A Shaded Map and a Reachable Location

\noindent A retailer assessing service coverage needs to know which customer origins can reach an available outlet under specified travel conditions. Filling a map’s enclosed gap can expand its shaded area while leaving every modeled route unchanged.

Consider a synthetic road circuit forming a square two kilometers on each side. The graph has four corner nodes, each road edge takes two minutes, and the travel threshold from one corner is five minutes. All four nodes are reachable. An explicitly imposed footprint extends 0.1 kilometer to either side of the circuit with square corners. Its outer square has area $2.2^2=4.84$ square kilometers; the interior hole has area $1.8^2=3.24$. The corridor therefore shades 1.60 square kilometers. Filling its hole increases the shaded area to 4.84, while the reachable-node count remains four. The center has no connecting route in this graph.

![Filling a synthetic square footprint increases shaded area while leaving the four reachable graph nodes unchanged.](../figures/M02_map_footprint.png)

Population access requires a rule assigning people to origins and a travel comparison for each origin. Retain disconnected origins in the denominator. City2Graph's [buffer-isochrone example](https://city2graph.net/latest/examples/isochrone_holes.html) explains the corresponding distinction between reachable graph locations and optional polygon filling.

Graph preprocessing can change the population before a chart is drawn. GraCo's default largest-component selection excludes disconnected nodes, while its symmetrization averages reciprocal edge weights. Section 5.24 compares these operations with the original access population and provides complete Python for a separate compression example. An exclusion table should retain the omitted population and explain its role in the reported denominator.

Latitude and longitude are angular coordinates, so planar distances calculated directly from them have units of degrees. A suitable projection or geographical-distance formula supplies interpretable distance units. Matching coordinate systems alone does not establish meters. State the snapping and edge-weight rules, and assess these choices independently of whether an AI-generated map renders successfully.


Python source: [cartography.py](../../03_Data_and_Code/Retail_Accessibility/cartography.py)

```python
"""Exact synthetic square footprints; cartographic area and network access."""
from pathlib import Path
import json
import networkx as nx


def calculate():
    # A 2 km square road circuit; two minutes per edge, origin at one corner.
    g = nx.cycle_graph(4)
    nx.set_edge_attributes(g, 2, "minutes")
    reached = nx.single_source_dijkstra_path_length(g, 0, cutoff=5, weight="minutes")
    # Explicit square-corner footprint, 0.1 km to each side of the road loop.
    outer_area = 2.2 ** 2
    hole_area = 1.8 ** 2
    return {"synthetic": True, "threshold_minutes": 5,
            "corridor_area_km2": outer_area - hole_area,
            "filled_area_km2": outer_area, "added_area_km2": hole_area,
            "reached_nodes_before": len(reached), "reached_nodes_after": len(reached),
            "interpretation": "Filling the display polygon adds no graph nodes, links, or verified reachable locations."}


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=Path(__file__).resolve().parent / "results")
    output = parser.parse_args().output; output.mkdir(parents=True, exist_ok=True)
    result = calculate()
    (output / "cartography.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps(result, indent=2))
```

## 2.24 Source Mixtures and the Available Comparison

\noindent A retailer combines examples from product support and subscription management to train an assistant. Row validity and acceptable wording do not establish the effect of the combined data. A source tag may occur only with one task or response style, making their separate associations difficult to identify. Similar examples from another source can change which feature a model associates with the response.

Keep source, task, template, and context identifiers when assessing the training mixture. Compare their joint distribution as well as missing values and duplicates. An evaluation should include the combined model and the contexts in which customers use it. [Section 7.33](M07_Prediction_and_Machine_Learning.md) supplies a synthetic ridge comparison and a controlled research example in which clean contrasts strengthen a conditional association. That result motivates a mixture assessment; it does not imply that every addition of clean data creates an unwanted behavior.

## 2.25 Cancellation Requests and Recorded Completion

\noindent A service manager needs a queue of cancellation requests requiring review and a report of recorded cancellations by a cutoff. The reporting population contains four invented subscriptions, each associated with an invented account. The supplied file contains eight event rows. All dates and records are synthetic, and the cutoff is January 31, 2027, at 23:59 UTC. The subscription share uses the complete four-subscription roster; the review queue uses accepted requests.

The records include an exact duplicate, a request without a timestamp, a confirmation after the cutoff, and a confirmation dated before its request. Collapse the exact duplicate while retaining one copy, flag the untimed request, and exclude the later confirmation from the information set. A confirmation must reference an accepted request for the same subscription and occur no earlier than that request. These requirements leave four unique events: requests for subscriptions s1 and s2, a confirmation for s2, and a dated active observation for s3.

| Subscription | Accepted Evidence by the Cutoff | Review Consequence |
| --- | --- | --- |
| s1 | Request r1 without an accepted confirmation | Review r1 |
| s2 | Request r2 followed by confirmation c2 | Recorded cancellation |
| s3 | Active observation on January 30 | Retain its observation time |
| s4 | No accepted state observation | State remains unknown |

One of four subscriptions has a latest accepted cancellation confirmation, giving a recorded share of 25%. Counting any accepted request as completion raises this share to 50%. The extra 25 percentage points arise entirely from the definition. Request r1 remains in the review queue because its valid later confirmation was unavailable at the cutoff. This absence does not establish that cancellation failed outside the supplied records. Similarly, the active observation for s3 describes a dated record, while s4 has no accepted state evidence.

The program assigns each accepted event to a named class and the common parent ServiceRecord. It implements the classification and validation conditions directly in Python. It does not implement an OWL reasoner. Conflicting duplicates are rejected together; simultaneous conflicting state observations remain explicit. The same evidence therefore yields the same classification when the input rows are reordered.

Run `python3 03_Data_and_Code/Ontology_and_Evidence/assess_cancellations.py` from the repository root. The [input dictionary](../../03_Data_and_Code/Ontology_and_Evidence/DATA_DICTIONARY.md) defines every field, and `results/cancellations.json` retains flags, classification traces, the queue, and denominators. Moving the cutoff changes the information available to the report; it does not change the meaning of a request or confirmation.


Python source: [assess_cancellations.py](../../03_Data_and_Code/Ontology_and_Evidence/assess_cancellations.py)

```python
"""Assess synthetic cancellation evidence at a fixed reporting cutoff."""
from collections import defaultdict
from datetime import datetime
from pathlib import Path
import json

ROOT = Path(__file__).resolve().parent
EVENT_CLASS = {"request": "CancellationRequest",
               "confirmation": "CancellationConfirmation",
               "active_observation": "ActiveStatusObservation"}


def timestamp(value):
    parsed = datetime.fromisoformat(value)
    if parsed.tzinfo is None:
        raise ValueError("A timestamp must include a UTC offset")
    return parsed


def calculate(data):
    cutoff = timestamp(data["cutoff"])
    subscriptions = {s["subscription_id"]: s for s in data["subscriptions"]}
    if not subscriptions:
        raise ValueError("The reporting population must contain subscriptions")
    if len(subscriptions) != len(data["subscriptions"]):
        raise ValueError("Subscription identifiers must be unique")
    grouped = defaultdict(list)
    for event in data["events"]:
        grouped[event["event_id"]].append(event)
    flags, candidates = [], {}
    for event_id, copies in sorted(grouped.items()):
        if any(copy != copies[0] for copy in copies[1:]):
            flags.append({"event_id": event_id, "reason": "conflicting_duplicate",
                          "rows": len(copies)})
            continue
        event = copies[0]
        if len(copies) > 1:
            flags.append({"event_id": event_id, "reason": "exact_duplicate",
                          "rows": len(copies) - 1})
        reason = None
        if event["subscription_id"] not in subscriptions:
            reason = "unknown_subscription"
        elif event["kind"] not in EVENT_CLASS:
            reason = "unknown_event_kind"
        else:
            try:
                when = timestamp(event["at"])
                if when > cutoff:
                    reason = "after_cutoff"
            except (TypeError, ValueError):
                reason = "invalid_timestamp"
        if reason:
            flags.append({"event_id": event_id, "reason": reason, "rows": 1})
        else:
            candidates[event_id] = event
    requests = {k: v for k, v in candidates.items() if v["kind"] == "request"}
    valid = dict(candidates)
    for event_id, event in candidates.items():
        if event["kind"] != "confirmation":
            continue
        request = requests.get(event.get("request_id"))
        reason = None
        if request is None:
            reason = "missing_valid_request"
        elif request["subscription_id"] != event["subscription_id"]:
            reason = "subscription_mismatch"
        elif timestamp(event["at"]) < timestamp(request["at"]):
            reason = "confirmation_before_request"
        if reason:
            valid.pop(event_id)
            flags.append({"event_id": event_id, "reason": reason, "rows": 1})
    confirmations = [v for v in valid.values() if v["kind"] == "confirmation"]
    completed_requests = {v["request_id"] for v in confirmations}
    queue = sorted(set(requests) - completed_requests)
    evidence = []
    for subscription_id in sorted(subscriptions):
        events = [v for v in valid.values() if v["subscription_id"] == subscription_id]
        states = [v for v in events if v["kind"] in ("confirmation", "active_observation")]
        pending = [k for k in queue if requests[k]["subscription_id"] == subscription_id]
        if states:
            latest_time = max(timestamp(v["at"]) for v in states)
            latest = [v for v in states if timestamp(v["at"]) == latest_time]
            if len({v["kind"] for v in latest}) > 1:
                state = "conflicting_state_observations"
            else:
                state = ("recorded_cancellation" if latest[0]["kind"] == "confirmation"
                         else "observed_active")
            observed_at = latest_time.isoformat()
        else:
            state = "request_without_confirmation" if pending else "unknown"
            observed_at = None
        evidence.append({"subscription_id": subscription_id, "evidence_state": state,
                         "state_observed_at": observed_at, "requests_to_review": pending})
    correct_cancelled = sorted(r["subscription_id"] for r in evidence
                               if r["evidence_state"] == "recorded_cancellation")
    request_as_completion = sorted({v["subscription_id"] for v in requests.values()})
    traces = [{"event_id": k, "asserted_kind": v["kind"],
               "modeled_class": EVENT_CLASS[v["kind"]],
               "parent_class": "ServiceRecord",
               "subscription_id": v["subscription_id"], "at": v["at"]}
              for k, v in sorted(valid.items())]
    return {"synthetic": True, "cutoff": data["cutoff"],
            "raw_rows": len(data["events"]), "accepted_unique_events": len(valid),
            "subscription_denominator": len(subscriptions),
            "valid_request_denominator": len(requests),
            "request_ids_to_review": queue,
            "confirmed_subscription_ids": correct_cancelled,
            "request_as_completion_subscription_ids": request_as_completion,
            "confirmed_share": len(correct_cancelled) / len(subscriptions),
            "request_as_completion_share": len(request_as_completion) / len(subscriptions),
            "flags": flags, "evidence": evidence, "classification_trace": traces}


if __name__ == "__main__":
    data = json.loads((ROOT / "data/cancellation_records.json").read_text())
    result = calculate(data)
    output = ROOT / "results"
    output.mkdir(exist_ok=True)
    (output / "cancellations.json").write_text(json.dumps(result, indent=2) + "\n")
    print(json.dumps({k: result[k] for k in ("accepted_unique_events",
          "request_ids_to_review", "confirmed_share", "request_as_completion_share")}, indent=2))
```

## 2.26 Digital Usage and the Customer a Firm Observes

\noindent A retailer wants to move appointment booking, coupons, and cancellation requests into its app. An area with extensive computer use may appear ready for digital service. That inference depends on whether the recorded activities describe the tasks customers must complete. A person who watches video on a laptop may need help with identity verification on a phone. Application minutes describe behavior under an observation system; a service decision also requires evidence about customers' goals, available devices, and completed requests.

Geographic usage indices are constructed from consenting consumer Windows devices observed from October 2022 through March 2023 [(Pereira et al., 2026)](https://www.nature.com/articles/s41467-026-78689-1). The source includes desktops, laptops, and some tablets. Smartphones and other operating systems fall outside that device population. Browser activity combines many tasks, including web applications that might otherwise resemble document creation or email. The study's media and information index, MCI, and content creation and computational index, CCI, summarize different application groups. Their values are composite scores without a percentage or minutes interpretation.

The public release contains one row for each of 28,561 postal identifiers, including 1,253 labeled Illinois. It contains two indices and a state identifier. It supplies no individual records, device counts, app-category minutes, or customer outcomes. The unweighted correlation between the two indices is 0.522 across released areas. Equal area weights give a small postal area the same influence as a large one; they do not estimate the correlation across people or devices.

![The observation process connects consenting Windows devices, recorded application categories, and private geographic aggregation. Direct evidence on customer tasks is a separate input to the service decision.](../figures/M02_digital_measurement.png)

The indices use application weights derived from principal-component loadings and aggregate activity using minute weights. Differential privacy limits the incremental disclosure associated with the defined neighboring device records; the supplement reports a total privacy parameter of $\epsilon=4.1$. This protection does not establish representative device coverage or validate an index as a measure of customer ability. Both the observation process and the aggregation rule matter for interpretation.

### 2.26.1 Geographic Identifiers and Open-Ended Income Values

\noindent Postal codes require string storage. The released CSV omits a leading zero from 2,214 four-digit values. Restoring five-character identifiers precedes matching and uniqueness checks. A numerical average of postal identifiers would have no useful geographic interpretation.

The Census Bureau's ZIP Code Tabulation Areas, or ZCTAs, approximate postal-code areas using Census blocks. Matching their five-character identifiers supplies a reproducible contextual comparison; it does not establish identical geographic populations. All released identifiers match the archived 2021 ACS and Gazetteer extracts. The ACS estimates summarize 2017–2021, while application activity comes from the later six-month period. These dates allow an association between earlier area characteristics and later usage, with no claim that each resident or device is observed in both sources.

The Census income field contains 50 open-ended boundary values among the released areas. Codes 2,499 and 250,001 represent the lower and upper income intervals. Treating them as exact dollar amounts would impose unsupported values. Preserve the codes and an exclusion flag, and use the remaining 28,511 areas for the common regression sample. The maps and clustering retain all released Illinois areas because they use neither income nor the regression restriction.

Education is the share of people aged 25 or older with a bachelor's degree or higher. Broadband is the share of households with broadband of any type. Their denominators differ. Retaining the original estimates and margins of error permits later measurement work; the descriptive regressions below do not propagate ACS sampling error or the privacy mechanism's noise.

### 2.26.2 Complete Python Assessment and Geographic Join

\noindent From the repository root, run `python3 03_Data_and_Code/Digital_Usage/assess_release.py`. Python 3.12 with NumPy 2.3.5 and pandas 2.2.3 reproduces the saved outputs. The program verifies the exact released CSV hash, validates identifiers, retains all released rows, creates Census ratios, flags open-ended income codes, and writes `joined_areas.csv`, the Illinois map table, and sample counts. Archived Census extracts make this analysis independent of network access.

Python source: [assess_release.py](../../03_Data_and_Code/Digital_Usage/assess_release.py).

```python
"""Assess the public digital-usage release and join Census areas by identifier."""
import hashlib
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
RESULTS = ROOT / "results"
RAW_HASH = "23c3c6f719114ba08366fe4fca246c2bdb1e1b49cd7237c3027b1d2c6fd6b96f"


def zip_strings(values):
    values = values.astype("string")
    if not values.str.fullmatch(r"\d{4,5}").fillna(False).all():
        raise ValueError("Expected four- or five-digit postal identifiers")
    return values.str.zfill(5)


def nonnegative(values):
    values = pd.to_numeric(values, errors="coerce")
    return values.where(values >= 0)


def ratio(numerator, denominator):
    result = numerator / denominator.where(denominator > 0)
    return result.where(result.between(0, 1))


def main():
    path = ROOT / "data/published_indices.csv"
    assert hashlib.sha256(path.read_bytes()).hexdigest() == RAW_HASH
    raw = pd.read_csv(path, dtype={"ZIP_CODE": "string"})
    assert list(raw.columns) == ["ZIP_CODE", "STATE",
        "MEDIA AND INFORMATION INDEX", "CONTENT CREATION AND COMPUTATIONAL INDEX"]
    data = raw.rename(columns={"ZIP_CODE": "zip", "STATE": "state",
        "MEDIA AND INFORMATION INDEX": "mci",
        "CONTENT CREATION AND COMPUTATIONAL INDEX": "cci"})
    data["zip"] = zip_strings(data["zip"])
    assert data["zip"].is_unique and len(data) == 28561
    assert data.notna().all().all()
    assert np.isfinite(data[["mci", "cci"]].to_numpy()).all()
    census = pd.read_csv(ROOT / "data/acs2021_zcta.csv", dtype="string")
    assert census["zcta"].is_unique
    for field in census.columns.drop("zcta"):
        census[field] = nonnegative(census[field])
    # Boundary codes denote open-ended median categories, not dollar values.
    census["income_boundary"] = census["B19013_E001"].isin([2499, 250001])
    census["income_10k"] = census["B19013_E001"].where(
        ~census["income_boundary"]) / 10000
    census["college_share"] = ratio(census[
        [f"B15003_E{n:03d}" for n in [22, 23, 24, 25]]].sum(axis=1, min_count=4),
        census["B15003_E001"])
    census["broadband_share"] = ratio(census["B28002_E004"], census["B28002_E001"])
    data = data.merge(census, left_on="zip", right_on="zcta", how="left",
                      validate="one_to_one", indicator="census_match")
    geography = pd.read_csv(ROOT / "data/zcta_coordinates.csv",
                            dtype={"zcta": "string"})
    data = data.merge(geography, left_on="zip", right_on="zcta", how="left",
                      validate="one_to_one", suffixes=("", "_coordinate"))
    assert len(data) == len(raw)
    data["regression_eligible"] = data[
        ["income_10k", "college_share", "broadband_share"]].notna().all(axis=1)
    # Every released ZIP remains in this table, including unmatched records.
    RESULTS.mkdir(exist_ok=True)
    data.to_csv(RESULTS / "joined_areas.csv", index=False, lineterminator="\n")
    il = data.loc[data.state.eq("IL")].copy()
    # Each point is a Census internal point matched by identifier, not a person.
    for index in ["mci", "cci"]:
        il[index + "_z"] = (il[index] - il[index].mean()) / il[index].std(ddof=0)
    il[["zip", "latitude", "longitude", "mci", "cci", "mci_z", "cci_z"]].to_csv(
        RESULTS / "illinois_map.csv", index=False, lineterminator="\n")
    summary = {"released_rows": len(data), "states_and_dc": data.state.nunique(),
        "four_digit_codes_restored": int(raw.ZIP_CODE.str.len().eq(4).sum()),
        "census_matches": int(data.census_match.eq("both").sum()),
        "regression_eligible": int(data.regression_eligible.sum()),
        "income_boundary_codes": int(data.income_boundary.sum()),
        "illinois_rows": len(il), "illinois_mapped": int(il.latitude.notna().sum()),
        "index_correlation_equal_zip_weights": float(data.mci.corr(data.cci)),
        "illinois_regression_eligible": int(il.regression_eligible.sum())}
    data.groupby("state", observed=True).agg(released=("zip", "size"),
        eligible=("regression_eligible", "sum")).to_csv(RESULTS / "state_coverage.csv")
    (RESULTS / "assessment.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    main()
```

### 2.26.3 The Same Scale Across Two Geographic Comparisons

\noindent An area can be above the Illinois average on one application index and below it on the other. Standardizing each index by its own Illinois mean and population standard deviation expresses both comparisons in standard-deviation units. Blue circles are below minus one, gray crosses lie between minus one and one, and orange triangles exceed one. The thresholds are identical across panels; their original index values differ. Each Census internal point represents an area rather than a resident, device, or boundary polygon.

![Two Illinois point maps use the same three standardized-score intervals for MCI and CCI. Equal area weights and fixed axes preserve the geographic comparison; the points describe 1,253 released areas.](../figures/M02_digital_geography.png)

Dense groups of points can reflect many small postal areas. Their visual concentration does not establish a concentration of customers. The companion CSV preserves the original scores, standardized scores, and coordinates so that a reader can compare a named area directly. A retailer should collect service-task evidence before using the map to allocate support or remove a channel.

### 2.26.4 Reconstruct the Census Extracts

\noindent The three archived Census tables are B19013, B15003, and B28002 from the 2021 five-year table-based Summary File. Download the exact files identified in the [data manifest](../../03_Data_and_Code/Digital_Usage/manifest.json), along with the 2021 national ZCTA Gazetteer ZIP, into a directory. Run `python3 03_Data_and_Code/Digital_Usage/prepare_census.py --source-dir PATH`. The extraction retains summary level `860Z200US`, selected estimates and their margins of error, and Gazetteer internal-point coordinates. It records source hashes and rejects duplicate identifiers within a table.

Python source: [prepare_census.py](../../03_Data_and_Code/Digital_Usage/prepare_census.py).

```python
"""Extract archived Census ZCTA tables from downloaded official source files.

Usage: python prepare_census.py --source-dir PATH
Download URLs and SHA256 hashes are in manifest.json. No network calls occur.
"""
import argparse
import csv
import hashlib
import io
import json
from pathlib import Path
import zipfile

ROOT = Path(__file__).resolve().parent
FIELDS = {"b19013": [1], "b15003": [1, 22, 23, 24, 25],
          "b28002": [1, 4]}


def prepare(source):
    rows, sources = {}, []
    for table, numbers in FIELDS.items():
        path = source / f"{table}.dat"
        fields = [f"{table.upper()}_{kind}{n:03d}"
                  for n in numbers for kind in ["E", "M"]]
        seen = set()
        with path.open() as stream:
            for row in csv.DictReader(stream, delimiter="|"):
                geo = row["GEO_ID"]
                if not geo.startswith("860Z200US"):
                    continue
                code = geo[-5:]
                if code in seen:
                    raise ValueError(f"Duplicate ZCTA in {table}: {code}")
                seen.add(code)
                rows.setdefault(code, {"zcta": code}).update(
                    {field: row[field] for field in fields})
        sources.append({"file": path.name, "zctas": len(seen),
                        "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    columns = ["zcta"] + [f"{t.upper()}_{k}{n:03d}" for t, ns in
                         FIELDS.items() for n in ns for k in ["E", "M"]]
    with (ROOT / "data/acs2021_zcta.csv").open("w", newline="") as out:
        writer = csv.DictWriter(out, columns, lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows[c] for c in sorted(rows))
    path = source / "gazetteer2021.zip"
    with zipfile.ZipFile(path) as archive:
        raw = archive.read("2021_Gaz_zcta_national.txt").decode()
    reader = csv.DictReader(io.StringIO(raw), delimiter="\t")
    reader.fieldnames = [x.strip() for x in reader.fieldnames]
    with (ROOT / "data/zcta_coordinates.csv").open("w", newline="") as out:
        writer = csv.writer(out, lineterminator="\n")
        writer.writerow(["zcta", "latitude", "longitude"])
        for row in reader:
            writer.writerow([row["GEOID"], row["INTPTLAT"].strip(),
                             row["INTPTLONG"].strip()])
    sources.append({"file": path.name,
                    "sha256": hashlib.sha256(path.read_bytes()).hexdigest()})
    (ROOT / "results/census_extraction.json").write_text(
        json.dumps(sources, indent=2) + "\n")


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--source-dir", type=Path, required=True)
    prepare(parser.parse_args().source_dir)
```

## 2.27 Verify an Index Before Interpreting Its Differences

\noindent A customer-service manager wants to know whether an index gives greater weight to frequent users. The answer depends on two transformations: how application minutes become a device score and how device scores become an area score. A worked numerical example can reveal this distinction before the much larger dataset is used.

The paper's supplement reports the transformation $x=\log_2(1+\text{minutes})$ in Equation S1. Using its rounded MCI category weights, this rule produces the second numeric column below for the three devices in Table 2. The displayed source values are reproduced to two decimal places by taking the natural logarithm of positive minutes and assigning zero at zero minutes. That agreement identifies an alternative calculation consistent with the toy table. The transformation used in the private production pipeline remains unresolved.

| Illustrative Device | Published MCI | Equation S1 | Natural Log of Positive Minutes |
| --- | ---: | ---: | ---: |
| 1 | 4.46 | 6.4765 | 4.4603 |
| 2 | 3.09 | 4.4847 | 3.0887 |
| 3 | 3.47 | 5.0689 | 3.4678 |

The rounded weights sum to 0.996. Renormalizing them would introduce another change and does not explain the difference between the table and equation. Preserve the supplied weights when testing the published calculation, then investigate alternative conventions explicitly.

The area aggregation gives greater weight to devices with more category-group minutes. For the three displayed scores, the equal-device mean is 3.6733 and the minute-weighted mean is 3.6304. Device 2 has the lowest score and the most minutes, so weighting lowers the average. A change in the area index could therefore follow a change in the relative activity of existing devices even if their individual scores were fixed.

The public release and paper also report different geographic counts. The CSV has 28,561 rows; Figure 3 reports 30,776; supplementary sections and its flow diagram report further samples. Their relationship is not fully reconciled in the released files. State the release version, hash, and actual analysis denominator rather than treating every reported count as the same population. These checks concern the reproducibility of particular claims and do not determine the validity of every result in the study.

Run `python3 03_Data_and_Code/Digital_Usage/verify_index.py` to reconstruct the two transformations and aggregation rules. The inputs are the supplement's illustrative devices, separate from the released geographic observations.

Python source: [verify_index.py](../../03_Data_and_Code/Digital_Usage/verify_index.py).

```python
"""Recompute the supplement's three-device illustration under two transforms."""
import json
from pathlib import Path
import numpy as np
import pandas as pd

ROOT = Path(__file__).resolve().parent
# Supplement Table 1's rounded MCI weights and Table 2's illustrative minutes.
WEIGHTS = np.array([.212, .263, .132, .098, .082, .142, .067])
MINUTES = np.array([[30, 200, 100, 25, 5, 600, 300],
                    [0, 15, 120, 0, 360, 1200, 45],
                    [10, 20, 45, 30, 20, 500, 30]], dtype=float)
PUBLISHED = np.array([4.46, 3.09, 3.47])


def compare():
    stated = np.log2(1 + MINUTES) @ WEIGHTS
    positive_log = np.zeros_like(MINUTES)
    np.log(MINUTES, out=positive_log, where=MINUTES > 0)
    alternative = positive_log @ WEIGHTS
    return stated, alternative


def main():
    stated, alternative = compare()
    totals = MINUTES.sum(axis=1)
    table = pd.DataFrame({"device": [1, 2, 3], "minutes": totals,
        "published_mci": PUBLISHED, "equation_s1": stated,
        "log_positive_minutes_zero_at_zero": alternative})
    table.to_csv(ROOT / "results/index_check.csv", index=False)
    summary = {"rounded_weights_sum": float(WEIGHTS.sum()),
        "equal_device_mean_of_displayed_values": float(PUBLISHED.mean()),
        "minute_weighted_mean_of_displayed_values": float(np.average(PUBLISHED, weights=totals)),
        "alternative_matches_displayed_rounding": bool(np.array_equal(np.round(alternative, 2), PUBLISHED)),
        "private_pipeline_transform": "unresolved"}
    (ROOT / "results/index_check.json").write_text(json.dumps(summary, indent=2) + "\n")
    print(table.to_string(index=False))


if __name__ == "__main__":
    main()
```

## 2.28 Electricity Prices, Household Bills, and the Unit of Harm

\noindent A utility deciding how to recover the cost of serving a data center must specify which customers pay, when they pay, and which charges enter their bills. The electricity working paper (Rana et al., 2026) measures quarterly revenue divided by electricity sold, separately for residential and industrial customers. Its main sample covers additions of at least 10 MW activated in 2020–2025 in bundled service territories. The industrial analysis includes 42 treated utilities; the residential analysis includes 41. An estimated change in this average has a defined economic meaning, but it leaves the distribution of household burdens unresolved. [Paper, §§4–5 and Tables 1–2](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7580459).

For a fixed set of households in one period, let $B_h$ be household $h$'s bill in dollars and $q_h$ its electricity use in MWh. The aggregate average is

$$
\bar p=\frac{\sum_h B_h}{\sum_h q_h}.
$$

The numerator includes the payments recorded as revenue, including applicable fixed charges and riders. Dividing by total use produces dollars per MWh. Changes in consumption, customer composition, tariff schedules, and cost allocation can change this ratio. A household's bill change additionally depends on its use and tariff. A percentage of income spent on electricity adds household income to the measurement problem.

Suppose 1,000 households each use one MWh in a month. An additional $2 charged to everyone and an additional $20 charged to 100 households both raise aggregate revenue by $2,000 and average revenue by $2/MWh. The concentrated allocation imposes a much larger burden on affected households. These synthetic allocations are computed by the complete program in §6.33 and saved in `data_center_incidence_illustration.csv`. The example establishes that the same aggregate can arise from different distributions; it supplies no estimate of actual household incidence.

The treatment categories also determine which comparison the evidence supports. The paper assigns centers owned by Amazon, Google, Meta, or Microsoft to its cloud-service category and every other owner to a third-party category. Appendix Table A.2 places Apple in the latter group, although Apple describes its own data centers as supporting its services alongside separate use of colocation facilities. The operational distinction is therefore between four named owners and other owners. Interpreting it as a difference in leasing business models requires facility-level evidence about operation, tenancy, contracts, and procurement. [Apple, Environmental Progress Report 2026](https://www.apple.com/environment/pdf/Apple_Environmental_Progress_Report_2026.pdf).

A clear data dictionary separates installed capacity in MW, actual electricity use in MWh, customer payments in dollars, and authority over the allocation of costs. Installed capacity permits electricity consumption; its amount and timing depend on utilization. A payment records a financial transaction; consent and an opportunity to challenge it require evidence about the procedure through which the obligation arose. Each distinction prevents an apparently precise dataset from answering a broader question by definition.

### 2.28.1 An Average Price Does Not Determine a Household Bill

\noindent A household plans for expenditure in dollars per month. An average electricity price measures dollars per unit of energy. For matched revenue $R$, sales $Q$, and customer-months $N$, define mean expenditure $\bar B=R/N$ and mean use $\bar q=Q/N$. The accounting identity is

$$
\bar B=\bar p\bar q,\qquad \bar p=R/Q.
$$

All quantities must cover the same customer class, service scope, and time interval. For a quarter, summing monthly customer counts produces customer-months; a single quarterly account count supplies a different denominator. This aggregate identity does not identify any particular household's tariff or bill. EIA describes revenue per kWh as a proxy for retail prices and publishes average monthly bills separately. [EIA measurement explanation](https://www.eia.gov/electricity/monthly/update/print-version.php), [sales, revenue, price, and bill tables](https://www.eia.gov/electricity/sales_revenue_price/).

Consider three synthetic months, each with the same 1,000 customer accounts:

| Scenario | Revenue (USD) | Sales (MWh) | Average Price (USD/MWh) | Mean Monthly Bill (USD) |
| --- | ---: | ---: | ---: | ---: |
| Baseline | 100,000 | 1,000 | 100 | 100 |
| Higher Use | 110,000 | 1,100 | 100 | 110 |
| Lower Use | 100,000 | 800 | 125 | 100 |

Flat average prices coexist with higher bills in the second row. Higher average prices coexist with unchanged bills in the third. These imposed comparisons establish the measurement distinction; they attribute neither use changes nor bill changes to data centers. A higher bill caused by hotter weather is a different causal claim from a higher tariff caused by infrastructure costs. A household that reduces heating or cooling may also sacrifice comfort while keeping expenditure stable.

The paper explicitly recognizes revenue per MWh, realized payments, riders, and regulatory allocation. Criticism should retain that institutional discussion. The unsupported extension occurs when a result for this ratio is treated as sufficient evidence about actual household expenditure, affordability, or absence of harm. Evidence about bills needs matched use and payments; affordability adds income and essential energy needs. Full runnable code for the table appears in §6.35 as `institutional_exposure.py`.

## 2.29 Percentages, Bills, and the Meaning of a Comparison

\noindent A manager comparing two learning tools needs a magnitude with a clear denominator. Google's public announcement reports rounded retention scores of 78% and 67%. Its opening paragraph correctly describes an 11-percentage-point difference, while a later result bullet calls it an 11% improvement. Subtraction gives 11 percentage points; dividing that difference by 67 gives a relative increase of approximately 16.42%. The rounded summaries support that arithmetic. Participant observations and a sampling design would be needed to reconstruct uncertainty. [Google Research announcement](https://research.google/blog/learn-your-way-reimagining-textbooks-with-generative-ai/).

The same discipline applies when an average electricity price is interpreted as a household bill. Let $R$ be matched monthly revenue in dollars, $S$ monthly sales in MWh, and $N$ the corresponding account-month count for the same customer class. Average revenue per MWh is $R/S$, and average usage is $S/N$. Their product gives average revenue per account-month:

$$
(R/S)(S/N)=R/N.
$$

The cancellation of sales is an accounting identity under matched definitions. A synthetic baseline has 1,000 accounts, revenue of USD 100,000, and sales of 1,000 MWh. With revenue of USD 110,000 and sales of 1,100 MWh, realized unit price remains USD 100/MWh while the average bill rises from USD 100 to USD 110. Both comparisons concern the same account count. A household's affordability also depends on its resources and essential needs, while a claim that the data center caused a change requires a credible counterfactual.

![Matched revenue, sales, and account-months connect realized price, average usage, and the average bill.](../figures/M02_price_and_bill.png)

The three boxes retain the units that cancel and the account-month denominator that remains. The synthetic comparison changes revenue and sales proportionately. Average price stays fixed while expenditure rises. The aggregate identity leaves the distribution of burdens across households unresolved.

The program below independently recomputes the existing synthetic table. The complete percentage and factorial calculations appear in §6.39. Changes to browser inputs in the accompanying [electricity case](../../08_Wiki/pilot/index.html) are hypothetical scenarios, with the baseline held fixed.

Python source: [bill_identity.py](../../03_Data_and_Code/Learning_Design/bill_identity.py)

```python
"""Recompute the existing synthetic bill table without external dependencies."""
import csv
from fractions import Fraction
from pathlib import Path

HERE = Path(__file__).resolve().parent
INPUT = HERE.parent / "Statistical_Inference/results/institutional_bills.csv"

def bill_from_units(price, use):
    """USD/MWh times MWh per account-month gives USD per account-month."""
    p, q = Fraction(str(price)), Fraction(str(use))
    if p < 0 or q <= 0:
        raise ValueError("Nonnegative price and positive usage required")
    return p * q

def comparisons():
    with INPUT.open() as f:
        rows = list(csv.DictReader(f))
    results = []
    for row in rows:
        revenue = Fraction(row["revenue_usd"])
        sales = Fraction(row["sales_mwh"])
        count = Fraction(row["customer_months"])
        if sales <= 0 or count <= 0:
            raise ValueError("Positive sales and account-month counts required")
        price, use = revenue / sales, sales / count
        bill = bill_from_units(price, use)
        assert bill == revenue / count
        results.append({"scenario": row["scenario"],
                        "price_usd_mwh": float(price),
                        "use_mwh_account_month": float(use),
                        "bill_usd_account_month": float(bill)})
    return results

def main():
    rows = comparisons()
    assert [r["bill_usd_account_month"] for r in rows] == [100, 110, 100]
    out = HERE / "results"
    out.mkdir(exist_ok=True)
    with (out / "bill_reference.csv").open("w", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)
    for row in rows:
        print(row)

if __name__ == "__main__":
    main()
```

## 2.30 Data Have a Production History

\noindent A utility needs records to calculate charges, collect payments, and comply with reporting rules. A household needs to know why its bill changed and whether a proposed development shifts costs onto it. These purposes overlap incompletely. A database optimized for invoicing may contain accurate charges while omitting project histories, developer guarantees, regulatory decisions, or the resources available to the household. The existence of many records therefore leaves a substantive question about which decisions they can inform.

Electricity consumption becomes evidence through a sequence of institutional decisions. A meter records consumption under a technical convention, and a billing system applies tariffs, credits, and adjustments to determine charges. An analyst then selects fields, reconciles account identities, and defines a comparison. Each stage creates a record for a particular purpose, so accurate metering can coexist with a final comparison that excludes relevant households or answers a different question.

A relational account identifies data through their role as prospective evidence [(Leonelli, 2015)](https://pmc.ncbi.nlm.nih.gov/articles/PMC4747116/). Particular data also differ from the phenomena inferred through them [(Bogen and Woodward, 1988)](https://joelvelasco.net/teaching/5330/bogen_woodward88-saving_the_phenomena.pdf). This distinction concerns scientific reasoning and differs from the phenomena–noumena distinction (Kant, 1781/1787). A pattern in utility revenue per MWh may be well measured while its interpretation as a household cost effect remains unsupported.

![Household events pass through collection, retention, linkage, and access before entering an analysis. Each gate has an institutional purpose and can exclude records. An accurate released row can coexist with incomplete evidence about the target population.](../figures/M02_data_production.png)

Collection, retention, linkage, and release should be assessed separately. A required field may be recorded reliably because payment depends on it. A long-term burden may remain unstudied because it crosses administrative systems and budgets. Confidentiality may protect a household, preserve commercial bargaining power, or impede scrutiny; the relevant policy and its application determine which explanation is supported. Political attention can change these incentives in either direction, including by creating new reporting duties or public investigations. Trace the actual process before assigning a motive to a missing variable.

## 2.31 Identical Public Records and Opposite Household Effects

\noindent Consider 400 synthetic households in four strata of 100. Each household's previous monthly bill is between USD 120 and USD 124. The benchmark holds weather, usage, tariffs unrelated to the project, household composition, and other time effects fixed, so the previous bill equals the constructed no-project bill for the current month. The changed object is the project's effect on the current bill. This construction makes the causal effect known to the example's creator; an ordinary before-and-after comparison would require additional identification conditions.

In world H, the project reduces each bill in strata A and B by USD 10 and increases each bill in C and D by USD 30. In world L, every bill falls by USD 10. The utility records every current bill in both worlds. Suppose the public release includes only A and B. These released records are identical across worlds, including account identifiers, prior bills, and current bills. They show a USD 10 mean decline, although the population effect is a USD 10 increase in H and a USD 10 decline in L. No method using only that release can distinguish the two worlds.

![In two synthetic populations of 400 households, the same 200 released records show a USD 10 monthly decline. The 200 unreleased effects are plus USD 30 in H and minus USD 10 in L, yielding population means of plus USD 10 and minus USD 10. Identical released records do not identify the population effect.](../figures/M02_selected_evidence.png)

For the finite target population, partitioning effects by release status gives the accounting identity

$$
\mu=\pi\mu_{\mathrm{released}}+(1-\pi)\mu_{\mathrm{unreleased}},
$$

where $\mu$ is the mean effect in USD per household-month, $\pi$ is the released share of the 400 households, and the two conditional means refer to the released and unreleased groups. Under the restricted release, $\pi=1/2$ and $\mu_{\mathrm{released}}=-10$. Suppose substantive information bounds every unreleased effect between USD $-20$ and USD $40$. The resulting population-mean interval is $[-15,15]$. These support limits are assumptions in the synthetic comparison. Without defensible finite limits, the release alone supplies no finite bound for the missing mean.

A broader release includes all of A and B and a simple random sample of 50 households from each of C and D. In H, its unweighted mean is $10/3$, or approximately USD 3.33. Known inclusion probabilities recover the target mean of USD 10 through inverse-probability weighting. A balanced release of 50 households per stratum also gives USD 10. Exact recovery in every draw follows from the constant effect within each constructed stratum; real stratified samples generally have sampling uncertainty. Weighting cannot repair the restricted release's zero inclusion probability for C and D without further information or restrictions.

Run `python3 03_Data_and_Code/Data_Production/data_availability.py` from the repository root. The program constructs both worlds, samples the releases with a fixed seed, and writes ledgers, public records, weighted comparisons, and support bounds to `03_Data_and_Code/Data_Production/results/`. Only the constructed ledgers contain both potential outcomes. The public releases omit the oracle fields. The [verification program](../../03_Data_and_Code/Data_Production/verify_example.py) checks independent population totals, identical public releases, weighting, row-order invariance, duplicate detection, and the error from treating unavailable effects as zero.

Python source: [data_availability.py](../../03_Data_and_Code/Data_Production/data_availability.py).

```python
"""Exact synthetic billing populations and institutionally selected evidence.

Run from any directory with Python 3.10+. No external data or dependencies.
Both potential outcomes are known only because this program constructs them.
"""
import csv
from fractions import Fraction
from pathlib import Path
from random import Random

HERE = Path(__file__).resolve().parent
OUT = HERE / "results"
GROUPS = "ABCD"
POLICIES = {"restricted": (100, 100, 0, 0),
            "broader": (100, 100, 50, 50),
            "balanced": (50, 50, 50, 50)}


def population(world):
    if world not in ("H", "L"):
        raise ValueError("Unknown synthetic world")
    rows = []
    for group in GROUPS:
        effect = 30 if world == "H" and group in "CD" else -10
        for i in range(100):
            previous = 120 + i % 5
            rows.append({"household_id": f"{group}{i:03d}", "group": group,
                         "previous_bill_usd": previous,
                         "current_bill_usd": previous + effect,
                         "no_project_bill_usd_oracle": previous,
                         "effect_usd_oracle": effect})
    return rows


def release(rows, policy):
    ids = [r["household_id"] for r in rows]
    if len(set(ids)) != len(ids):
        raise ValueError("Duplicate household")
    rng = Random(20261126)
    selected = []
    for group, count in zip(GROUPS, POLICIES[policy]):
        eligible = sorted((r for r in rows if r["group"] == group),
                          key=lambda r: r["household_id"])
        if len(eligible) != 100:
            raise ValueError("Expected 100 households in each stratum")
        inclusion = Fraction(count, len(eligible))
        for row in rng.sample(eligible, count):
            selected.append({k: row[k] for k in
                             ("household_id", "group", "previous_bill_usd",
                              "current_bill_usd")} | {"inclusion": inclusion})
    return sorted(selected, key=lambda r: r["household_id"])


def mean_change(rows):
    if not rows:
        raise ValueError("Empty observed sample")
    return Fraction(sum(r["current_bill_usd"] - r["previous_bill_usd"]
                        for r in rows), len(rows))


def weighted_mean(rows, policy):
    # The target is all 400 households, with equal population weights.
    if any(n == 0 for n in POLICIES[policy]):
        raise ValueError("Zero inclusion leaves target strata unsupported")
    return sum((Fraction(r["current_bill_usd"] - r["previous_bill_usd"])
                / r["inclusion"] for r in rows), Fraction(0)) / 400


def effect_bounds(observed_mean, coverage, lower, upper):
    if not (0 <= coverage <= 1 and lower <= upper):
        raise ValueError("Invalid coverage or support")
    return (coverage * observed_mean + (1 - coverage) * lower,
            coverage * observed_mean + (1 - coverage) * upper)


def construct():
    files = {}
    summaries = []
    for world in ("H", "L"):
        rows = population(world)
        files[f"synthetic_ledger_{world}.csv"] = rows
        target = Fraction(sum(r["effect_usd_oracle"] for r in rows), 400)
        for policy in POLICIES:
            observed = release(rows, policy)
            files[f"released_{world}_{policy}.csv"] = observed
            weighted = ("undefined" if policy == "restricted"
                        else weighted_mean(observed, policy))
            summaries.append({"world": world, "policy": policy,
                              "target_households": 400,
                              "released_households": len(observed),
                              "coverage": Fraction(len(observed), 400),
                              "released_mean_change_usd": mean_change(observed),
                              "target_mean_effect_usd_oracle": target,
                              "weighted_mean_change_usd": weighted})
    lower, upper = effect_bounds(Fraction(-10), Fraction(1, 2), -20, 40)
    files["bounds.csv"] = [{"observed_mean_usd": -10, "coverage": "1/2",
                            "missing_lower_usd_assumed": -20,
                            "missing_upper_usd_assumed": 40,
                            "population_lower_usd": lower,
                            "population_upper_usd": upper}]
    files["selection_comparisons.csv"] = summaries
    return files


def main():
    OUT.mkdir(exist_ok=True)
    for name, rows in construct().items():
        with (OUT / name).open("w", newline="") as stream:
            writer = csv.DictWriter(stream, fieldnames=list(rows[0]))
            writer.writeheader()
            writer.writerows(rows)
        print(name, len(rows), "synthetic rows")


if __name__ == "__main__":
    main()
```

## 2.32 Defining Harm Before Choosing Its Measure

A household can face a serious electricity burden through a higher bill, reduced essential consumption, disconnection risk, or an obligation to finance infrastructure. A dataset containing revenue per kWh represents one part of this situation. If an institution recognizes harm only through that variable, other interests lose standing before statistical analysis begins. The definition of the outcome therefore helps determine whose concerns the analysis can address.

Separate the object, its empirical representation, and the decision criterion. The object might be household expenditure; its representation might require matched billing records with consistent account and time coverage; the criterion might concern an avoidable burden on households with limited alternatives. Missing access to a measure leaves an evidential gap. It does not erase the object or justify treating its value as zero. Bills are empirically observable quantities, distinct from the Kantian question of the person as a free moral agent.

Apply the same distinction to targeted pricing. A purchase records acceptance under particular alternatives. It can support estimation of demand while leaving the customer's dependence, ability to switch, and authority over personal information unresolved. An adequate measurement plan names these interests and the records or testimony that could bear on them. It also states which normative judgments remain after those records are collected. M9 §§9.56–9.58 connects this choice of evidence to institutional responsibility.

## 2.33 A Dataset is a Created Object

An analyst asked to explain customer retention first needs to know what the firm counts as a retained customer. A subscription system may classify an account as retained whenever its cancellation has not been completed. That category can include customers who have already requested cancellation. The category has a defined administrative use, but a claim that these customers want to remain requires further evidence. The construction of the record shapes the distance between the recorded status and the managerial interpretation.

An artifact is an intentionally produced object with relevant intended features. Those features can include structure and recognized treatment as well as function; the maker must achieve sufficient success in producing the relevant kind of object (Thomasson, 2003, pp. 592–600; 2014, §§5.2–5.4). Applying this account to an organized dataset directs attention to the schema, observation unit, encoding, and practices that make it the object it is. The intended purpose can explain why these features were chosen. In a large organization, design responsibilities can be distributed across software developers, reporting teams, regulators, and earlier systems.

A dataset can be created successfully while containing inaccurate entries or providing poor evidence for a later question. Creating a table with account identifiers, timestamps, and defined fields establishes a representational object. Checking whether a particular request occurred requires comparison with the relevant event history. Establishing whether a cancellation procedure harms customers requires a further argument about their experience, alternatives, and the comparison being made. These are separate standards of success.

### 2.33.1 Events, Records, Versions, and Copies

Consider an actual cancellation request, its entry in a database, an exported dataset version, and two copies of that export. The request occurred at a particular time. The record represents that event through fields whose meaning depends on a schema. The version selects a population, cutoff, and set of fields. A physical file stores one encoding of those records. Each object has its own conditions for identity and correction.

For a dataset defined as records keyed by unique account identifier, rearranging rows preserves its contents. Two resulting files can have different byte hashes. Changing the observation unit from account to household, revising a status definition, or changing the cutoff can alter the represented comparison even when the filename stays constant. The identity rule should therefore specify what matters: bytes, keyed values, schema, provenance, or a governed release. A hash checks byte identity against a reference. It does not check whether the underlying events occurred.

![An event becomes a record through recording and a dataset version through field selection and definitions. Two files can encode the same keyed records in different row orders. The resulting subscription-status claim leaves customer consent unresolved. The synthetic example has six initial accounts, four requests, and one completed cancellation.](../figures/M02_artifact_identity.png)

The analogy with created fictional characters concerns origin, dependence, and persistence (Thomasson, 1999, chapter 3). A dataset version may survive the deletion of one copy. Its people and transactions retain an existence distinct from that representation. Treating the dataset as an artifact gives no reason to treat those people as fictional or the truth of every statement about them as a matter of institutional choice.

### 2.33.2 Prospective Evidence and Reuse

A billing table can function as evidence for whether an invoice was issued, while a different inquiry uses the same table to study household burdens. A relational account of data makes this evidential role central: the objects acquire significance through the questions, practices, and contexts in which they are used (Leonelli, 2015). The second inquiry must establish its own observation unit, measurement relation, and comparison. Accurate accounting records need not contain a ready-made answer to a welfare question.

For AI-assisted coding, specify both the requested output and the meaning of the inputs. A prompt asking for a retention model should state whether retention means an active contract, a completed payment, repeated use, or an expressed wish to continue. Inspect the generated transformations against that definition. A model can reproduce the supplied label with high accuracy while the label remains poorly suited to the decision.

## 2.34 Worked Example: Retention and Pending Cancellation

Suppose six synthetic accounts are subscribed at the start of January 2027. Four submit explicit cancellation requests during January. One request is completed before 00:00 UTC on February 1, while three remain pending at that cutoff. The other two accounts submit no request. No new subscription or other closure occurs. This constructed history holds events fixed and changes the fields made available for analysis.

The first release contains account identifiers and subscription status. It reports five retained accounts out of six, or 83.33%. The second release also contains request and completion indicators. It reports three pending requests out of four submitted requests, or 75%. Among the five retained accounts, three have pending requests, or 60%. The denominators answer different questions. All three descriptions are correct for the constructed history.

| Account | Retained at Cutoff | Request Submitted | Request Completed |
|---|---:|---:|---:|
| A | 1 | 0 | 0 |
| B | 0 | 1 | 1 |
| C | 1 | 1 | 0 |
| D | 1 | 1 | 0 |
| E | 1 | 1 | 0 |
| F | 1 | 0 | 0 |

The retention release measures an administrative status accurately. Interpreting it as evidence of voluntary loyalty overlooks the submitted requests. The expanded release makes those requests visible, but it still leaves their causes, the reason for delay, and subsequent customer choices unresolved. The three pending requests justify examining the completion process. Their presence alone does not identify a causal effect of a particular interface or establish a general rate of harmful cancellation practices.

The program constructs both releases from the same history, checks their shared columns, and reverses the row order in a second copy of the expanded release. Comparing records by account confirms equality under the declared identity rule, while SHA-256 hashes differ. The manifest records the purpose, cutoff, population, release relationship, and identity rule. It makes the artifact easier to inspect; the truth of an empirical claim would still require evidence beyond a self-description.

Python source: [data_artifacts.py](../../03_Data_and_Code/Data_Production/data_artifacts.py).

Run `python3 03_Data_and_Code/Data_Production/data_artifacts.py` from the repository root. Python 3.10 or later and the standard library are sufficient. Outputs appear in `03_Data_and_Code/Data_Production/artifact_results/`.

```python
"""Construct two views of six synthetic subscription accounts.

Run from any directory with Python 3.10 or later. Standard library only.
Outputs are written beside this script in artifact_results/.
"""
import csv
import hashlib
import io
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent / "artifact_results"
OUT.mkdir(exist_ok=True)
AS_OF = "2027-02-01T00:00:00Z"
ACCOUNTS = tuple("ABCDEF")
# All six accounts were subscribed at the start of January.
# These are explicit submitted requests, not inferred dissatisfaction.
REQUESTS = [
    {"account": "B", "requested": "2027-01-05T09:00:00Z",
     "completed": "2027-01-05T09:01:00Z"},
    {"account": "C", "requested": "2027-01-06T09:00:00Z",
     "completed": ""},
    {"account": "D", "requested": "2027-01-07T09:00:00Z",
     "completed": ""},
    {"account": "E", "requested": "2027-01-08T09:00:00Z",
     "completed": ""},
]
assert len(set(ACCOUNTS)) == len(ACCOUNTS) == 6
assert len({r["account"] for r in REQUESTS}) == len(REQUESTS)
assert all(r["account"] in ACCOUNTS for r in REQUESTS)
assert all(r["requested"] < AS_OF for r in REQUESTS)
assert all(not r["completed"] or
           r["requested"] <= r["completed"] < AS_OF for r in REQUESTS)

by_account = {r["account"]: r for r in REQUESTS}
retention_rows = []
assessment_rows = []
for account in ACCOUNTS:
    request = by_account.get(account)
    completed = bool(request and request["completed"])
    retained = int(not completed)
    retention_rows.append({"account": account, "retained": retained})
    assessment_rows.append({
        "account": account,
        "retained": retained,
        "request_submitted": int(request is not None),
        "request_completed": int(completed),
    })

def csv_text(rows, fields):
    buffer = io.StringIO(newline="")
    writer = csv.DictWriter(buffer, fieldnames=fields, lineterminator="\n")
    writer.writeheader()
    writer.writerows(rows)
    return buffer.getvalue()

def write_text(name, value):
    path = OUT / name
    path.write_text(value, encoding="utf-8", newline="")
    return hashlib.sha256(path.read_bytes()).hexdigest()

# V1 and V2 are different releases: V2 adds request information.
v1 = csv_text(retention_rows, ["account", "retained"])
v2 = csv_text(assessment_rows, list(assessment_rows[0]))
# Same V2 records and schema, with only row order changed.
v2_reordered = csv_text(list(reversed(assessment_rows)),
                        list(assessment_rows[0]))
hashes = {
    "retention_v1.csv": write_text("retention_v1.csv", v1),
    "assessment_v2.csv": write_text("assessment_v2.csv", v2),
    "assessment_v2_reordered.csv": write_text(
        "assessment_v2_reordered.csv", v2_reordered),
}

def keyed_records(text):
    rows = list(csv.DictReader(io.StringIO(text)))
    assert len({r["account"] for r in rows}) == len(rows)
    return {r["account"]: r for r in rows}

assert hashes["assessment_v2.csv"] != hashes["assessment_v2_reordered.csv"]
assert keyed_records(v2) == keyed_records(v2_reordered)
assert [{"account": r["account"], "retained": r["retained"]}
        for r in assessment_rows] == retention_rows

retained_count = sum(r["retained"] for r in retention_rows)
request_count = sum(r["request_submitted"] for r in assessment_rows)
completion_count = sum(r["request_completed"] for r in assessment_rows)
pending_count = request_count - completion_count
summary = {
    "synthetic": True, "as_of_utc": AS_OF,
    "initial_accounts": len(ACCOUNTS), "retained_accounts": retained_count,
    "submitted_requests": request_count, "completed_requests": completion_count,
    "pending_requests": pending_count,
    "retention_fraction": retained_count / len(ACCOUNTS),
    "pending_fraction_among_requests": pending_count / request_count,
    "pending_fraction_among_retained": pending_count / retained_count,
}
assert (retained_count, request_count, completion_count, pending_count) == (5, 4, 1, 3)
manifest = {
    "dataset": "Synthetic Subscription Records",
    "synthetic": True, "as_of_utc": AS_OF,
    "population": "Six accounts subscribed at the start of January 2027",
    "unit": "Account at the cutoff; one request at most per account",
    "v1_purpose": "Describe subscription status at the cutoff",
    "v2_purpose": "Also assess completion of submitted cancellation requests",
    "retained_definition": "No completed cancellation before the cutoff",
    "identity_rule": "Same schema and values by unique account; ignore row order",
    "v2_parent": "V1 plus the synthetic request history defined in the program",
    "files_sha256": hashes,
    "interpretation": "Counts describe status and request completion. They do not measure consent, satisfaction, or causal effects.",
}
write_text("summary.json", json.dumps(summary, indent=2) + "\n")
write_text("manifest.json", json.dumps(manifest, indent=2) + "\n")
print(json.dumps(summary, indent=2))
```

Changing the cutoff requires a new assessment of which requests and completions fall within the window. An empty completion field means pending at the specified cutoff in this constructed history. In an empirical system, the same empty field could arise from an unrecorded completion, a failed join, or a genuinely pending request. The data dictionary and recording process determine which interpretation is warranted.

### Further Reading

(Thomasson, 2003), [Realism and Human Kinds](https://doi.org/10.1111/j.1933-1592.2003.tb00309.x), §§2–3; (Thomasson, 2014), [Public Artifacts, Intentions, and Norms](https://www.amiethomasson.org/_files/ugd/63fc8a_840cc91860474dfa99802928543989fb.doc), §§5.2–5.4; (Thomasson, 1999), [Fiction and Metaphysics](https://www.cambridge.org/core/books/abs/fiction-and-metaphysics/fictional-characters-as-abstract-artifacts/CE4968D080D4B81C9DE76FF589C70017), chapter 3; (Leonelli, 2015), [What Counts as Scientific Data? A Relational Framework](https://pmc.ncbi.nlm.nih.gov/articles/PMC4747116/).

## 2.35 Reproducing a Result and Assessing Its Records

\noindent An insurer considering a form change needs evidence about truthful reporting. A public spreadsheet from a retracted signing study gives a different object to examine: whether the archived records have properties consistent with the reported process. The file contains 13,488 masked policy rows, up to four car slots per row, condition labels, and baseline and later odometer readings. It has documented evidence of fabrication and is used here as an artifact for investigation (Shu et al., 2012, retracted 2021; Simonsohn et al., 2021). Its values cannot establish actual customer behavior.

### 2.35.1 Observation Units and Preserved Features

\noindent Subtracting a car's baseline reading from its later reading gives a recorded mileage increment. The intervals between readings vary and are unknown, so the increment is not annual mileage. For the rounding comparison, use car 1, which is present for every policy; this avoids giving policies with several cars greater weight. Preserve missing slots for other cars. The archived font variable describes the formatting of the first baseline value, and the code checks it against the actual workbook font before using it.

The program independently recomputes the policy averages, font counts, increment distribution, rounding frequencies, and four-car matches from the licensed ResearchBox archive. Its file hash identifies the exact input. A stable hash establishes that readers used the same bytes; it does not establish that the records are true. Preserving the workbook also preserves formatting that would disappear in an ordinary CSV export.

| Car 1 Stratum | Multiples of 100 Miles | Policies | Percentage |
| --- | ---: | ---: | ---: |
| Calibri baseline | 1,884 | 6,744 | 27.94% |
| Calibri later reading | 84 | 6,744 | 1.25% |
| Cambria baseline | 79 | 6,744 | 1.17% |
| Cambria later reading | 68 | 6,744 | 1.01% |

The two font strata have equal size, and rounding differs sharply at baseline. A formatting difference by itself proves little. Different collection modes or processing histories can alter rounding. The relevant question is whether those alternatives fit the joint evidence and the documented workflow.

![For the archived car 1 readings, 27.94 percent of Calibri baseline values are multiples of 100 miles, compared with 1.25 percent of their later readings. Corresponding Cambria fractions are 1.17 and 1.01 percent. Every bar has 6,744 policies; these are descriptive properties of the challenged artifact.](../figures/M02_record_rounding.png)

### 2.35.2 Joint Patterns and Competing Explanations

\noindent Restrict the matching comparison to policies with all four baseline readings observed. There are 22 such records in each font group. Define a candidate match by requiring each of the four Cambria readings to lie between the corresponding Calibri reading and that reading plus 1,000 miles. Every Calibri record has exactly one candidate. Similarity across four measurements is more informative than an isolated pair of similar numbers because a proposed benign explanation must account for the joint pattern.

Car 1 increments range from 8 to 49,997 miles, with none at or above 50,000. The full ten-bin frequency table is saved with the results. A boundary could reflect a documented exclusion rule, censoring, or another transformation. Investigate those alternatives using the source and collection process before attributing a mechanism. The established fabrication assessment draws on a broader record than any single classroom diagnostic (Simonsohn et al., 2021).

These checks supply no probability that a named person fabricated data. Neither a font difference nor a failed replication establishes personal intention. Conversely, uncertainty about the person's identity does not restore the artifact's evidential reliability. A defensible response preserves the source, identifies the defect, limits the inference, and requests the records necessary to investigate it. M9 §§9.65.7–9.65.8 and §9.84 connect those actions to responsibility, maxims, and correction.

### 2.35.3 Complete Python Assessment

\noindent Run `python assess_records.py` from `03_Data_and_Code/Research_Integrity` with `openpyxl` installed. The unchanged workbook, codebook, source checksum, and license are supplied there. The program executes no workbook macros and modifies no source cells. It writes aggregate outputs with explicit denominators and verifies each stored policy average against the paired car readings.


Python source: [assess_records.py](../../03_Data_and_Code/Research_Integrity/assess_records.py)

```python
"""Read the public Study 3 artifact; report diagnostics, never a causal effect.

Run: python assess_records.py
Input: the unchanged CC BY 4.0 ResearchBox 336 workbook, described in README.md.
The archived observations contain evidence of fabrication. They are not a
validated record of insurance customers' behavior. No source workbook is edited.
"""
from collections import Counter
import csv
import hashlib
import json
from pathlib import Path
from statistics import mean

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "data" / "Study3_with_fonts.xlsx"
OUTPUT = ROOT / "results"
OUTPUT.mkdir(exist_ok=True)
digest = hashlib.sha256(SOURCE.read_bytes()).hexdigest()
expected = json.loads((ROOT / "source.json").read_text())["sha256"]
if digest != expected:
    raise ValueError("Source bytes changed; inspect and document the new version.")

book = load_workbook(SOURCE, read_only=True, data_only=True)
sheet = book["Data"]
cells = sheet.iter_rows()
names = [cell.value for cell in next(cells)]
records = []
for row in cells:
    record = dict(zip(names, (cell.value for cell in row)))
    record["actual_font"] = row[names.index("baseline_car1")].font.name
    records.append(record)
book.close()
if len({r["id"] for r in records}) != len(records):
    raise ValueError("Masked row identifiers are not unique.")
if any(r["font"] != r["actual_font"] for r in records):
    raise ValueError("Recorded font and workbook formatting disagree.")

def observed(value):
    return isinstance(value, (int, float)) and not isinstance(value, bool)

def write_csv(name, rows):
    with (OUTPUT / name).open("w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=list(rows[0]))
        writer.writeheader()
        writer.writerows(rows)

# Each row is a policy. Missing car slots stay missing. Differences are miles
# over varying, unknown intervals, so these values are not annual mileages.
for r in records:
    differences = [r[f"update_car{k}"] - r[f"baseline_car{k}"]
                   for k in range(1, 5)
                   if observed(r[f"baseline_car{k}"])
                   and observed(r[f"update_car{k}"])]
    if len(differences) != r["car_count"]:
        raise ValueError("Car count and paired measurements disagree.")
    if abs(mean(differences) - r["diff_average"]) > 1e-7:
        raise ValueError("Stored policy average does not reconcile.")

increments = [r["update_car1"] - r["baseline_car1"] for r in records]
histogram = []
for lower in range(0, 50000, 5000):
    count = sum(lower <= x < lower + 5000 for x in increments)
    histogram.append({"lower_miles": lower, "upper_exclusive_miles": lower + 5000,
                      "count": count, "denominator": len(increments)})
write_csv("car1_increments.csv", histogram)

rounding = []
for font in ("Calibri", "Cambria"):
    for time in ("baseline", "update"):
        # Car 1 avoids overweighting policies with more recorded cars.
        values = [r[f"{time}_car1"] for r in records if r["font"] == font]
        for multiple in (10, 100, 1000):
            count = sum(x % multiple == 0 for x in values)
            rounding.append({"font": font, "time": time, "multiple": multiple,
                             "count": count, "denominator": len(values),
                             "fraction": count / len(values)})
write_csv("rounding.csv", rounding)

# Restrict explicitly to policies with all four baseline car slots observed.
# A candidate pair must be close in every dimension, with directional offsets.
four = [r for r in records
        if all(observed(r[f"baseline_car{k}"]) for k in range(1, 5))]
left = [r for r in four if r["font"] == "Calibri"]
right = [r for r in four if r["font"] == "Cambria"]
matches = []
for a in left:
    candidates = [b for b in right
                  if all(0 <= b[f"baseline_car{k}"] - a[f"baseline_car{k}"] <= 1000
                         for k in range(1, 5))]
    matches.append(len(candidates))

groups = []
for label in ("Sign Top", "Sign Bottom"):
    rows = [r for r in records if r["condition"] == label]
    groups.append({"condition": label, "policies": len(rows),
                   "baseline_average_miles": mean(r["baseline_average"] for r in rows),
                   "increment_average_miles": mean(r["diff_average"] for r in rows)})
write_csv("condition_descriptions.csv", groups)
summary = {
    "source_sha256": digest, "policies": len(records),
    "font_counts": dict(Counter(r["font"] for r in records)),
    "car1_increment_min": min(increments), "car1_increment_max": max(increments),
    "car1_increment_below_zero": sum(x < 0 for x in increments),
    "car1_increment_at_least_50000": sum(x >= 50000 for x in increments),
    "complete_four_car_policies": len(four),
    "complete_four_car_calibri": len(left), "complete_four_car_cambria": len(right),
    "calibri_with_candidate": sum(n > 0 for n in matches),
    "calibri_with_exactly_one_candidate": sum(n == 1 for n in matches),
    "candidate_rule": "All four Cambria minus Calibri offsets in [0,1000] miles",
    "interpretation": "Descriptive properties of an archived, challenged artifact; no estimate of honesty or identification of a fabricator.",
}
(OUTPUT / "summary.json").write_text(json.dumps(summary, indent=2) + "\n")
print(json.dumps(summary, indent=2))
```

## 2.36 Preserved Records and the Authority to Revise

\noindent When a customer record changes, an analyst needs to distinguish a correction to the record from a change in its interpretation. Overwriting an old summary can remove the information needed to explain a prior decision. Preserving the original observation and adding a dated correction allows a reviewer to reconstruct what the decision maker knew and why the recommendation changed. The same principle applies to an AI-generated summary of a table or a customer interview.

Use separate identifiers for the source, the transformation, the claim, and the decision. A source record identifies its location, version, observation unit, and collection conditions. A derived record names the sources and computation. A decision record states the action, authorizing role, reasons, and any superseded decision. A checksum can detect whether the source bytes changed; it gives no independent evidence that the source correctly represents customer behavior. Provenance and substantive reliability therefore remain distinct features of the artifact.

The Python example in M9 §9.85.5 creates a fictional accepted decision and attempts to overwrite it through a function using exclusive file creation. The attempt fails. A second decision then withdraws the reassurance, identifies the earlier decision through `supersedes`, and retains the reason for correction. Both records remain available. This behavior is enforced within the example's function; a deployed system also needs permissions that prevent another writer from bypassing the function.

Preservation supports responsibility because a misleading interpretation can continue to influence reports after its source file changes. The analyst should identify the dependent claims, communicate the correction to their users, and retain the earlier source and reasoning. A valid historical record of an approval establishes that the approval occurred. It does not convert the approved assertion into a reliable description of the world. The distinction follows from separating the creation of an institutional artifact from the truth of what it represents (Thomasson, 2003; see M9 §9.60).


## 2.37 Statistical Forensics from Published Tables

\noindent A resident deciding whether to challenge a proposed electricity arrangement may have access to a published paper and its publicity while the underlying utility panel remains unavailable. The tables still impose restrictions on a defensible conclusion. Reported coefficients must agree with the narrative, uncertainty must accompany the comparison being made, and the measured outcome must represent the burden invoked in public discussion. Each failed restriction identifies a particular correction or further evidentiary requirement.

### 2.37.1 Rounding, Test Conventions, and Reporting Errors

\noindent A displayed number represents a set of possible unrounded values. For nearest rounding to $d$ decimal places, a conservative envelope for displayed $x$ is

$$
I(x,d)=[x-\tfrac12 10^{-d},\ x+\tfrac12 10^{-d}].
$$

The envelope includes both tie endpoints to avoid falsely flagging a value because the author's tie rule is unknown. Two entries purporting to report the same estimate are inconsistent under this rule when their envelopes do not intersect. A p-value reconstruction also needs the test family, tails, reference distribution, and any corrections. Automated extraction cannot establish those conditions from an isolated number [(Nuijten et al., 2016)](https://doi.org/10.3758/s13428-015-0664-2); [(Schmidt, 2017)](https://arxiv.org/abs/1610.01010v8).

The data-center paper reports a residential slope of 0.261 in Table 2, column 4, but uses 0.28 for the earlier-window comparison on p. 25. The envelopes [0.2605, 0.2615] and [0.275, 0.285] are disjoint. Ordinary rounding does not explain the discrepancy. Page 26 describes a Wald p-value of 0.101 as marginally significant despite the table's $p<0.10$ convention. Its entire envelope [0.1005, 0.1015] lies above that threshold (Rana et al., 2026). These findings require correction of the corresponding statements; neither establishes fabrication.

![Rounding leaves the table coefficient and the narrative coefficient in disjoint intervals. The reported contrast p-value also remains above the stated threshold throughout its rounding envelope.](../figures/M02_forensic_rounding.png)

Every one of the 48 nonblank coefficient/SE pairs in Tables 1–7 has a star category compatible with a normal reference after allowing displayed rounding. The preferred residential coefficient is one example where the reference matters: its star is compatible with the normal calculation and incompatible with a Student reference using 40 degrees of freedom. The source specifies clustered SEs without specifying that Student reference in its table notes. This is a request to resolve the test convention, rather than a demonstrated star error. Retaining compatible cases prevents a collection of selected flags from masquerading as a complete assessment.

### 2.37.2 Which Summary Statistics Are Possible?

\noindent Suppose four respondents choose integer ratings from 1 to 4. An unweighted mean of 2.25 is feasible because the responses can sum to 9. A mean reported as 2.26 to two decimals is infeasible: multiplying its rounding envelope by four gives [9.02, 9.06], which contains no integer. This is the principle behind GRIM [(Brown and Heathers, 2017)](https://doi.org/10.1177/1948550616673876).

The sample SD adds a joint restriction. With mean $\bar x$, sample size $n$, and sample SD $s$, the sum of squared observations satisfies

$$
\sum_i x_i^2=(n-1)s^2+n\bar x^2.
$$

For integer responses, both the sum and sum of squares must be integers with the same parity because $x_i^2-x_i$ is even. Their feasibility also depends on the response bounds. These restrictions motivate GRIMMER and its analytic formulation [(Anaya, 2016)](https://peerj.com/preprints/2400/); [(Allard, 2018)](https://aurelienallard.netlify.app/post/anaytic-grimmer-possibility-standard-deviations/). In the synthetic four-person example, mean 2.25 and SD 0.50 are compatible with [2, 2, 2, 3], while SD 0.60 is incompatible with every possible bounded sample at that mean and displayed precision.

A reconstruction supplies possible observations; it does not identify the original sample [(Heathers et al., 2018)](https://doi.org/10.7287/peerj.preprints.26968v1). Exhaustive enumeration establishes feasibility for this small example. Revenue-per-MWh outcomes, weighted aggregates, and regression coefficients require their own constraints. Applying the integer-mean test to those continuous or weighted quantities would create an invalid criticism.

### 2.37.3 Cross-Table Consistency and the Missing Object

\noindent The data-center regression rows are utility-quarters, with utilities as sampling clusters. Table 2's preferred residential regression uses 41 utilities and 627 observations; the 2020–2025 cost regression uses 22 and 377; the sales regression uses 42 and 648. These samples answer different comparisons. The difference in coverage is relevant when a mechanism claim combines the cost and sales results.

A household bill is also a different object from utility revenue divided by electricity sales. In a synthetic example, two households each consume one MWh and initially pay 100 dollars. Subsequent bills of 102 and 102 dollars produce the same utility price as bills of 150 and 54 dollars: both averages are 102 dollars per MWh. The largest household bill increase is 2 dollars in the first case and 50 dollars in the second. The same aggregate table therefore permits markedly different incidence. An assertion about household burdens requires evidence that distinguishes these possibilities.

### 2.37.4 Anomaly Detection Requires Its Own Research Design

\noindent Implausibly regular dispersions and repeated patterns can justify investigation when their generating process is specified [(Simonsohn, 2013)](https://doi.org/10.1177/0956797613480366). Baseline balance tests depend on randomization, variable dependence, and blocking [(Carlisle, 2017)](https://doi.org/10.1111/anae.13938); [(Mascha et al., 2017)](https://pubmed.ncbi.nlm.nih.gov/28786843/). Synthetic controls deliberately select donor weights for close pre-treatment fit. Their balance cannot be judged against an unrelated simple-randomization null.

Digit tests likewise require a justified reference distribution. Pooling every number in a regression table mixes observations, estimates, counts, and transformations. A Benford test on that mixture would lack an established null. Numeric range alone does not settle eligibility [(Hill, 2020)](https://arxiv.org/abs/2011.13015). A valid forensic conclusion states the anomalous pattern and the explanations still requiring investigation. Attribution of intent needs separate evidence.

### 2.37.5 Complete Python Assessment

\noindent The input preserves all 48 coefficient/SE entries in Tables 1–7 as decimal strings, alongside their pages, columns, units, samples, and printed stars. Run the program from `03_Data_and_Code/Statistical_Forensics` with Python 3.10 or later and SciPy. It writes rounding-aware checks for every entry, selected uncertainty intervals, covariance bounds, arithmetic comparisons, and explicitly synthetic feasibility and household examples. The original panel is not used. The covariance bounds vary correlation over its feasible range while holding the printed marginal SEs fixed; they do not estimate the original covariance.

Python source: [table_checks.py](../../03_Data_and_Code/Statistical_Forensics/table_checks.py)

```python
"""Reconstruct checks from rounded published entries and synthetic counterexamples."""
from pathlib import Path
from decimal import Decimal
from itertools import combinations_with_replacement
import csv
import hashlib
import json
import math
from statistics import NormalDist

from scipy.stats import t

HERE = Path(__file__).resolve().parent
NORMAL = NormalDist()


def interval(text):
    """Closed rounding envelope; including both ties avoids false flags."""
    number = Decimal(text)
    half = Decimal(10) ** number.as_tuple().exponent / 2
    return float(number - half), float(number + half)


def overlaps(a, b):
    return max(a[0], b[0]) <= min(a[1], b[1])


def ratio_bounds(coefficient, standard_error):
    blo, bhi = interval(coefficient)
    slo, shi = interval(standard_error)
    if slo <= 0:
        raise ValueError("Positive standard-error envelope required")
    low_abs = 0 if blo <= 0 <= bhi else min(abs(blo), abs(bhi))
    return low_abs / shi, max(abs(blo), abs(bhi)) / slo


def p_envelope(coefficient, standard_error, df=None):
    low, high = ratio_bounds(coefficient, standard_error)
    tail = (lambda z: math.erfc(z / math.sqrt(2))) if df is None else (
        lambda z: 2 * t.sf(z, df))
    return float(tail(high)), float(tail(low))


def star_possible(p_range, stars):
    # Three stars: p<.01; two: .01<=p<.05; one: .05<=p<.10.
    low, high = {0: (.10, 1.01), 1: (.05, .10),
                 2: (.01, .05), 3: (0, .01)}[int(stars)]
    return p_range[0] < high and p_range[1] >= low


def interval_estimate(coefficient, standard_error):
    b, se = float(coefficient), float(standard_error)
    z = NORMAL.inv_cdf(.975)
    blo, bhi = interval(coefficient)
    _, shi = interval(standard_error)
    return {"estimate": b, "se": se, "lower95": b - z * se,
            "upper95": b + z * se,
            "rounding_outer_lower95": blo - z * shi,
            "rounding_outer_upper95": bhi + z * shi}


def feasible_samples(n, low, high, mean, sd):
    """Exhaustive feasibility for small synthetic integer samples only."""
    if n > 8 or high - low > 7:
        raise ValueError("This teaching enumeration is deliberately bounded")
    mean_bounds, sd_bounds = interval(mean), interval(sd)
    solutions = []
    for values in combinations_with_replacement(range(low, high + 1), n):
        m = sum(values) / n
        s = math.sqrt(sum((x - m) ** 2 for x in values) / (n - 1))
        if mean_bounds[0] <= m <= mean_bounds[1] and sd_bounds[0] <= s <= sd_bounds[1]:
            solutions.append(values)
    return solutions


def save_csv(path, rows):
    with path.open("w", newline="", encoding="utf-8") as stream:
        writer = csv.DictWriter(stream, fieldnames=list(rows[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(rows)


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def main():
    output = HERE / "results"
    output.mkdir(exist_ok=True)
    source = HERE / "data" / "reported_coefficients.csv"
    with source.open(newline="", encoding="utf-8") as stream:
        entries = list(csv.DictReader(stream))
    checks = []
    for row in entries:
        normal = p_envelope(row["coefficient"], row["standard_error"])
        student = p_envelope(row["coefficient"], row["standard_error"],
                             int(row["utilities"]) - 1)
        checks.append({**row, "normal_p_min": normal[0], "normal_p_max": normal[1],
                       "normal_stars_compatible": star_possible(normal, row["stars"]),
                       "student_p_min": student[0], "student_p_max": student[1],
                       "student_stars_compatible": star_possible(student, row["stars"])})
    save_csv(output / "coefficient_checks.csv", checks)
    by_id = {row["id"]: row for row in entries}
    intervals = []
    for key in ("T2_C4", "T4_C4_cloud", "T4_C4_other", "T7_C1"):
        row = by_id[key]
        intervals.append({"id": key, "units": row["units"],
                          **interval_estimate(row["coefficient"], row["standard_error"])})
    save_csv(output / "reported_intervals.csv", intervals)

    # A difference needs its covariance. These are bounds, not a fitted covariance.
    difference = 1.042 - .158
    se_min, se_max = abs(.477 - .160), .477 + .160
    contrast = {"difference": difference, "se_min": se_min, "se_max": se_max,
                "normal_p_min": math.erfc(difference / se_min / math.sqrt(2)),
                "normal_p_max": math.erfc(difference / se_max / math.sqrt(2)),
                "reported_wald_p": .101, "reported_p_rounding": interval("0.101")}
    exposure = 100 * 456 / 6804
    price_growth = 166.85 - 123.59
    arithmetic = {"reference_exposure_pp": exposure,
                  "reference_price_change": .261 * exposure,
                  "observed_growth": price_growth,
                  "reference_share_percent": 100 * .261 * exposure / price_growth,
                  "unallocated_remainder_percent": 100 * (1 - .261 * exposure / price_growth),
                  "table_text_rounding_overlap": overlaps(interval("0.261"), interval("0.28")),
                  "all_residential_columns_positive": all(
                      float(row["coefficient"]) > 0 for row in entries if row["table"] == "2"),
                  "table5_combined_MW": .028 - .005 - .010 - .015,
                  "table5_combined_ratio": 1.326 - .675 - .365 - .521,
                  "cost_utilities": 22, "sales_utilities": 42,
                  "cost_observations": 377, "sales_observations": 648}
    synthetic = []
    for mean, sd in (("2.25", "0.50"), ("2.26", "0.50"), ("2.25", "0.60")):
        solutions = feasible_samples(4, 1, 4, mean, sd)
        synthetic.append({"scenario": "synthetic integer sample", "n": 4,
                          "mean": mean, "sd": sd, "solutions": len(solutions),
                          "example": list(solutions[0]) if solutions else None})
    # Equal utility averages coexist with different household bills.
    bills = [{"scenario": "synthetic equal incidence", "household_1_bill": 102,
              "household_2_bill": 102, "MWh_per_household": 1},
             {"scenario": "synthetic unequal incidence", "household_1_bill": 150,
              "household_2_bill": 54, "MWh_per_household": 1}]
    for row in bills:
        row["total_revenue"] = row["household_1_bill"] + row["household_2_bill"]
        row["utility_price"] = row["total_revenue"] / (2 * row["MWh_per_household"])
        row["largest_bill_change_from_100"] = max(row["household_1_bill"], row["household_2_bill"]) - 100
    save_csv(output / "synthetic_household_incidence.csv", bills)
    result = {"contrast": contrast, "arithmetic": arithmetic, "synthetic_feasibility": synthetic,
              "coefficient_rows": len(entries),
              "normal_incompatible": [r["id"] for r in checks if not r["normal_stars_compatible"]],
              "student_incompatible": [r["id"] for r in checks if not r["student_stars_compatible"]],
              "inference_scope": "Rounded published summaries; normal and G-1 Student references are sensitivity assumptions, not a re-estimation of the original design."}
    (output / "summary.json").write_text(json.dumps(result, indent=2) + "\n")
    outputs = ["coefficient_checks.csv", "reported_intervals.csv", "synthetic_household_incidence.csv", "summary.json"]
    manifest = {"input_sha256": digest(source), "program_sha256": digest(__file__),
                "outputs": {name: digest(output / name) for name in outputs},
                "raw_panel_used": False, "upstream_code_executed": False}
    (output / "manifest.json").write_text(json.dumps(manifest, indent=2) + "\n")
    print(json.dumps(result, indent=2))


if __name__ == "__main__":
    main()
```
