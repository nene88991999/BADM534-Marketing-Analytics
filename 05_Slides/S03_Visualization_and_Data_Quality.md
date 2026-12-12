# Visualization and Data Quality

By Nathan Yang

Session 03. M2. 170 minutes.

[PDF](S03_Visualization_and_Data_Quality.pdf) | [LaTeX](S03_Visualization_and_Data_Quality.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Choose displays that preserve the intended comparison.
- Explain composition reversals and uncertainty.
- Use domain knowledge to define transparent sensitivity analyses.
- Distinguish customer-level spread from uncertainty in paired changes.

## Related Materials

- [M2. Customer Data, Measurement, and Visualization](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)
- [Statistical Graphics for Marketing Decisions](../03_Data_and_Code/Statistical_Graphics/README.md)
- [Recurring mHealth Examples](../03_Data_and_Code/mHealth/recurring_examples/README.md)
- [Digital Usage and Customer Access](../03_Data_and_Code/Digital_Usage/README.md)

[Midpoint activity: A Nutrition Chart with a Defensible Comparison](activities/S03.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Nutrition Chart with a Defensible Comparison |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Visualization and Data Quality

Marketing Analytics. By Nathan Yang.

## Slide 2: A View Depends on Its Frame

A visual comparison depends on its scale and frame.

![Travelers examine a mountain through differently positioned wooden frames.](assets/proportional_views.png)

**Image description:** Travelers examine a mountain through differently positioned wooden frames.

An unchanged object can appear different under a changed frame. A statistical graphic needs a defensible scale and comparison.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Campaign Comparison

- Campaign B converts more new and returning customers within each group.
- Its aggregate conversion rate is lower.
- The customer mix determines which comparison the aggregate makes.

The synthetic campaigns differ in the proportion of returning customers. The group rates and the aggregate can move in opposite directions without an arithmetic error.

Source: M2, Section 2.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 4: Customer Mix Reverses the Ranking

Synthetic campaigns. Both within-group rates rise by one percentage point.

**Figure description:** Campaign A converts 9% of new and 80% of returning customers. B converts 10% and 81%. The observed rates are 44.5% and 33.7%, while a common 50:50 mix gives 44.5% and 45.5%.

[Editable TikZ](../06_Lecture_Notes/figures/M02_mix_reversal.tex)

Standardization holds group weights fixed. It supplies a common-population descriptive comparison. Causal interpretation would require evidence about assignment and comparability within groups.

Source: M2, Section 2.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 5: A Standardized Conversion Rate

Use common customer-group weights $w_g$ for each campaign $c$.

$$
\bar p_c^{\mathrm{std}}=\sum_g w_g p_{cg},\qquad \sum_g w_g=1
$$

Changing the weights changes the population represented by the rate.

The same weights should apply to every campaign in the stated comparison. The group-specific rates can still reflect selection or other differences within groups.

Source: M2, Section 2.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 6: A Chart Needs a Common Comparison

Visual comparability begins with the construction of the comparison.

**Figure description:** Three rows identify changes needed before comparing charts: common weights, matched people, and aligned time windows.

[Editable TikZ](figures/S03_comparison.tex)

A common axis cannot repair a different denominator. Standardization changes the population weighting; pairing changes the comparison and its uncertainty; aligning horizons changes which outcomes count. Describe the chosen comparison in the caption before interpreting a ranking.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 7: Chart Choice Follows the Question

- Aligned positions compare magnitudes.
- Lines compare changes over ordered time.
- Distributions reveal spread and concentration.
- Paired displays preserve within-customer changes.

A mean alone can hide whether a change is widespread or concentrated in a small set of customers. Chart choice should follow the estimand and the decision.

Source: M2, Section 2.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 8: A Mean Decline Can Hide a Stable Median

mHealth comparison uses paired customers and a common observation window.

**Figure description:** The empirical distributions and paired changes distinguish the average change from the fraction of customers whose activity changed. A few large declines can move the mean.

[Editable TikZ](../06_Lecture_Notes/figures/M02_logging_distribution.tex)

Distribution spread describes variation among customer outcomes. Uncertainty about an average describes how precisely that average is estimated. They require different displays.

Source: M2, Section 2.14.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 9: Uncertainty and Dependence

- Repeated days for one customer share common influences.
- Customer-level resampling preserves each customer history.
- A confidence interval and a percentile range describe different objects.

An independent-day bootstrap treats days as separate sampling units and can understate uncertainty when observations within a user are correlated. A paired difference should also preserve the pairing.

Source: M3, Section 3.6.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M03_Regression.md

## Slide 10: Spending Levels and Customer Changes

Eight synthetic customers; mean change is 5 dollars. Conditional 95% t interval: [4.368, 5.632].

**Figure description:** Thin lines join each customer across two one-month windows. Levels range widely, while every change is 4, 5, or 6 dollars. The right panel separates individual changes from the mean and conditional t interval.

[Editable TikZ](../06_Lecture_Notes/figures/M02_paired_spending.tex)

Spending rises from 72.50 to 77.50 dollars per customer per month. The paired standard error is 0.267. The t interval assumes independent normally distributed customer differences under a hypothetical sampling model. These fixed synthetic rows provide no evidence of a causal program effect.

Source: M2 Section 2.22. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 11: The Sampling Unit Determines Uncertainty

- Preserve customer pairs and compare equal observation windows.
- Within-customer covariance can make a mean change precise.
- A before/after change needs a counterfactual design for a causal claim.

In the synthetic example, dropping the covariance between each customer’s before and after values produces an inapplicable standard error of 18.402 dollars. Reordering complete rows preserves the paired result, while reassigning only the after values changes the pairing and its uncertainty. When customers are independent sampling units, resample whole pairs to preserve that dependence. Statistical_Graphics contains the full inputs, Python program, and checks.

Source: ../03_Data_and_Code/Statistical_Graphics/README.md https://warint.github.io/pystatlas/group-comparisons/

## Slide 12: Nutrition Knowledge and Measurement

- A recorded food log can omit meals and portions.
- Energy plausibility depends on the measurement instrument and physiology.
- Age, body size, activity, and recording duration affect screening.

These records contain perturbed weights and undocumented source codes. The course example does not treat an undocumented gender code as validated physiological sex or a goal code as measured activity.

Source: M2, Section 2.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 13: Sample Restrictions Change the Comparison

mHealth screening alternatives are explicit analysis choices.

**Figure description:** The figure compares sample definitions and their consequences. Structural checks, age restrictions, and imposed calorie ranges serve different purposes.

[Editable TikZ](../06_Lecture_Notes/figures/M02_mhealth_screening.tex)

An imposed calorie range is a sensitivity analysis, not an individual diagnosis of adequate intake. Report the observations retained under each rule and compare the resulting estimands.

Source: M2, Section 2.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 14: A Plausibility Flag Requires a Decision

Plausibility screening changes the population as well as the values.

**Figure description:** A flagged intake record proceeds to review of units and coverage, a documented decision, and a comparison of populations under alternative screens.

[Editable TikZ](figures/S03_screening.tex)

An unusual reported intake can reflect an entry error, incomplete logging, or an unusual day. A physiological screen needs the relevant instrument, population, and inputs. Keep the flag separate from exclusion so that the effect of the restriction remains visible.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 15: Energy-Plausibility Screens

- An intake-to-requirement comparison needs defined inputs.
- Unobserved physiological inputs remain missing.
- A hypothetical Goldberg calculation teaches the method separately from the logs.

The Goldberg example in the notes is an explicitly hypothetical scenario. Its inputs should not be silently imputed from undocumented codes. Screening validity depends on the instrument and population.

Source: M2, Section 2.11.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 16: Interactive Comparisons

- Keep comparable panels on common scales.
- Display the eligible population and current selection.
- Preserve customers with no recorded days when the estimand includes them.

Changing a slider can change the population, the denominator, and the axis range simultaneously. These changes should remain visible and should be checked against an aggregate table.

Source: M2, Section 2.15, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 17: A Larger Footprint Can Preserve the Same Access

Synthetic square road loop. Filling changes the footprint; all four nodes remain reachable.

**Figure description:** The square-corner road corridor covers 1.60 square kilometers. Filling its interior shades 4.84 square kilometers. Both panels retain the same four reachable corner nodes and no modeled route to the center.

[Editable TikZ](../06_Lecture_Notes/figures/M02_map_footprint.tex)

A two-kilometer square has four two-minute edges, allowing all four nodes to be reached from one corner within five minutes. Extending a hypothetical corridor 0.1 kilometer to either side gives an area of 2.2 squared minus 1.8 squared, or 1.60 square kilometers. Filling its hole raises the displayed area to 4.84 square kilometers without adding any route, node, or access permission. This analytic geometry calculation shows how a display can change the apparent footprint while preserving access; it does not execute an upstream isochrone function.

Source: Marketing Analytics Lecture Notes. M2 §2.23. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 18: Access and the Map’s Denominator

- Specify origins, eligible destinations, mode, costs, and threshold.
- Check graph weights and units before interpreting a travel contour.
- Keep disconnected origins and missing availability visible.
- Reconcile reachable nodes separately from shaded area.

A location can appear inside a filled polygon while lacking a modeled connection. Water, private parcels, missing paths, and snapping choices require separate consideration. A meter-based distance requires a metric definition or suitable projection; a common coordinate-system label alone does not supply meters. Full runnable Python is in M2 §2.23.

Source: Marketing Analytics Lecture Notes. M2 §2.23. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 19: A Common Scale for Comparable Panels

- Use the same units and axis range for the same comparison.
- Preserve zero when bar length encodes magnitude.
- Explain any transformed scale.

A viewer should not have to reconstruct different scales to compare panels. A logarithmic scale can clarify proportional differences, while a level scale answers a different question. The transformation must match the claim.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 20: The Weight Gives an Observation Its Influence

- Equal rows can overweight frequent customers.
- Equal customers can answer a customer-level question.
- Population weights require a justified target.

A weight defines how each observation contributes. It can repair a mismatch with a target population only under an appropriate sampling and adjustment argument. State the target before choosing a weight.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 21: Variation and Estimation Uncertainty

- A distribution describes differences across people.
- A confidence interval describes an estimator’s sampling behavior.
- A prediction interval concerns a future outcome.

These intervals can differ sharply in width because they answer different questions. A precise population mean can coexist with wide customer variation. Choose the display according to the decision’s object.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 22: A Nutrition Chart with a Defensible Comparison

- Two mHealth charts summarize recorded intake under different screening rules. One uses all observed logging days; the other retains only days passing a nutrition plausibility screen.
- Would you change the chart, the screening rule, or the claim? Explain why.
- Discuss in a small group and give one reason for your initial judgment.

Two mHealth charts summarize recorded intake under different screening rules. One uses all observed logging days; the other retains only days passing a nutrition plausibility screen.

Source: [Midpoint activity](activities/S03.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 23: Evidence for the Comparison

- A logged day differs from a complete day of intake.
- A flag can reflect an entry error or incomplete recording.
- Screening changes the retained population.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S03.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 24: A Defensible Group Response

- Specify the population and denominator for each chart.
- Choose a common comparison that addresses the question.
- Describe a figure that shows the consequence of screening.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S03.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 25: The Strongest Challenge

- Who disappears under the stricter screen?
- Does a narrower distribution establish better measurement?
- Which physiological inputs does the screen require?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S03.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 26: Reasons for the Revised Decision

- Separate data-quality flags from analysis exclusions.
- Compare retained and excluded observations.
- Interpret recorded intake within the instrument’s coverage.

Nutrition knowledge can improve data assessment when the screen matches the population and available inputs. A cleaner-looking chart is insufficient evidence of validity. The comparison should reveal which records and people the restriction removes.

Source: [Midpoint activity](activities/S03.md). [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 27: Preserve the Pairing

Change within the same people requires linked observations.

![Continuous silk threads connect distinctive beads at two points, preserving each pair through crossings.](assets/paired_threads.png)

**Image description:** Continuous silk threads connect distinctive beads at two points, preserving each pair through crossings.

A before-and-after comparison within the same people uses the identity connecting their observations. Separate group averages can change because the composition of the groups changes.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Access Changes the Evidence Sample

Marketing journal review, 2023–2026: retrieval determines which papers receive a full-text agency assessment.

November 5, 2026 snapshot. Counts refer to DOI records and retrieved versions.

**Figure description:** The 886-record census becomes 824 eligible records, 103 retrieved versions, and 48 papers coded with potential agency concerns. Access and coding change the denominator.

[Editable TikZ](../06_Lecture_Notes/figures/M02_literature_selection.tex)

The primary mechanism sample includes 47 potential-dual-use reviews and one reported choice concern. Abstract-only papers selected for teaching enter a separate sensitivity sample. Unreviewed papers retain missing codes. The complete coverage calculation appears in M2 Section 2.20.

Source: ../01_Resources/13_Consumer_Agency_and_Recent_Research/README.md

## Slide 29: Selected Findings at a Fixed Date

| Published Category | Claims |
| --- | --- |
| Expired | 22 |
| Weakened | 17 |
| Persists | 8 |
| Strengthened | 3 |

Fifty selected claims, twenty models, and a September 2026 endpoint.

The released data contain 1,000 model-claim pairs, with eight flagged unreliable comparisons. These categories describe the selected claims under the authors' rules. An expired category allows a residual effect and exceptions among individual models. The point-estimate threshold is not the whole classification rule.

Source: (Queen and Zou, 2026). https://zou-group.github.io/llm-claims-shelf-life/ M2 §2.21. ../01_Resources/14_LLM_Evidence_and_Revalidation/README.md

## Slide 30: Follow-up Changes the Denominator

LLM research claims: track when findings cease to hold as evaluated models change (Queen and Zou, 2026).

All fifty claims contribute follow-up; 28 remain right-censored.

**Figure description:** Kaplan-Meier point estimates give 4.0%, 16.0%, and 38.9% expired at six, twelve, and twenty-four months. Published estimated dates are treated as fixed.

[Editable TikZ](../06_Lecture_Notes/figures/M02_claim_followup.tex)

The 15.75-month mean conditions on the 22 expired claims. It is not an expected lifetime for all findings. The displayed calculation retains the unexpired claims until the observation endpoint. Interval-based and model-count dates are treated as the authors' point estimates; their uncertainty is not propagated.

Source: (Queen and Zou, 2026), released fitted dates; original course calculation. ../01_Resources/14_LLM_Evidence_and_Revalidation/README.md

## Slide 31: A Public-Signal Measurement Problem

- A product can acquire a new page title while demand stays unchanged.
- A single-title series then misses part of its recorded attention.
- Coverage, redirects, and missing dates require an assessment.

Pageviews measure attention to selected pages. They do not directly measure paid demand or unique customers. Alias aggregation also needs checks for duplicate coverage.

Source: M2, Section 2.17, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 32: Title Changes and Apparent Declines

Generative-AI products: Wikipedia pageviews can move between titles when a product is renamed.

The supplied public pageview capture uses observed title histories.

**Figure description:** A single-title view and an alias-aware view differ when the product identity moves across titles. The display retains the distinction between missing coverage and a measured zero.

[Editable TikZ](../06_Lecture_Notes/figures/M02_genai_titles.tex)

The GenAI measurement program validates date and title coverage before calculating a product series. Its saved tables are the values behind the plotted comparison.

Source: M2, Section 2.17.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 33: Evidence in a Management Presentation

- State the decision and supported result.
- Show the comparison, units, and denominator.
- Keep the qualification that could change the action beside the claim.

An executive summary can be concise while retaining consequential uncertainty. State the population and comparison in the chart title, with causal wording limited to claims supported by the design.

Source: M2, Section 2.7, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 34: Comparable Price Offers

- Match product, timing, eligibility, delivery, and all-in price.
- Include declined offers; purchases form a selected sample.
- Different prices leave the generating rule to be established.

A screenshot records an offer under particular conditions. Preserve those conditions and distinguish the displayed quote from the transaction price. Inventory changes, service costs, individual targeting, and random assignment can produce price differences. Comparison requires evidence about the relevant mechanism. Keep denominators and missing outcomes visible; a selected descriptive pattern does not establish a general causal effect. M2 §2.39 connects this example to the broader principles for honest charts.

Source: M2 §2.39; Teachout (2026), printed pp. 113–121. [Source review](../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/UNJUST_PRICES.md)

## Slide 35: Digital Usage Across Illinois

Windows-use indices: media and information (MCI); content creation and computation (CCI).

1,253 Illinois areas. Each index uses its own mean and standard deviation.

**Figure description:** Two point maps use Census internal points, fixed axes, and identical intervals below -1, between -1 and 1, and above 1. Each index has its own Illinois mean and standard deviation.

[Editable TikZ](../06_Lecture_Notes/figures/M02_digital_geography.tex)

Each point is an area, without a population or device-count weight. Equal standardized thresholds compare relative positions within each index, rather than identical levels in original units. Point density can reflect the density of postal identifiers. A point is neither a boundary polygon nor a device location.

Source: (Pereira et al., 2026); original course calculations. ../01_Resources/38_Digital_Usage_and_Inclusion/README.md

## Slide 36: Identifiers and Income Codes Change the Sample

- Restore 2,214 leading zeros before the geographic join.
- All 28,561 release identifiers match the archived Census extracts.
- Flag 50 open-ended income values; use 28,511 regression areas.

The ACS estimates cover 2017–2021; Windows activity covers October 2022–March 2023. ZCTAs approximate postal areas, so a matching string does not establish identical populations. Codes 2,499 and 250,001 represent income intervals. All 1,253 released Illinois areas remain in the map and clustering; one Illinois boundary-income record leaves the national regression sample.

Source: (Pereira et al., 2026); original course calculations. ../01_Resources/38_Digital_Usage_and_Inclusion/README.md

## Slide 37: Blank Areas on a Map

- A blank region can mean no observation.
- Zero activity requires adequate observation coverage.
- Display missingness separately from measured intensity.

Coloring unobserved locations as zero makes the measurement system appear more complete than it is. A coverage map often explains why a pattern appears. Compare the observation footprint before interpreting access or demand.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 38: A Dense Cluster of Points

- Overplotting can hide the number of observations.
- Transparency or aggregation can reveal concentration.
- Keep the aggregation unit visible.

A dense scatterplot can make a small number of repeated observations look like broad support. Binning changes the displayed unit; a density surface adds smoothing assumptions. Preserve a table or count companion for the plotted comparison.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 39: The Caption Carries a Substantive Claim

- Name the population, outcome, and comparison.
- State the unit and time horizon.
- Describe the pattern before interpreting its mechanism.

A caption should let a reader identify what the figure establishes. Its causal or welfare interpretation requires additional premises when the displayed data supply only a descriptive pattern.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 40: A Screen Can Change the Target Population

- Compare retained and excluded observations.
- Explain the substantive reason for the threshold.
- Check whether the conclusion depends on the screen.

A convenient cutoff can remove observations central to a consumer-harm question. Nutrition knowledge can motivate a plausible screen, but incomplete logging and measurement error require separate consideration. Keep an interpretable sensitivity comparison.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 41: Geographic Access and Customer Need

- A reachable store differs from a nearby point.
- Travel networks and opening hours affect feasibility.
- An area average leaves individual needs unresolved.

A geographic display can summarize where services are observed. Accessibility requires a route, travel constraints, and an available service. The welfare interpretation additionally depends on who needs that service and which alternatives are feasible.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 42: A Chart Worth Revising

- Identify the visual feature that drives the conclusion.
- Reconstruct its denominator independently.
- Revise the claim if a reasonable comparison changes it.

A chart assessment should identify an actual inferential consequence. Cosmetic changes help readability, while changed denominators, weights, and scales can alter the substantive comparison. Explain which kind of revision is needed.

Source: Marketing Analytics Lecture Notes. [M2 lecture notes](../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md)

## Slide 43: An Unchanged Price Can Accompany a Higher Bill

Household electricity: price per MWh and the monthly bill measure different objects.

Synthetic monthly comparison: 1,000 accounts, matched revenue, sales, and account-months.

**Figure description:** Realized price times average usage equals the average bill. The unit price stays at USD 100 per MWh while usage rises from 1.0 to 1.1 MWh per account-month; the bill rises from USD 100 to USD 110.

[Editable TikZ](../06_Lecture_Notes/figures/M02_price_and_bill.tex)

Ask for a prediction before revealing the product. Changing price to 125 and usage to 0.8 gives a bill of 100. The accounting identity concerns matched customer classes and periods. Causal attribution needs a counterfactual; household affordability also requires resources and needs.

Source: M2 §2.29. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md; ../08_Wiki/pilot/LESSON.md

## Slide 44: The Same Public File Can Support Opposite Worlds

Household electricity: two synthetic populations release identical records for half their households.

Synthetic: 400 households per world; monthly effects in USD.

**Figure description:** A and B are identical in both releases: 200 households with effects of minus 10. The unreleased 200 have effects of plus 30 in H and minus 10 in L. Full-population means are plus 10 and minus 10.

[Editable TikZ](figures/selected_evidence.tex)

In both constructed worlds, all current bills are recorded internally and all other causes of bills are held fixed, so the prior bill equals the current no-project bill. This setup grants identification within each population and isolates which records are released. Weighting can adjust positive inclusion probabilities, but a stratum with zero probability of release contributes no observed outcomes to recover. M2 §2.31 supplies the complete program, positive-inclusion comparisons, and support bounds.

Source: M2 §§2.30–2.31. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md

## Slide 45: Visualization Discussion

- Which customers receive weight in the chart?
- Could sample restrictions reverse the recommendation?
- What does the uncertainty interval include?

The answers should identify whether the unit is an event, a day, or a customer. Sensitivity to inclusion rules can indicate that the decision depends on a narrower population than the headline suggests.

Source: M2, Section 2.8, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md
