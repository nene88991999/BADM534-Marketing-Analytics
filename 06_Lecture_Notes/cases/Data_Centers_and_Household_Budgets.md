# Data Centers and Household Budgets

By Nathan Yang

## The Household Decision

A household must keep the lights on while deciding what remains available for clothing, recreation, meals, saving, and debt repayment. A utility can increase its revenue without revealing which of these adjustments its customers make. Evaluating data-center growth therefore requires asking who finances the additional infrastructure and how the resulting obligations change people's available choices. A price per unit of electricity answers only part of that question.

The public-data study examines card spending by Shelby County residents around the arrival of the Colossus facility. Its largest negative discretionary comparison is an apparel gap of 3.01% over six months. That finding merits examination, but it is sensitive to the comparison group and does not establish a causal household loss. Other categories increase. A scientifically appropriate assessment preserves these differences and investigates the mechanism before making a broader claim.

The relevant decision is whether regulators, utilities, and researchers ought to collect more direct evidence of household burdens and require an explanation of cost allocation. A decision to investigate can be justified before the available data establish a causal effect. Public accusations and categorical assurances carry additional evidentiary responsibilities. The distinction allows consumer protection to proceed without making the result depend on the analyst's preferred conclusion.

## A Budget Mechanism

The household budget separates expenditure displacement from other ways of absorbing a higher bill. In a common period and currency, write

$$
Y+L=E+N+D+S,
$$

where $Y$ is disposable income, $L$ is net new borrowing, $E$ is electricity expenditure, $N$ is other essential expenditure, $D$ is discretionary expenditure, and $S$ is net saving. Rearranging changes gives $\Delta D=\Delta Y+\Delta L-\Delta E-\Delta N-\Delta S$. With the other components fixed, a higher electricity bill displaces discretionary purchases dollar for dollar. Households can instead borrow, reduce saving, use less electricity, or cut other necessities. The same bill increase can therefore produce different spending responses and personal burdens.

Data-center entry may also raise local employment, construction income, or tax revenue. Aggregate spending combines these channels with any cost imposed on residents. An increase in a county average can coexist with severe losses for particular households. A decline in spending can arise from income shocks, local prices, migration, changing card coverage, or purchases moving between categories. Neither direction by itself identifies the electricity-cost channel.

![Data-center entry can affect spending through electricity bills and through employment and income. Local conditions affect both entry and spending. The household budget determines which adjustment absorbs a higher bill.](../figures/M09_household_budget_paths.png)

Controlling for income measured after entry can remove part of entry's effect while leaving confounding unresolved. Estimating the total effect and identifying the bill-mediated component are separate tasks. The latter requires additional information about cost allocation, bills, and the conditions determining household adjustments. The [bad-controls examples](../../03_Data_and_Code/Bad_Controls/README.md) make that distinction explicit.

## Public Data and the Observation Unit

Affinity Solutions supplies the anonymous card-spending aggregates released through Opportunity Insights. Transactions are assigned to the cardholder's residential ZIP code. In the public crosswalk, the area called Memphis corresponds to Shelby County, Tennessee, FIPS 47157. Spending by these residents can occur elsewhere. The observation is an area-month index, rather than an observed household or a sale at a Memphis retailer [(Chetty et al., 2020)](https://opportunityinsights.org/wp-content/uploads/2020/05/tracker_paper.pdf).

The frozen release contains 52 observed city areas. Indianapolis appears in the 53-city metadata but has no spending observations in this snapshot. Excluding Nashville because of shared TVA wholesale exposure leaves fifty comparison areas with complete data for the specified outcomes and months. County files supply total spending only; the city files make the category comparisons possible. The public availability of a series therefore determines which questions can be investigated without purchasing additional data.

The primary outcome is arts, entertainment, and recreation. Apparel and accessories and accommodation and food services are complementary discretionary categories. Apparel includes necessities, and accommodation and food services combines dining and travel. These categories are useful budget indicators but do not define the full moral significance of a household's purchases. Retail excluding grocery, total card spending, and grocery spending provide additional comparisons.

The indexes are nominal, seasonally adjusted changes relative to January 6–February 2, 2020. The analysis uses final monthly observations and excludes provisional records. A value of 0.20 means that the provider's index is 20% above its reference. Category dollar weights and individual bills are unavailable. Adding category indexes, multiplying a percentage gap by the county population, or treating a ZIP-income category as individual income would manufacture a quantity absent from the data.

## A Project Has Several Dates

Utility discussions began in March 2024, followed by a public announcement in June. A supplier confirmed the operational 100,000-GPU cluster on October 28, 2024. The utility confirmed 150 MW of grid service on May 5, 2025. These records establish different stages of exposure. Publication dates establish that operation or connection had occurred by then; they do not identify exact first-operation dates [(City of Memphis, 2024; NVIDIA, 2024; MLGW, 2025)](../../01_Resources/58_Data_Centers_and_Household_Spending/README.md).

![The timeline separates a 2023 rate proposal, March 2024 utility discussions, June 2024 announcement, October 2024 operational confirmation, and May 2025 grid-service confirmation. The pre-period ends before the utility discussions.](../figures/M09_household_project_timeline.png)

The pre-period is January 2022–February 2024. The primary post-period is November 2024–October 2025, twelve complete months after the supplier confirmation. Sensitivities begin in July 2024 and June 2025 and use six- and twelve-month horizons. Colossus is a new facility in a county that already hosted data centers. The comparison concerns this project's arrival and rollout, rather than first county entry or an economy without data centers.

Earlier investment and anticipation can matter before an opening. The same issue arises for a proposed project that never operates: absence of an active facility does not establish absence of infrastructure exposure. A credible control screen must examine the relevant project and utility history. It cannot infer a clean comparison from a zero in an operating-capacity field.

## Constructing the Comparison Before Reading Its Sign

The analysis plan was written after checking source documentation and coverage and before calculating the spending contrasts. Its record is available in the [replication package](../../03_Data_and_Code/Data_Centers_and_Household_Spending/PROTOCOL.md). Three comparison methods use only pre-period spending: equal weights over eligible areas, equal weights over the five closest pre-period paths, and a nonnegative synthetic comparison. The same weights apply to every outcome within a method.

To compare proportional changes across areas, transform the source index $x_{it}$ into $y_{it}=100\log(1+x_{it})$. For target area $T$, comparison areas $j$, and weights $w_j$ summing to one, calculate

$$
\widehat{\delta}=\frac{1}{H}\sum_{t\in\mathcal P}
\left(y_{Tt}-\sum_jw_jy_{jt}\right)
-\frac{1}{B}\sum_{t\in\mathcal B}
\left(y_{Tt}-\sum_jw_jy_{jt}\right).
$$

Here $\mathcal B$ contains the 26 baseline months, $\mathcal P$ contains the $H$ post-period months, and $\widehat{\delta}$ is a log-point difference in changes. Subtracting the baseline gap aligns the comparison's level with the target's earlier average. The relative percentage gap is $100[\exp(\widehat{\delta}/100)-1]$. This transformation does not turn the comparison into a household dollar loss.

Synthetic weights minimize squared discrepancies in the three discretionary pre-period paths. Each path is centered and scaled by the corresponding Memphis pre-period standard deviation. A fixed ridge penalty of 0.05 times the squared weight norm limits concentration. The penalty is fixed before inspecting the post-period contrasts. The largest fitted weights are Jacksonville, 22.22%; Cleveland, 18.70%; and Minneapolis, 12.68%.

A causal interpretation would require the weighted comparison to recover the spending path Shelby County would have followed without the project. Local economic shocks, changing card coverage, other data-center activity, and electricity-market spillovers remain consequential threats. The complete weight table makes the comparison inspectable. It does not certify that these cities are unexposed controls [(Abadie, 2021)](https://economics.mit.edu/sites/default/files/publications/jel.20191450.pdf).

## The Apparel Decline

Among 54 specified discretionary comparisons, the most negative is the synthetic apparel estimate for November 2024–April 2025. Apparel falls 4.64 log points relative to its baseline mean; the aligned comparison falls 1.59. Their difference is −3.06 log points, equivalent to a **3.01% relative decline**. The corresponding twelve-month relative gap is **−2.54%**. The negative result identifies a category and period deserving scrutiny.

![Apparel card-spending paths in Shelby County and the aligned synthetic comparison. The comparison is fitted before March 2024. The two vertical markers distinguish the end of that pre-period and the start of the primary post-period.](../figures/M09_household_apparel_path.png)

The twelve-month synthetic results differ substantially across categories:

| Outcome | Gap in Log Points | Relative Gap |
| --- | ---: | ---: |
| Arts, entertainment, and recreation | +12.93 | +13.80% |
| Apparel and accessories | −2.58 | −2.54% |
| Accommodation and food services | +2.89 | +2.93% |
| Retail excluding grocery | +1.12 | +1.12% |
| Total card spending | +3.95 | +4.03% |
| Grocery | +0.56 | +0.56% |

The denominator is the aligned comparison for the same outcome, with January 2022–February 2024 as the baseline and November 2024–October 2025 as the post-period. These differences describe nominal indexes. They do not establish a general contraction in discretionary spending, an electricity-cost mechanism, or an absence of harm in households whose experience disappears in aggregation.

## A Negative Specification Needs a Robust Interpretation

The full grid contains six outcomes, three methods, three starting dates, and two horizons. Five of the 54 discretionary comparisons are negative. Reporting only the smallest estimate would conceal how often reasonable alternatives produce a different account. A specification display makes that dependence visible; the present display is descriptive and does not implement a joint causal test [(Simonsohn et al., 2020)](https://www.nature.com/articles/s41562-020-0912-z).

![All 108 specified spending contrasts. Each outcome has eighteen comparisons. Orange points preserve the full range; blue diamonds mark the primary synthetic method and twelve-month window.](../figures/M09_household_specifications.png)

The twelve-month apparel estimate becomes +1.88 log points, or **+1.89%**, when Cleveland is removed and the synthetic weights are refitted. Removing Jacksonville gives −5.18 log points, or **−5.04%**. The larger negative estimate is part of the sensitivity record, alongside the positive estimate. A defensible reason to omit a comparison area must concern exposure, measurement, or comparability. The desired sign supplies no such reason.

![Omitting each of the five largest-weight comparison areas changes the twelve-month apparel gap. The Cleveland omission reverses its sign. The dashed line shows the original estimate.](../figures/M09_household_donor_sensitivity.png)

The synthetic apparel comparison has a held-out pre-period root mean squared discrepancy of 9.64 log points. Those six months were excluded during fitting and all precede the documented utility discussions. This is a direct warning about forecasting stability. It prevents a smooth fitted path from being treated as sufficient evidence that the later comparison is reliable.

## Uncertainty About Time and About the Counterfactual

Resampling three-month blocks of the twelve primary post-period apparel gaps produces a conditional stability interval of [−6.28, +0.87] log points. Six-month blocks give [−5.04, −0.12]. Both calculations hold the baseline and fitted comparison fixed. The difference between them is relevant; choosing the interval that excludes zero would hide uncertainty about temporal dependence.

These intervals do not account for nonrandom entry, changing card composition, baseline uncertainty, or error in the missing no-project path. They therefore cannot be labeled causal confidence intervals. Conversely, an interval containing zero does not establish an economically negligible effect. The scope of the uncertainty calculation belongs beside the number.

The same specification search is applied to fifty comparison areas as placebo targets. Forty-four produce a minimum at least as negative as the Memphis minimum. This makes the selected decline unexceptional under the diagnostic. The exercise does not assign treatment randomly or establish that all comparison areas lacked data-center growth. Its rank describes the search procedure and supplies no randomization p-value.

![Geographic placebo minima after searching the same 54 discretionary specifications. The Memphis minimum is compared with the whole distribution. Forty-four of fifty placebo minima are equally or more negative.](../figures/M09_household_search_placebos.png)

## Institutional Evidence Can Change the Interpretation

The 2023 utility budget proposed a multi-year rate increase before xAI arrived. The 2024 annual report records a 4% local increase and a separate October 2024 TVA wholesale increase of approximately 5.25%, excluding fuel and purchased power. Timing therefore rules out treating the pre-existing local rate plan as a response caused by Colossus. It leaves broader growth and wholesale-cost questions open [(MLGW, 2023, 2024)](../../01_Resources/58_Data_Centers_and_Household_Spending/README.md).

The May 2025 utility statement attributes specified transmission upgrades and the new substation to xAI's expenditure and reports payment of the prevailing industrial rate. These statements support an account of those connection costs. They do not establish who ultimately bears every generation, capacity, environmental, or future investment cost. The scientific response is to identify the cost category and supporting record before asserting pass-through [(MLGW, 2025)](https://www.mlgw.com/images/content/files/pdf/new/5-5-25%20xAI%20Update.pdf).

Public statements should be read as institutional evidence with a source, date, purpose, and scope. The utility's description can be checked against rate schedules, capital accounts, contracts, and regulatory decisions. Household interviews can reveal borrowing, deferred purchases, or difficulty keeping service that a county index misses. Contradictory evidence should lead to a revised mechanism or a narrower claim, rather than deletion of the inconvenient passage.

## Comparing the Earlier Price Claim

The earlier paper studies utility electricity prices, with positive overall residential estimates and an imprecise four-owner subgroup estimate. Its outcome and sample differ from the Memphis spending comparison [(Rana et al., 2026)](../../01_Resources/41_Statistical_Claims_and_Decisions/RanaKapsNetessine_WorkingPaper2026.pdf). The HBS coverage nevertheless states that the four companies' centers have not raised consumer electricity costs. That categorical subgroup reassurance exceeds the reported precision [(Kost, 2026)](https://www.library.hbs.edu/working-knowledge/blaming-data-centers-for-higher-electric-bills-its-not-that-simple).

For the four-owner slope, 0.158 with standard error 0.160 gives the fixed-normal 95% interval [−0.156, 0.472], in dollars per MWh per exposure percentage point. The course's [inverse-power calculation](../../03_Data_and_Code/Statistical_Inference/README.md) retains the published clustering and shows limited sensitivity to specified positive alternatives. Nonrejection leaves those alternatives unresolved. It supplies no economic threshold under which a household burden should count as harmless.

| Question | Unsupported Extension | Scientifically Appropriate Practice |
| --- | --- | --- |
| What was measured? | A utility average represents every household's burden | State the outcome, population, units, and omitted experiences |
| What does uncertainty imply? | An imprecise estimate establishes no cost increase | Report plausible effects and the relevant detection comparison |
| Why choose a specification? | Select the comparison that delivers the preferred conclusion | Explain the design and preserve consequential alternatives |
| Does timing identify a cause? | A post-opening change must come from entry | Reconstruct investment, rate approval, connection, and billing dates |
| What may be communicated? | Translate a narrow result into a categorical public verdict | Match the strength of the claim to the evidence |

The same standard applies to the counter-study. Its −3.01% apparel gap cannot be transformed into proof that Colossus harmed households. Its positive spending results cannot establish that households were unharmed. Open inputs, advance design choices, and complete sensitivity reporting make this workflow more scientifically appropriate for evaluating the proposed household-spending claim than a conclusion-driven search. They do not establish that its causal design dominates the earlier utility study, and they are not findings about the intentions of individual researchers.

## A Household Outcome the Earlier Study Could Have Examined

The case provides a counterexample to the choice of a utility price as the sufficient empirical object for assessing household consequences. Public spending aggregates allow a different question: do residents change purchases that may absorb pressure on their budgets? The earlier study does not examine this household-spending outcome. Its inclusion could have exposed the distance between a price estimate and a claim about affordability, even if its findings remained inconclusive.

The six-month apparel comparison covers November 2024–April 2025, within the earlier study's 2020–2025 period. The frozen data vintage used here is November 28, 2026. The earlier authors could have considered this outcome family; these exact calculations use a later release. Colossus is operated by xAI, outside the earlier paper’s four-owner subgroup. The negative comparison and its sensitivity demonstrate the value of examining the omitted question. They establish neither a contradiction of the earlier utility-price coefficient nor that the authors observed and withheld this result.

An exemplar assessment would place both outcomes within the household budget mechanism, explain their different populations and units, and investigate which people bear the costs. That broader inquiry gives a resident's concern a place in the analysis before it has been reduced to the variable most convenient to estimate. Its scientific and ethical value comes from matching evidence and claims to the people affected.

## Ontological Laziness in a Claim of Harmlessness

The central ontological criticism concerns the object the research claims to understand. Average utility revenue per MWh, a household's electricity bill, its ability to meet essential needs, and its authority over consequential choices are distinct objects. A well-measured price ratio does not collapse those distinctions. The ontologically lazy step is allowing the conveniently observed ratio to define the household burden whose moral importance motivated the inquiry.

The earlier paper's price estimand can support a bounded price question. Its interpretation becomes ontologically inadequate when a small share of historical price growth is offered as an economically reassuring account of household consequences. The categorical subgroup reassurance in the HBS coverage extends that substitution further. A household can experience a serious burden even when its cost increase is a small part of a larger aggregate trend. Historical growth supplies an accounting denominator; it does not supply the household's income, needs, alternatives, or a justified tolerance for harm.

![An average utility price, an actual household bill, affordability, and agency require different information. Each transition adds a substantive premise. Accurate measurement of the first object does not establish the others.](../figures/M09_household_ontology.png)

This is a criticism of the inferential substitution in the paper's broader interpretation and its public communication. It does not require speculating about the authors' motives or denying the legitimate use of utility data. The failure lies in permitting statistical tractability to settle what counts as the relevant human consequence. Methodological precision cannot repair a claim about the wrong object.

The spending study exposes a further observable margin, but its own index remains an artifact of card coverage, merchant classification, aggregation, and public-release rules. A person who finances a higher bill through debt may keep spending unchanged while losing security. A person who cuts electricity use may preserve clothing purchases while living in an unsafe home. Neither experience is represented adequately by a positive county spending estimate. An ontologically serious analysis keeps those people within the question even when their burdens remain outside the available dataset.

The practical obligation is to defend the mapping from each observable to each claim. Household bills, debt, service interruptions, essential consumption, and testimony supply different evidence about burden and agency. Some normative reasons, including a person's claim to an explanation and an opportunity to contest an imposed cost, do not acquire their importance from statistical detectability. The [measurement and ontology discussions](../modules/M09_Marketing_Dialectics.md) develop that distinction.

## Scientific Reasons and Moral Reasons

A consumer may reasonably object to a principle permitting consequential reassurance when the underlying evidence leaves material burdens unresolved. That objection is especially strong when residents cannot avoid the utility, finance competing research, or obtain the records needed to challenge the assertion. A firm or its employees can also object to an unsupported causal accusation that imposes personal costs. The available alternative is an accurate account of what is known, combined with proportionate investigation and safeguards.

This is an application of contractualist reasoning: compare principles through the reasons of the people who would bear their burdens. An analyst's desire for a decisive result, a firm's preference for favorable publicity, and an institution's prestige do not by themselves answer a resident's objection. The analyst ought to disclose the scope and fragility of a claim and support feasible inquiry into potentially serious harm. This argument applies the framework; it is not a claim that the source prescribes a particular econometric test [(Scanlon, 1998, chapter 5)](https://www.hup.harvard.edu/books/9780674004238).

![An empirical premise and a normative premise jointly support a proportionate action. The negative spending signal motivates inquiry, while uncertainty constrains the public causal claim. Evidence, justification, and the action remain distinct.](../figures/M09_household_reasons_and_action.png)

The ethical advantage of the workflow lies in its willingness to revise the claim and expose the reasons supporting action. It avoids turning statistical authority into either blanket permission or automatic condemnation. A resident can have a sound complaint about an imposed risk before researchers can estimate a county-wide spending effect precisely. That complaint still needs a faithful account of the practice, the possible burden, the feasible alternative, and the person to whom justification is owed.

## Evidence That Could Establish More

A stronger study would link verified utility exposure and rate-effective dates to an anonymized household panel containing electricity bills, income, debt, and category spending. It would preserve people who leave the sample, distinguish connection costs from system-wide procurement, and identify a comparison whose exposure history can be defended. Multiple verified projects would permit assessment of heterogeneity across institutions and customers. Event timing should follow the economic mechanism rather than the first date that is convenient to download.

The public case already supplies a replicable negative signal, identifies the assumptions carrying it, and shows exactly what weakens its interpretation. It supports requesting the missing evidence and testing the proposed mechanism. Its contribution to consumer protection is a more accountable investigation: people receive a reasoned account of the risk, the evidence, and the basis for revising the decision.

## Replicable Python

Run `python study.py` from [the case directory](../../03_Data_and_Code/Data_Centers_and_Household_Spending/README.md). The three pinned CSV inputs are included, and `--download` retrieves checksum-verified replacements. The complete programs below reconstruct the tables, uncertainty diagnostics, figures, and independent checks.

<!-- PYTHON_PIPELINE_START -->

### Spending Comparisons and Sensitivity

Python source: [study.py](../../03_Data_and_Code/Data_Centers_and_Household_Spending/study.py)

```python
"""Public spending comparisons around the arrival of Colossus in Memphis.

Run: python study.py [--download]
The comparisons are descriptive; the program does not certify causal attribution.
"""
from pathlib import Path
import argparse
import hashlib
import json
import os
import urllib.parse
import urllib.request

import numpy as np
import pandas as pd
from scipy.optimize import minimize

ROOT = Path(__file__).resolve().parent
RAW = ROOT / "data" / "raw"
OUT = ROOT / "results"
COMMIT = "f624a1d3eb7a0a30a12e07b0d8b12922ca352438"
FILES = {
    "Affinity - City - Monthly.csv": "0061bcfd4682640f39241476e001e36b2eb3776767485e168ed792abc84257c2",
    "GeoIDs - City.csv": "17b7559869d0c2d2d636fd898e23ee2c0fad215a691b35a2b5946c029581efd3",
    "GeoIDs - County.csv": "f27a110eb519b42c680d21f4d8f6ce8782ccc62b8441bfa65a3934997475d98d",
}
LABELS = {
    "spend_aer": "Arts, Entertainment, and Recreation",
    "spend_aap": "Apparel and Accessories",
    "spend_acf": "Accommodation and Food Services",
    "spend_retail_no_grocery": "Retail Excluding Grocery",
    "spend_all": "Total Card Spending",
    "spend_grf": "Grocery Spending",
}
CORE = list(LABELS)[:3]
PRE_START, PRE_END = "2022-01-01", "2024-02-01"
POST_START = "2024-11-01"
STARTS = ["2024-07-01", POST_START, "2025-06-01"]
METHODS = ["equal", "matched5", "synthetic"]
SEED = 5342026


def save_csv(frame, name):
    frame.to_csv(OUT / name, index=False, float_format="%.10g", lineterminator="\n")


def json_write(name, value):
    (OUT / name).write_text(json.dumps(value, indent=2, allow_nan=False) + "\n")


def inputs(download=False):
    RAW.mkdir(parents=True, exist_ok=True)
    for name, expected in FILES.items():
        path = RAW / name
        if download:
            url = (f"https://raw.githubusercontent.com/OpportunityInsights/"
                   f"EconomicTracker/{COMMIT}/data/" + urllib.parse.quote(name))
            with urllib.request.urlopen(url, timeout=60) as response:
                body = response.read()
            if hashlib.sha256(body).hexdigest() != expected:
                raise ValueError(f"Source checksum changed: {name}")
            path.write_bytes(body)
        if not path.exists():
            raise FileNotFoundError(f"Run python study.py --download: {name}")
        if hashlib.sha256(path.read_bytes()).hexdigest() != expected:
            raise ValueError(f"Local checksum mismatch: {name}")


def prepare():
    data = pd.read_csv(RAW / "Affinity - City - Monthly.csv", na_values=["."])
    geo = pd.read_csv(RAW / "GeoIDs - City.csv").set_index("cityid")
    crosswalk = pd.read_csv(RAW / "GeoIDs - County.csv")
    assert crosswalk.loc[crosswalk.cityid.eq(20), "countyfips"].tolist() == [47157]
    data["date"] = pd.to_datetime(data[["year", "month"]].assign(day=1))
    assert not data.duplicated(["cityid", "date"]).any()
    final = data.loc[data.provisional.eq(0)].copy()
    dates = pd.date_range(PRE_START, "2026-05-01", freq="MS")
    coverage, eligible = [], []
    for city in geo.index:
        block = final.loc[final.cityid.eq(city)].set_index("date").reindex(dates)
        valid = bool(block[list(LABELS)].notna().all().all())
        reason = "eligible" if valid else "incomplete monthly coverage"
        if city == 20:
            reason = "target: Shelby County"
        elif city == 30:
            reason = "excluded: shared TVA wholesale exposure"
        elif valid:
            eligible.append(int(city))
        coverage.append({"cityid": city, "cityname": geo.loc[city, "cityname"],
                         "complete": valid, "reason": reason})
    assert final.loc[final.cityid.eq(20) & final.date.isin(dates), list(LABELS)].notna().all().all()
    assert (final[list(LABELS)].dropna() > -1).all().all()
    series = {k: (100 * np.log1p(final.pivot(index="date", columns="cityid", values=k))).sort_index()
              for k in LABELS}
    save_csv(pd.DataFrame(coverage), "coverage.csv")
    return series, geo, eligible, {
        "source_rows": len(data), "source_cities": int(data.cityid.nunique()),
        "metadata_cities": len(geo), "comparison_areas": len(eligible),
        "latest_final_month": str(final.date.max().date()),
        "latest_source_month": str(data.date.max().date()),
        "target_county_fips": "47157", "target_county_name": "Shelby County, Tennessee",
        "source_is_household_microdata": False, "causal_attribution_established": False,
    }


def weights(series, target, donors, method, end=PRE_END):
    """Fit all outcome weights with pre-period information only."""
    frames = [series[k].loc[PRE_START:end, [target] + donors] for k in CORE]
    matrix = []
    for frame in frames:
        centered = frame - frame.mean()
        scale = max(float(centered[target].std(ddof=0)), 1e-8)
        matrix.append(centered.to_numpy() / scale)
    joined = np.vstack(matrix)
    y, x = joined[:, 0], joined[:, 1:]
    n = len(donors)
    w = np.ones(n) / n
    if method == "matched5":
        positions = np.argsort(np.mean((x - y[:, None]) ** 2, axis=0), kind="stable")[:5]
        w = np.zeros(n)
        w[positions] = 1 / len(positions)
    elif method == "synthetic":
        def objective(v):
            residual = x @ v - y
            return float(np.mean(residual ** 2) + 0.05 * (v @ v))

        def gradient(v):
            return 2 * x.T @ (x @ v - y) / len(y) + 0.1 * v

        solved = minimize(objective, w, jac=gradient, method="SLSQP",
                          bounds=[(0, 1)] * n,
                          constraints={"type": "eq", "fun": lambda v: v.sum() - 1,
                                       "jac": lambda v: np.ones(n)},
                          options={"ftol": 1e-12, "maxiter": 2000})
        if not solved.success:
            raise RuntimeError(solved.message)
        w = np.clip(solved.x, 0, 1)
        w /= w.sum()
    elif method != "equal":
        raise ValueError(method)
    return pd.Series(w, index=donors)


def paths(series, target, w, baseline_end=PRE_END):
    result = {}
    for key in LABELS:
        frame = series[key]
        comparison = frame[w.index].to_numpy() @ w.to_numpy()
        gap = frame[target] - comparison
        offset = gap.loc[PRE_START:baseline_end].mean()
        result[key] = pd.DataFrame({"observed": frame[target], "comparison": comparison + offset,
                                    "gap": gap - offset}, index=frame.index)
    return result


def specifications(all_paths, target):
    rows = []
    for method, by_outcome in all_paths.items():
        for key, frame in by_outcome.items():
            for start in STARTS:
                for horizon in [6, 12]:
                    months = pd.date_range(start, periods=horizon, freq="MS")
                    sample = frame.loc[months]
                    assert len(sample) == horizon and sample.notna().all().all()
                    gap = float(sample.gap.mean())
                    pre = frame.loc[PRE_START:PRE_END]
                    observed = float(sample.observed.mean() - pre.observed.mean())
                    benchmark = float(sample.comparison.mean() - pre.comparison.mean())
                    rows.append({"target": target, "outcome": key, "method": method,
                                 "start": start, "months": horizon,
                                 "end": str(months[-1].date()), "gap_log_points": gap,
                                 "relative_gap_pct": 100 * np.expm1(gap / 100),
                                 "observed_change_log_points": observed,
                                 "comparison_change_log_points": benchmark})
    return pd.DataFrame(rows)


def stability_interval(values, block, rng, draws=5000):
    """Conditional stability of a fixed comparison, not a causal confidence interval."""
    values = np.asarray(values)
    starts = rng.integers(0, len(values), size=(draws, int(np.ceil(len(values) / block))))
    indexes = (starts[:, :, None] + np.arange(block)) % len(values)
    samples = values[indexes.reshape(draws, -1)[:, :len(values)]].mean(axis=1)
    return np.quantile(samples, [0.025, 0.975])


def draw_figures(all_paths, spec, placebo, stability):
    os.environ.setdefault("MPLCONFIGDIR", str(OUT / ".mplcache"))
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11,
                         "axes.spines.top": False, "axes.spines.right": False,
                         "figure.facecolor": "#EADCC9", "axes.facecolor": "#EADCC9",
                         "text.color": "#13294B", "axes.labelcolor": "#13294B"})
    figdir = OUT / "figures"
    figdir.mkdir(exist_ok=True)
    fig, axes = plt.subplots(3, 1, figsize=(10, 8), sharex=True)
    for ax, key in zip(axes, CORE):
        frame = all_paths["synthetic"][key].loc[PRE_START:"2026-05-01"]
        ax.plot(frame.index, frame.observed, color="#FF5F05", label="Shelby County")
        ax.plot(frame.index, frame.comparison, "--", color="#13294B", label="Synthetic comparison")
        ax.axvspan(pd.Timestamp("2024-03-01"), pd.Timestamp("2024-11-01"), color="grey", alpha=.13)
        ax.axvline(pd.Timestamp(POST_START), color="#13294B", linestyle=":")
        ax.set_title(LABELS[key], loc="left", fontsize=12)
        ax.set_ylabel("Log index × 100")
    axes[0].legend(frameon=False, ncol=2, fontsize=10)
    fig.suptitle("Discretionary Card Spending Around Colossus", fontsize=17)
    fig.text(.5, .012, "Nominal residence-based indexes. Shading: project arrival and rollout. Dotted line: primary post-period.", ha="center", fontsize=9)
    fig.tight_layout(rect=(0, .03, 1, .96))
    fig.savefig(figdir / "spending_paths.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(10, 6))
    for i, (key, label) in enumerate(LABELS.items()):
        selected = spec.loc[spec.outcome.eq(key)].sort_values("gap_log_points")
        y = np.linspace(i-.2, i+.2, len(selected))
        ax.scatter(selected.gap_log_points, y, color="#FF5F05", alpha=.75, s=22)
        primary = selected.loc[selected.method.eq("synthetic") & selected.start.eq(POST_START) & selected.months.eq(12)]
        ax.scatter(primary.gap_log_points, [i], color="#13294B", marker="D", s=55, zorder=4)
    ax.axvline(0, color="grey", lw=1)
    ax.set_yticks(range(6), list(LABELS.values()))
    ax.invert_yaxis()
    ax.set_xlabel("Memphis-minus-comparison change (log points)")
    ax.set_title("All 108 Specified Comparisons", loc="left", fontsize=17)
    fig.text(.98, .02, "Orange: 18 estimates per outcome. Blue diamond: primary method and window. Descriptive comparisons.", ha="right", fontsize=9)
    fig.tight_layout(rect=(0, .06, 1, 1))
    fig.savefig(figdir / "specification_ranges.png", dpi=180)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(9, 4.8))
    values = placebo.loc[placebo.statistic.eq("minimum_discretionary"), "gap_log_points"]
    observed = spec.loc[spec.outcome.isin(CORE), "gap_log_points"].min()
    ax.hist(values, bins=12, color="#13294B", alpha=.8)
    ax.axvline(observed, color="#FF5F05", lw=2, label="Memphis minimum")
    ax.set_xlabel("Smallest gap across 54 discretionary specifications (log points)")
    ax.set_ylabel("Comparison areas")
    ax.set_title("Searching for a Decline Also Finds Placebo Declines", loc="left", fontsize=15)
    ax.legend(frameon=False)
    fig.text(.5, .015, "Geographic placebos are diagnostics; nonrandom locations prevent a randomization interpretation.", ha="center", fontsize=9)
    fig.tight_layout(rect=(0, .04, 1, 1))
    fig.savefig(figdir / "search_placebos.png", dpi=180)
    plt.close(fig)


def main(download=False):
    OUT.mkdir(parents=True, exist_ok=True)
    inputs(download)
    series, geo, donors, coverage = prepare()
    w = {m: weights(series, 20, donors, m) for m in METHODS}
    all_paths = {m: paths(series, 20, v) for m, v in w.items()}
    spec = specifications(all_paths, 20)
    save_csv(spec, "specifications.csv")
    ranking = spec.loc[spec.outcome.isin(CORE)].sort_values("gap_log_points", kind="stable").reset_index(drop=True)
    ranking.insert(0, "rank", np.arange(1, len(ranking) + 1))
    save_csv(ranking, "ranked_discretionary_estimates.csv")
    weights_table = pd.DataFrame(w).rename_axis("cityid").join(geo[["cityname", "stateabbrev"]]).reset_index()
    save_csv(weights_table, "comparison_weights.csv")
    time_rows = []
    for method, by_outcome in all_paths.items():
        for key, frame in by_outcome.items():
            part = frame.loc[PRE_START:"2026-05-01"].reset_index()
            part["outcome"], part["method"] = key, method
            time_rows.append(part)
    save_csv(pd.concat(time_rows), "monthly_paths.csv")

    validation, stability, leaveout = [], [], []
    rng = np.random.default_rng(SEED)
    primary_months = pd.date_range(POST_START, periods=12, freq="MS")
    for method in METHODS:
        train_w = weights(series, 20, donors, method, end="2023-08-01")
        heldout = paths(series, 20, train_w, baseline_end="2023-08-01")
        for key in LABELS:
            errors = heldout[key].loc["2023-09-01":PRE_END, "gap"]
            validation.append({"method": method, "outcome": key,
                               "holdout_rmse": float(np.sqrt(np.mean(errors ** 2))),
                               "holdout_mean_gap": float(errors.mean())})
    for key in LABELS:
        frame = all_paths["synthetic"][key]
        for block in [3, 6]:
            low, high = stability_interval(frame.loc[primary_months, "gap"], block, rng)
            stability.append({"outcome": key, "block_months": block,
                              "gap_log_points": float(frame.loc[primary_months, "gap"].mean()),
                              "conditional_low": low, "conditional_high": high})
    for omitted in w["synthetic"].sort_values(ascending=False).head(5).index:
        other = [i for i in donors if i != omitted]
        alt = paths(series, 20, weights(series, 20, other, "synthetic"))
        for key in LABELS:
            leaveout.append({"omitted_cityid": omitted, "omitted_city": geo.loc[omitted, "cityname"],
                             "outcome": key, "gap_log_points": float(alt[key].loc[primary_months, "gap"].mean())})
    save_csv(pd.DataFrame(validation), "preperiod_validation.csv")
    save_csv(pd.DataFrame(stability), "conditional_stability.csv")
    save_csv(pd.DataFrame(leaveout), "leave_one_out.csv")

    placebo_rows, placebo_full = [], []
    for target in donors:
        other = [i for i in donors if i != target]
        fitted = {m: paths(series, target, weights(series, target, other, m)) for m in METHODS}
        pspec = specifications(fitted, target)
        placebo_full.append(pspec)
        pcore = pspec.loc[pspec.outcome.isin(CORE)]
        primary = pspec.loc[pspec.outcome.eq("spend_aer") & pspec.method.eq("synthetic") & pspec.start.eq(POST_START) & pspec.months.eq(12)]
        for statistic, value in [("primary_recreation", primary.gap_log_points.iloc[0]),
                                 ("minimum_discretionary", pcore.gap_log_points.min())]:
            placebo_rows.append({"target": target, "cityname": geo.loc[target, "cityname"],
                                 "statistic": statistic, "gap_log_points": value})
    placebo = pd.DataFrame(placebo_rows)
    save_csv(placebo, "placebo_statistics.csv")
    save_csv(pd.concat(placebo_full), "placebo_specifications.csv")
    primary = spec.loc[spec.method.eq("synthetic") & spec.start.eq(POST_START) & spec.months.eq(12)]
    save_csv(primary, "primary_results.csv")
    minimum = ranking.iloc[0].to_dict()
    minimum["rank"] = int(minimum["rank"])
    minimum["target"] = int(minimum["target"])
    minimum["months"] = int(minimum["months"])
    summary = {**coverage, "seed": SEED, "source_commit": COMMIT,
               "pre_months": 26, "primary_post_months": 12,
               "specifications": len(spec), "discretionary_specifications": len(ranking),
               "negative_discretionary_estimates": int((ranking.gap_log_points < 0).sum()),
               "largest_observed_decline": minimum,
               "placebo_minima_at_least_as_negative": int((placebo.loc[placebo.statistic.eq("minimum_discretionary"), "gap_log_points"] <= minimum["gap_log_points"]).sum()),
               "placebo_targets": len(donors),
               "primary": primary.to_dict("records")}
    json_write("summary.json", summary)
    draw_figures(all_paths, spec, placebo, pd.DataFrame(stability))
    print(json.dumps(summary, indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--download", action="store_true")
    main(parser.parse_args().download)
```

### Independent Numerical Checks

Python source: [test_study.py](../../03_Data_and_Code/Data_Centers_and_Household_Spending/test_study.py)

```python
"""Independent checks: python -m unittest discover -s . -p 'test_study.py' -v."""
import unittest
import numpy as np
import pandas as pd
import study


class StudyChecks(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        study.inputs()
        cls.series, cls.geo, cls.donors, cls.coverage = study.prepare()
        cls.w = study.weights(cls.series, 20, cls.donors, "synthetic")

    def test_weights_and_population(self):
        self.assertAlmostEqual(float(self.w.sum()), 1.0, places=12)
        self.assertGreaterEqual(float(self.w.min()), 0)
        self.assertEqual(len(self.donors), 50)
        self.assertNotIn(20, self.donors)
        self.assertNotIn(30, self.donors)
        self.assertNotIn(18, self.donors)

    def test_manual_reconstruction_from_raw_fractional_indexes(self):
        raw = pd.read_csv(study.RAW / "Affinity - City - Monthly.csv", na_values=["."])
        raw["date"] = pd.to_datetime(raw[["year", "month"]].assign(day=1))
        rows = raw.loc[raw.provisional.eq(0)].set_index(["date", "cityid"])
        output = pd.read_csv(study.OUT / "primary_results.csv").set_index("outcome")
        for key in study.LABELS:
            differences = []
            for start, end in [(study.PRE_START, study.PRE_END), ("2024-11-01", "2025-10-01")]:
                gaps = []
                for date in pd.date_range(start, end, freq="MS"):
                    observed = 1 + rows.loc[(date, 20), key]
                    log_comparison = sum(float(weight) * np.log(1 + rows.loc[(date, city), key])
                                         for city, weight in self.w.items())
                    gaps.append(100 * (np.log(observed) - log_comparison))
                differences.append(np.mean(gaps))
            self.assertAlmostEqual(differences[1] - differences[0], output.loc[key, "gap_log_points"], places=7)

    def test_post_period_cannot_change_weights(self):
        altered = {k: v.copy() for k, v in self.series.items()}
        for frame in altered.values():
            frame.loc["2024-03-01":, :] += 1000
        other = study.weights(altered, 20, self.donors, "synthetic")
        np.testing.assert_allclose(other, self.w, atol=1e-12)

    def test_synthetic_known_change(self):
        dates = pd.date_range("2022-01-01", "2026-05-01", freq="MS")
        frame = pd.DataFrame({1: np.zeros(len(dates)), 2: np.zeros(len(dates)), 3: np.zeros(len(dates))}, index=dates)
        frame.loc["2024-11-01":, 1] = -10
        synthetic = {key: frame.copy() for key in study.LABELS}
        w = study.weights(synthetic, 1, [2, 3], "synthetic")
        calculated = study.paths(synthetic, 1, w)["spend_aer"]
        self.assertAlmostEqual(calculated.loc["2024-11-01":"2025-10-01", "gap"].mean(), -10)
        self.assertAlmostEqual(calculated.loc[study.PRE_START:study.PRE_END, "gap"].mean(), 0)

    def test_complete_specification_grid(self):
        spec = pd.read_csv(study.OUT / "specifications.csv")
        rank = pd.read_csv(study.OUT / "ranked_discretionary_estimates.csv")
        self.assertEqual(len(spec), 108)
        self.assertEqual(len(rank), 54)
        self.assertFalse(spec.duplicated(["outcome", "method", "start", "months"]).any())
        self.assertTrue(rank.gap_log_points.is_monotonic_increasing)
        self.assertAlmostEqual(rank.gap_log_points.iloc[0], spec.loc[spec.outcome.isin(study.CORE), "gap_log_points"].min())
        np.testing.assert_allclose(spec.observed_change_log_points - spec.comparison_change_log_points,
                                   spec.gap_log_points, atol=1e-7)

    def test_placebo_selection_comparison(self):
        all_specs = pd.read_csv(study.OUT / "placebo_specifications.csv")
        summaries = pd.read_csv(study.OUT / "placebo_statistics.csv")
        self.assertEqual(len(all_specs), 5400)
        self.assertEqual(set(all_specs.target), set(self.donors))
        selected = all_specs.loc[all_specs.outcome.isin(study.CORE)].groupby("target").gap_log_points.min()
        released = summaries.loc[summaries.statistic.eq("minimum_discretionary")].set_index("target").gap_log_points
        np.testing.assert_allclose(selected.sort_index(), released.sort_index())

    def test_fixed_series_bootstrap(self):
        lower, upper = study.stability_interval(np.full(12, -7.0), 3, np.random.default_rng(12))
        self.assertEqual(lower, -7)
        self.assertEqual(upper, -7)


if __name__ == "__main__":
    unittest.main()
```

<!-- PYTHON_PIPELINE_END -->
