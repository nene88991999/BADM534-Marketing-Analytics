# Data Centers and Household Budgets

By Nathan Yang

Case 03. M1–M9. 170 minutes. Alternative class sequence; no additional scheduled meeting.

[PDF](C03_Data_Centers_and_Household_Budgets.pdf) | [LaTeX](C03_Data_Centers_and_Household_Budgets.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Reproduce public spending comparisons with explicit outcomes, populations, timing, and units.
- Evaluate specification selection, counterfactual stability, and institutional mechanisms.
- Develop a Scanlonian argument connecting household evidence to a proportionate decision.

## Related Materials

- [Detailed notes](../06_Lecture_Notes/cases/Data_Centers_and_Household_Budgets.md)
- [Notes PDF](../06_Lecture_Notes/Data_Centers_and_Household_Budgets_Case.pdf)
- [Data and complete Python](../03_Data_and_Code/Data_Centers_and_Household_Spending/README.md)

[Midpoint activity: Household Burdens and Public Claims](../07_Labs/Data_Centers_and_Household_Budgets/README.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–35 | 1–10 | Household decision, measurement, and project timing |
| 35–75 | 11–21 | Comparison design, outcomes, and specification selection |
| 75–100 | 22–26 | Group activity and public-claim revision |
| 100–110 | 27–27 | Break |
| 110–145 | 28–36 | Sensitivity, institutional evidence, and the earlier price claim |
| 145–170 | 37–45 | Ontology, reasonable objections, and accountable investigation |

## Slide 1: Data Centers and Household Budgets

Marketing Analytics. By Nathan Yang.

## Slide 2: What Remains in the Household Budget?

An electricity obligation changes the choices a household can afford.

![A lamp, meter, cloth, and a few coins occupy the foreground; a server building stands across the water.](assets/household_electricity_budget.png)

**Image description:** A lamp, meter, cloth, and a few coins occupy the foreground; a server building stands across the water.

The illustration connects an essential service with purchases and savings that may absorb a higher bill. It depicts a budget mechanism, rather than an observed household or an actual facility. The analysis begins with the people bearing the obligation.

## Slide 3: The Decision Facing Residents

- Who finances the additional infrastructure?
- Which household choices absorb a higher bill?
- What evidence justifies investigation or reassurance?

A resident may face a consequential cost without the ability to change utilities or obtain the underlying allocation records. The decision concerns investigation, explanation, and protection. A county spending comparison can inform that decision while leaving causal attribution unresolved.

## Slide 4: Several Margins Can Absorb a Higher Bill

Within the same household, period, and currency:

$$
Y+L=E+N+D+S
$$

Income and borrowing finance electricity, other necessities, discretionary purchases, and saving.

Y is disposable income, L is net new borrowing, E is electricity expenditure, N is other essentials, D is discretionary expenditure, and S is net saving. Holding the other terms fixed, a one-dollar increase in E displaces one dollar of D. Actual households can instead change borrowing, saving, electricity use, or other necessities. The identity does not estimate their response.

## Slide 5: Entry Has Several Paths to Spending

Aggregate spending combines cost, income, and local economic channels.

**Figure description:** Entry connects to bills and income, both of which affect household adjustments. Local economic conditions influence entry and spending.

[Editable TikZ](../06_Lecture_Notes/figures/M09_household_budget_paths.tex)

Construction employment can increase spending while electricity obligations burden other households. Post-entry income may mediate part of the total effect. Controlling for it changes the question and does not automatically resolve confounding.

## Slide 6: A Unit Price Leaves Incidence Unresolved

- Utility revenue divided by MWh describes an average.
- Actual bills also depend on use, tariffs, and fixed charges.
- Affordability depends on resources, needs, and alternatives.

A precisely estimated average unit price does not identify how costs are distributed or how households meet them. An affordability claim requires additional evidence and normative premises. The same distinction applies when an average card-spending index is interpreted as a complete account of welfare.

## Slide 7: The Public Spending Record

- Affinity Solutions card-spending aggregates.
- Transactions assigned to the resident’s ZIP code.
- Memphis city-area ID 20 corresponds to Shelby County.

The observation is an area-month index. Purchases by these residents can occur outside the area. The source does not provide individual household bills or a household spending panel. City-area categories support the discretionary comparison; the county file supplies total spending only.

Source: [Public data, institutional records, and methods](../01_Resources/58_Data_Centers_and_Household_Spending/README.md)

## Slide 8: Coverage Defines the Comparison

- 52 areas have observations; Indianapolis is absent.
- Exclude Nashville because of shared TVA exposure.
- 50 eligible comparison areas remain.

The metadata list 53 city areas, but the frozen spending file contains 52. The analysis requires complete observations for the stated outcomes and dates. These checks establish data coverage. They do not establish that comparison areas lacked data-center activity or electricity-market spillovers.

Source: [Reproducible tables](../03_Data_and_Code/Data_Centers_and_Household_Spending/results/README.md)

## Slide 9: Define the Outcomes Before Their Signs

- Primary: arts, entertainment, and recreation.
- Complementary: apparel; accommodation and food.
- Context: retail, all spending, and grocery.

Apparel includes necessities, while accommodation and food services combines dining and travel. The categories indicate possible budget adjustments but do not define the whole moral importance of a purchase. Nominal seasonally adjusted indexes use January 6–February 2, 2020 as their reference. Adding category indexes would create a meaningless total.

## Slide 10: A Project Has Several Dates

Investment, operation, grid service, and household billing have different dates.

**Figure description:** The diagram places a 2023 rate proposal before 2024 utility discussions and announcement, then distinguishes October 2024 operational confirmation from May 2025 grid-service confirmation.

[Editable TikZ](../06_Lecture_Notes/figures/M09_household_project_timeline.tex)

The operational confirmation comes from a supplier, and the grid-service confirmation comes from the utility. Each public date establishes that the event had occurred by then. The analysis does not treat either as an exact activation date. Colossus is a new facility in a county with earlier data centers.

## Slide 11: Fix the Windows Before Comparing Results

- Baseline: January 2022–February 2024.
- Primary post-period: November 2024–October 2025.
- Sensitivity: three starts and two horizons.

The baseline ends before documented utility discussions. The three post-period starts are July 2024, November 2024, and June 2025, each examined over six and twelve months. These alternatives represent announcement, operational confirmation, and grid-service confirmation. The locally dated plan preceded calculation of the spending contrasts; it is not an external registration.

Source: [Analysis plan](../03_Data_and_Code/Data_Centers_and_Household_Spending/PROTOCOL.md)

## Slide 12: Three Comparisons Use the Same Baseline

- Equal weights across fifty areas.
- Equal weights across five closest earlier paths.
- Nonnegative synthetic weights fitted to earlier paths.

All fitting uses the pre-period. The synthetic comparison fits the three discretionary outcomes together after centering and scaling by Memphis pre-period standard deviations. A fixed penalty of 0.05 times the squared weight norm limits concentration. Each method applies one common weight vector to all outcomes.

Source: [Synthetic-control design considerations (Abadie, 2021)](https://economics.mit.edu/sites/default/files/publications/jel.20191450.pdf)

## Slide 13: Fitting a Path Requires a Credible Comparison

- Weights reproduce selected earlier patterns.
- Earlier similarity does not certify later comparability.
- Exposure histories and local shocks still matter.

The largest synthetic weights are Jacksonville, 22.22%; Cleveland, 18.70%; and Minneapolis, 12.68%. Their influence makes the substantive reasons for inclusion important. A reproducible optimization can solve the numerical problem while leaving the economic comparison poorly justified.

## Slide 14: Compare Changes in the Log Index

Transform the published fractional index with $y=100\log(1+x)$, then calculate:

$$
\widehat{\delta}=\overline{(y_T-\sum_j w_jy_j)}_{\rm post}-\overline{(y_T-\sum_j w_jy_j)}_{\rm pre}
$$

The result is a log-point difference in changes for the same outcome.

The baseline contains 26 months. The post average uses the stated six- or twelve-month horizon. The weights sum to one and are fitted before the exposure window. Subtracting the earlier gap aligns levels; it does not establish the missing path without the project.

## Slide 15: An Index Gap Has a Specific Meaning

- Convert log points with $100[\exp(\widehat{\delta}/100)-1]$.
- The comparison concerns nominal card spending.
- Dollar losses require additional information.

The converted gap is a relative difference against the aligned comparison path. Category dollar weights and household electricity bills are absent. Multiplying the gap by the population would not recover household losses. Inflation, migration, and changing card coverage can affect the index.

## Slide 16: Apparel Spending Diverges

The negative apparel comparison warrants examination of its timing and stability.

**Figure description:** An orange Shelby County path and dashed blue synthetic path show monthly apparel spending. Vertical markers identify the end of the baseline and start of the primary post-period.

[Editable TikZ](../06_Lecture_Notes/figures/M09_household_apparel_path.tex)

The picture preserves the earlier and later fluctuations. The six-month window from November 2024 through April 2025 gives the most negative of the specified discretionary comparisons. A visually suggestive difference still needs a credible no-project path and an institutional explanation.

## Slide 17: The Largest Negative Discretionary Comparison

| November 2024–April 2025 | Log-Point Change |
| --- | --- |
| Shelby County | −4.64 |
| Aligned synthetic comparison | −1.59 |
| Difference | −3.06 |

The difference corresponds to a 3.01% relative apparel decline.

Changes are relative to each series’ January 2022–February 2024 baseline mean. This is the minimum among 54 discretionary comparisons. Selecting it after seeing the full set makes it an exploratory finding. It does not estimate a household dollar loss or identify the electricity-cost mechanism.

## Slide 18: The Primary Window Gives Mixed Outcomes

| November 2024–October 2025 | Relative Gap |
| --- | --- |
| Arts and recreation | +13.80% |
| Apparel | −2.54% |
| Accommodation and food | +2.93% |
| Retail excluding grocery | +1.12% |
| All spending | +4.03% |
| Grocery | +0.56% |

Synthetic comparison; nominal indexes; 26-month baseline.

The primary recreation outcome rises, as do the broader spending comparisons. These findings rule out describing this exercise as a general observed contraction in discretionary spending. A positive area average also leaves particular household losses unresolved.

## Slide 19: Keep the Full Specification Set Visible

Six outcomes, three methods, three starts, and two horizons produce 108 comparisons.

**Figure description:** Orange points show all eighteen specifications within each outcome. Blue diamonds mark the synthetic twelve-month primary window; the vertical reference is zero.

[Editable TikZ](../06_Lecture_Notes/figures/M09_household_specifications.tex)

The display describes how results change across specified choices. It does not implement a joint causal test. The method is useful because a selected minimum can look more compelling when the surrounding comparisons disappear.

## Slide 20: Five of Fifty-Four Discretionary Comparisons Fall

- The smallest estimate is an outcome of a search.
- Alternative windows and comparisons often increase.
- A desired sign supplies no reason to select a design.

The 54 discretionary specifications combine three outcomes with three methods, three starts, and two horizons. The complete grid includes another 54 broader-outcome comparisons. Both the roles of the outcomes and the search procedure remain visible.

Source: [Specification analysis (Simonsohn et al., 2020)](https://www.nature.com/articles/s41562-020-0912-z)

## Slide 21: Evaluate a Proposed Public Claim

- Proposed claim: “The project reduced household spending.”
- Which population and outcome does this sentence imply?
- Which additional premise would make its causal verb valid?

This is a proposed classroom statement for criticism, not the empirical conclusion. It conflates an apparel index, overall household spending, and an effect caused by the project. Rewriting it requires the comparison, period, sensitivity, and scope to remain explicit.

## Slide 22: Activity: Decide What the Evidence Justifies

- Work in groups of three or four.
- Choose a public statement and a proportionate next action.
- Support both with explicit premises.

Minutes 75–80. One person represents a resident, one evaluates the comparison, and one examines the utility record. An additional participant can test objections to the proposed principle. The task is ungraded practice; no assignment requirement follows from this sequence.

Source: [Activity worksheet](../07_Labs/Data_Centers_and_Household_Budgets/README.md)

## Slide 23: Activity: Read the Evidence Together

- Apparel: −3.01% over the selected six months.
- Primary recreation: +13.80% over twelve months.
- Omitting Cleveland reverses the apparel sign.

Minutes 80–85. Explain why the three statements can all be true. Identify the population, window, and comparison for each. A useful public sentence preserves the negative signal without allowing it to stand for every outcome or household.

## Slide 24: Activity: Reconstruct the Cost Mechanism

- The local rate plan predates the project.
- The utility reports company payment for specified connection works.
- Which unobserved cost could still reach households?

Minutes 85–90. Separate the existing local rate plan from later wholesale costs and distinguish the stated connection works from all future system costs. Record the evidence needed to investigate the remaining channel. The available records do not prove comprehensive cost insulation or household pass-through.

Source: [Public data, institutional records, and methods](../01_Resources/58_Data_Centers_and_Household_Spending/README.md)

## Slide 25: Activity: State the Strongest Personal Objection

- A resident faces a risk and lacks the underlying records.
- An unsupported causal accusation can also impose personal costs.
- What feasible principle addresses these objections?

Minutes 90–95. Identify people and the burdens they bear, including workers or residents affected by institutional decisions. Prestige, profit, and a preferred statistical result do not independently settle the justification. Compare a categorical verdict with truthful communication and proportionate inquiry.

## Slide 26: Activity: Rewrite the Claim

- State the apparel comparison and its sensitivity.
- Name the missing causal and household evidence.
- Explain why further investigation is reasonable.

Minutes 95–100. A supported answer reports a fragile decline in a nominal apparel index around the rollout and requests evidence on bills, allocation, and household adjustments. Groups should explain what finding would change their recommendation. Preserve the distinction between a reason to investigate and a proven causal harm.

## Slide 27: A Selected Fragment Changes the Story

The smallest estimate needs the surrounding comparisons to be understood.

![A wooden frame isolates a torn section of one cloth roll while other rolls and a meter remain visible.](assets/selected_spending_fragment.png)

**Image description:** A wooden frame isolates a torn section of one cloth roll while other rolls and a meter remain visible.

Minutes 100–110 provide a break. The conceptual illustration represents selection from a larger record. The isolated tear is not empirical evidence. On return, the same selection rule will be applied to every comparison area.

## Slide 28: Test Earlier Forecasting Stability

- Fit through August 2023.
- Hold out September 2023–February 2024.
- Apparel root mean squared discrepancy: 9.64 log points.

The six held-out months precede documented utility discussions and are excluded from fitting. Their discrepancy is a warning about stability in the missing future path. It is distinct from in-sample fit and from uncertainty caused by selecting a negative post-period result.

Source: [Reproducible tables](../03_Data_and_Code/Data_Centers_and_Household_Spending/results/README.md)

## Slide 29: One Comparison Area Reverses the Sign

The twelve-month apparel result depends materially on donor composition.

**Figure description:** Five dots show the apparel gap after separately omitting each of the five largest-weight donors. The original estimate is dashed. Omitting Cleveland produces a positive gap.

[Editable TikZ](../06_Lecture_Notes/figures/M09_household_donor_sensitivity.tex)

The Cleveland omission gives +1.89%, while the Jacksonville omission gives −5.04%. Both changes are retained. A donor restriction should be justified by exposure, measurement, or comparability before its desired effect on the estimate is considered.

## Slide 30: Conditional Stability Depends on Block Length

| Resampled Block | Interval in Log Points |
| --- | --- |
| Three months | [−6.28, +0.87] |
| Six months | [−5.04, −0.12] |

Apparel, twelve-month window; fitted weights and baseline held fixed.

The seed is fixed and each calculation uses 5,000 moving-block draws. These intervals describe stability under the stated resampling calculation. They omit location selection, counterfactual error, baseline uncertainty, and weight estimation. Choosing only the interval that excludes zero would conceal consequential temporal assumptions.

## Slide 31: Apply the Same Search to Other Areas

44 of 50 placebo minima are equally or more negative than Memphis.

**Figure description:** A histogram shows each comparison area’s smallest discretionary gap across the same 54 specifications. An orange line marks the Memphis minimum.

[Editable TikZ](../06_Lecture_Notes/figures/M09_household_search_placebos.tex)

The result makes the selected negative estimate unexceptional in this diagnostic. No randomization p-value follows: geographic exchangeability and absence of exposure in the comparison areas have not been established. The full placebo grid preserves the search for each area.

## Slide 32: Institutional Records Constrain the Story

- Local rate increases were planned before arrival.
- Specified transmission and substation works were paid by xAI.
- System-wide and future cost incidence require separate evidence.

The October 2023 budget and 2024 annual report identify the earlier local rate plan. The May 2025 utility statement describes specific works funded by xAI and payment of the prevailing industrial rate. These records limit a simple pass-through story while leaving other cost categories open.

Source: [Public data, institutional records, and methods](../01_Resources/58_Data_Centers_and_Household_Spending/README.md)

## Slide 33: A Stronger Household Study Needs Linked Evidence

- Actual bills, usage, income, debt, and spending.
- Verified service areas and rate-effective dates.
- Comparison households with defensible exposure histories.

An anonymized panel could distinguish lower purchases from higher borrowing or reduced saving and identify losses hidden by area averages. Attrition and changing composition belong in the design. Multiple verified projects would allow comparison across institutions and customer groups.

## Slide 34: The Earlier Paper Leaves a Material Effect Unresolved

- Four-owner slope: 0.158; standard error: 0.160.
- Fixed-normal 95% interval: [−0.156, 0.472].
- Units: dollars per MWh per exposure percentage point.

The earlier paper reports positive overall residential results and an imprecise four-owner subgroup estimate. The interval uses the published coefficient and standard error. Colossus is operated by xAI, outside that four-owner subgroup. The spending case examines a different outcome, operator, and observation unit.

Source: [Reported-table assessment (Rana et al., 2026)](../01_Resources/41_Statistical_Claims_and_Decisions/CLAIM_ASSESSMENT.md)

## Slide 35: Nonrejection Supplies No Harm Threshold

- A weak test can leave meaningful increases unresolved.
- Inverse power asks which alternatives the design could detect.
- Economic harmlessness needs a justified substantive threshold.

The course’s Andrews-based fixed-standard-error calculations assess sensitivity to specified positive alternatives. They retain the published clustering through the reported standard error and do not re-estimate the original design. Neither statistical insignificance nor a small share of historical growth defines an acceptable household burden.

Source: [Inverse-power calculations](../03_Data_and_Code/Statistical_Inference/README.md)

## Slide 36: Public Reassurance Extends the Claim

- The HBS coverage says the four companies’ centers have not raised consumer costs.
- The reported subgroup uncertainty leaves increases unresolved.
- That categorical reassurance warrants correction.

The HBS article is separately authored coverage. Its categorical subgroup statement is stronger than the statistical evidence. The criticism concerns the published inference and its possible influence on decisions; this case does not establish intent, a realized policy effect, or household losses caused by the coverage.

Source: [HBS coverage (Kost, 2026)](https://www.library.hbs.edu/working-knowledge/blaming-data-centers-for-higher-electric-bills-its-not-that-simple)

## Slide 37: Price, Burden, and Agency Are Different Objects

Each transition requires additional evidence or a justified premise.

**Figure description:** Four boxes distinguish average utility price, actual household bill, affordability, and agency. Below the connecting arrows are usage and fees, income and debt, and feasible alternatives and voice.

[Editable TikZ](../06_Lecture_Notes/figures/M09_household_ontology.tex)

The first object is an average measured ratio. The later objects include personal circumstances and normative claims. Measurement accuracy at the first stage cannot establish harmlessness at the last. The spending index also remains an aggregate that requires further interpretation.

## Slide 38: Ontological Laziness Begins with Substitution

- Convenient measurement can displace the object that matters.
- Historical price growth supplies no tolerance for household harm.
- People’s needs and authority remain relevant when unmeasured.

The ontologically lazy move lets the available ratio define the household burden under discussion. A narrow price study remains useful for its bounded question. The failure arises when its broader interpretation or public communication uses that object to settle affordability or agency without the necessary premises. The same criticism applies to treating a county spending index as sufficient evidence of household welfare.

## Slide 39: A Household Outcome the Authors Could Have Examined

- Public spending data offer a feasible additional question.
- The selected six-month window lies within 2020–2025.
- The counterexample concerns the sufficiency of the outcome.

The earlier study does not examine this household-spending outcome. Including it could have made the distance between unit prices and household adjustments explicit. The frozen vintage is November 28, 2026, so these exact estimates use a later release. The analysis does not establish that the authors saw and withheld the result, and the xAI case does not refute the separate four-owner coefficient.

## Slide 40: Empirical and Moral Premises Support Action

A fragile signal can support inquiry while limiting the causal claim.

**Figure description:** An empirical premise and a normative premise lead to investigation of bills, contracts, and experience, paired with a public statement that causal harm remains unresolved.

[Editable TikZ](../06_Lecture_Notes/figures/M09_household_reasons_and_action.tex)

Contractualist reasoning asks whether principles can be justified to the people bearing their burdens. A resident can object to categorical reassurance under unresolved risk, and a person affected by an unsupported accusation can also object. A truthful statement and proportionate investigation offer a feasible alternative.

## Slide 41: Choose a Maxim Others Could Reasonably Accept

- State what is known and what remains consequentially uncertain.
- Seek the evidence needed by those exposed to serious burdens.
- Revise the recommendation when its premises change.

The maxim concerns the analyst’s conduct under uncertainty. Applying Scanlon’s framework requires comparing the personal objections to available principles. It does not derive a particular econometric test or numerical threshold from contractualism. Prestige and a preferred result are insufficient reasons to disregard those objections.

Source: [Contractualist reasoning (Scanlon, 1998, chapter 5)](https://www.hup.harvard.edu/books/9780674004238)

## Slide 42: Match the Action to the Evidentiary Burden

- Requesting records can precede causal identification.
- Safeguards should address plausible mechanisms and burdens.
- Public accusations require support for their asserted facts.

A single evidentiary threshold need not govern every decision. Inquiry, disclosure, temporary protection, and a finding of liability impose different burdens and require different justifications. The case develops a moral argument for investigation; it does not state a jurisdiction-specific legal standard.

## Slide 43: Reproduce and Challenge the Comparison

- Run the pinned public inputs and complete Python.
- Verify units, joins, timing, and the independent calculations.
- Explain a design change before inspecting its desired sign.

The package includes the source CSV files, checksums, protocol, full 108-estimate grid, placebo calculations, and tests. The ordinary analysis runs offline. Complete Python appears in the detailed notes. Students can inspect or extend the analysis without transmitting data to an AI service.

Source: [Data and code](../03_Data_and_Code/Data_Centers_and_Household_Spending/README.md)

## Slide 44: Identify Evidence That Would Change the Judgment

- Household bills and documented cost allocation.
- A stable comparison with defensible exposure histories.
- Accounts of borrowing, deferred purchases, or service loss.

Quantitative and qualitative evidence can jointly test the proposed mechanism. Interviews should use transparent selection, preserve contrary accounts, and link excerpts to their context. A higher aggregate spending index would not settle those individual experiences, just as one negative category does not establish the mechanism.

## Slide 45: The Supported Finding and the Responsibility

- A fragile apparel decline merits examination.
- The current comparison establishes neither causal harm nor harmlessness.
- An accountable analysis justifies its outcome, claim, and action.

The scientific contribution is an inspectable investigation of a household outcome absent from the earlier study. Its ethical contribution is a principle of giving affected people an honest account of the evidence and feasible inquiry. This is the sense in which the case provides an exemplar: a workflow that can revise its conclusion rather than depend on producing one preferred sign.
