# Conjoint and Product Design

By Nathan Yang

Session 05. M4. 170 minutes.

[PDF](S05_Conjoint_and_Product_Design.pdf) | [LaTeX](S05_Conjoint_and_Product_Design.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Explain choice probabilities, substitution, and the outside option.
- Connect attribute tradeoffs to willingness to pay under stated assumptions.
- Evaluate concept screening and the allocation of human research effort.
- Distinguish predicted acceptance, monetary welfare, and justified terms of exchange.

## Related Materials

- [M4. Product Preferences, Customer Segments, and Lifetime Value](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)
- [Synthetic Consumers and Product Screening](../03_Data_and_Code/Synthetic_Consumers/README.md)
- [Human and Synthetic Evidence for Product Design](../03_Data_and_Code/Auxiliary_Data/README.md)
- [Prices, Budgets, and Justification](../03_Data_and_Code/Price_Theory_and_Justification/README.md)
- [Virtual Twins: Protocol and Recorded Model Outputs](../03_Data_and_Code/Virtual_Twins/README.md)
- [Human Calibration and Bias Restrictions](../01_Resources/31_Auxiliary_Data_and_Bias_Geometry/CALIBRATION_AND_ASSUMPTIONS.md)
- [Personalized pricing and public reassurance](../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/PERSONALIZED_PRICING_REASSURANCE.md)

[Midpoint activity: A Launch That Customers Can Decline](activities/S05.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | A Launch That Customers Can Decline |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Conjoint and Product Design

Marketing Analytics. By Nathan Yang.

## Slide 2: Compare Product Attributes

Customers trade off features, price, and the option to leave.

![Four tea-serving bundles differ in material, size, handle, and included cups; an empty space remains beside them.](assets/product_attributes.png)

**Image description:** Four tea-serving bundles differ in material, size, handle, and included cups; an empty space remains beside them.

A conjoint design varies product attributes systematically. Choice also depends on price and an outside option; the still life supplies the product analogy, while the experimental design supplies the comparison.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Subscription-Bundle Decision

- A firm can change quality, delivery, and monthly price.
- Customers must trade off feasible attribute combinations.
- The choice set includes the option to buy nothing.

A forced choice among paid plans estimates conditional preference. It supplies no direct category-participation margin when customers cannot opt out.

Source: M4, Section 4.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 4: Choice-Task Design

- Vary price independently of features where feasible.
- Use realistic combinations and clear descriptions.
- Retain respondent identity across repeated tasks.

Perfect correlation between price and quality prevents their separate interpretation. Repeated answers from one person are dependent, affecting estimation and validation.

Source: M4, Section 4.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 5: A Forced Choice Changes the Question

- A forced task asks which listed option wins.
- A purchase decision also permits abstention.
- Match the choice set to the intended market.

Removing the outside option can make every respondent appear to demand a product. Market simulation then combines estimated tradeoffs with an unsupported category-participation rule.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 6: Utility and Price

Systematic utility combines product features and price.

$$
V_{ij}=\beta_q q_j+\beta_f f_j+\beta_p p_j
$$

Utility has an arbitrary scale. Price is measured in dollars per billing period.

Coefficients describe tradeoffs within the specified design. Alternative-specific constants and preference heterogeneity can change the appropriate model.

Source: M4, Section 4.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 7: Logit Choice Probabilities

Normalize probabilities over the alternatives available to customer $i$.

$$
P_{ij}=\frac{\exp(V_{ij})}{\sum_{k\in\mathcal J_i}\exp(V_{ik})}
$$

The denominator includes the outside option and every available product.

Probabilities sum to one within each choice set. The multinomial logit model imposes proportional substitution among alternatives. That restriction requires assessment in the category.

Source: M4, Section 4.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 8: Willingness to Pay

Under linear price utility, equate a feature gain with a price increase.

$$
\operatorname{WTP}_f=-\frac{\beta_f}{\beta_p}
$$

If $\beta_f=1.2$ and $\beta_p=-0.1$ per dollar, the tradeoff is 12 dollars.

A near-zero price coefficient makes the ratio unstable. WTP is conditional on the model, design range, and respondent population. It is not a direct forecast of revenue.

Source: M4, Section 4.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 9: Two Bundles and an Outside Option

| Option | Quality | Price | Utility |
| --- | --- | --- | --- |
| A | Premium | 10 | 0.2 |
| B | Standard | 6 | -0.6 |
| Outside | None | 0 | 0 |

Synthetic inputs: quality coefficient 1.2 and price coefficient -0.1.

The outside utility is normalized to zero. Prices and coefficients determine the utilities. The example holds the potential-customer population fixed.

Source: M4, Section 4.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 10: A New Product Draws from Several Alternatives

New-product sales combine cannibalization, business stealing, and category expansion.

**Figure description:** Three sources of a new bundle’s sales enter from existing own products, rival products, and the outside option.

[Editable TikZ](figures/S05_substitution.tex)

The source of new sales determines their incremental contribution. A sale moved from a high-margin own product can reduce profit even when the launch sells well. Retain the outside option and compare the entire assortment under a common population.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 11: A Launch Redistributes Existing Sales

Synthetic logit model. New bundle C has A's modeled attributes.

**Figure description:** C obtains about 30.6% share, while category participation rises by about 11.0 percentage points. Existing bundles lose share.

[Editable TikZ](../06_Lecture_Notes/figures/M04_cannibalization.tex)

The difference between C share and incremental category demand is substitution from existing products. The logit specification makes C draw proportionally from all existing alternatives.

Source: M4, Section 4.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 12: Incremental Contribution

- Attach contribution margins to each simulated purchase.
- Compare the full product portfolio before and after launch.
- Deduct development and operating costs separately.

Under the supplied margins of 4 dollars for A and C and 3 for B, expected contribution per potential customer rises from about 2.36 to 2.86 dollars before fixed costs. These are model-based values under imposed inputs.

Source: M4, Section 4.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 13: The Launch Comparison Uses the Whole Assortment

- Hold the potential-customer population fixed.
- Compare contribution before and after the launch.
- Include displaced sales and variable costs.

New-product revenue alone omits losses on existing products. The launch comparison must aggregate the alternatives under a common horizon and cost definition before supporting an investment decision.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 14: Substitution Assumptions

- A close copy can draw mostly from its nearest competitor.
- Basic logit instead preserves relative odds among existing alternatives.
- Holdout choice tasks can reveal systematic substitution errors.

Nested and mixed logit models relax substitution patterns under additional structure. More flexible models still need suitable choice variation and validation.

Source: M4, Section 4.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 15: Validation and Market Transfer

- Hold out respondents or tasks according to the intended use.
- Check coding, price units, and probabilities.
- Relate stated preference to awareness, distribution, and availability.

A survey share is conditional on the experiment. Real demand also depends on who sees the offering and whether they can buy it. The demand forecast needs an explicit transfer assumption.

Source: M4, Section 4.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 16: mHealth Product Economics

- Food logs reveal recorded use and category histories.
- A paid-plan choice model needs additional price and preference evidence.
- Financial scenarios can state the missing inputs explicitly.

The lecture notes use an imposed paid-plan logit example separately from observed logs. Behavioral logging segments do not establish willingness to pay or paid subscription retention.

Source: M4, Section 4.11, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 17: AI-Assisted Conjoint Analysis

- Provide the choice-set identifier and the selected alternative.
- Require probabilities to sum to one within each task.
- Preserve respondent groups in validation.
- Request a portfolio comparison with explicit margins.

A code generator may accidentally normalize probabilities over the full dataset or treat repeated tasks as independent respondents. Small constructed tasks expose those errors.

Source: M4, Section 4.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 18: Synthetic Consumers in Concept Screening

- A shortlist directs the budget for human product research.
- Generated reactions can suggest benefits and objections.
- A screening claim needs evidence on new concepts and the intended customers.

The concept-screening study compares 57 personal-care concepts with 9,300 U.S. human responses (Maier et al., 2025). Semantic similarity rating maps generated text to five-category distributions using anchors manually optimized on those same surveys. For GPT-4o with image stimuli and averaged anchors, the reported 90.2% correlation attainment divides the concept-level correlation by a split-half human benchmark. Individual-rating accuracy, purchase prediction, and attribute tradeoffs require their own comparisons and a suitable response model.

Source: (Maier et al., 2025, Table 1, Appendix A.3). https://arxiv.org/abs/2510.08338v3

## Slide 19: Distribution Fit and Product Selection

Six synthetic concepts, 100 invented ratings each. Overall category shares match, while the preferred concepts differ.

**Figure description:** The left panel shows common overall shares of 0, 0, 22.5, 30, and 47.5 percent in categories 1–5. The right panel preserves concept A–F identity: reference means fall from 4.5 to 4.0, pooled means equal 4.25, reversed means rise from 4.0 to 4.5, and compressed means fall from 4.30 to 4.20. The right vertical scale is 3.9–4.6.

[Editable TikZ](../06_Lecture_Notes/figures/M04_concept_screening.tex)

Across the equally weighted synthetic concepts, every candidate matches the reference’s aggregate category distribution, yet the pooled pattern removes the differences needed for product selection. The reversed rule selects F and E instead of A and B, while the compressed pattern preserves order and shrinks rating differences. These constructions isolate distinct failures that an aggregate distribution check can miss.

Source: M4 §4.23, M5 §5.23, and M7 §7.36. ../03_Data_and_Code/Synthetic_Consumers/README.md

## Slide 20: A Screening Rule Needs a Decision Metric

| Pattern | Mean KS | Correlation | Top Two Retained |
| --- | --- | --- | --- |
| Pooled | 0.925 | Undefined | Boundary tie |
| Reversed | 0.850 | -1.000 | 0 of 2 |
| Compressed | 0.940 | 1.000 | 2 of 2 |

Imposed comparisons on the same six concepts. A high distribution score can accompany a poor shortlist.

KS similarity is one minus the maximum cumulative-probability difference, averaged equally across concepts. Pearson compares concept means. Spearman gives the same results in this construction. Constant pooled means leave correlation undefined and every concept tied. Compressed means have a mean absolute rating error of 0.12 despite preserving the top two. The three candidates were constructed using the synthetic reference to isolate these properties, so this is an analytical comparison rather than a prospective prediction test.

Source: M4 §4.23, M5 §5.23, and M7 §7.36. ../03_Data_and_Code/Synthetic_Consumers/README.md

## Slide 21: New Concepts and Human Validation

- Separate anchor development, configuration selection, and final concepts.
- Freeze the complete measurement procedure before final human outcomes.
- Sample rejected concepts to reveal missed opportunities.

The complete procedure includes prompts, model version, generation settings, embedding, anchors, aggregation, and shortlist rule. Final concepts and human outcomes remain outside those choices. Human tests confined to the selected concepts cannot reveal promising exclusions. Known sampling probabilities for rejected concepts support population comparisons with appropriate uncertainty. Observed purchases and stated intent remain separate outcomes.

Source: M4 §4.23, M5 §5.23, and M7 §7.36. ../03_Data_and_Code/Synthetic_Consumers/README.md

## Slide 22: A Launch That Customers Can Decline

- A subscription firm uses a conjoint model to evaluate a premium bundle. The proposed survey forces a choice between its own bundles and the business case counts all premium sales as new sales.
- Would you launch the bundle after accounting for substitution and the option to decline?
- Discuss in a small group and give one reason for your initial judgment.

A subscription firm uses a conjoint model to evaluate a premium bundle. The proposed survey forces a choice between its own bundles and the business case counts all premium sales as new sales.

Source: [Midpoint activity](activities/S05.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 23: Evidence for the Comparison

- The market contains rival products and a no-purchase option.
- Some premium buyers would otherwise buy an existing bundle.
- Features can change variable cost as well as demand.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S05.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 24: A Defensible Group Response

- Redesign the choice task around the market alternatives.
- Specify the contribution comparison for the full assortment.
- Identify the evidence needed before launching.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S05.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 25: The Strongest Challenge

- Could the new bundle sell well while reducing total contribution?
- Does acceptance show that the targeting procedure is justified?
- What customer objection would change the design?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S05.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 26: Reasons for the Revised Decision

- Retain relevant alternatives and category participation.
- Include displaced contribution and incremental cost.
- Evaluate the procedure’s authority and customer consequences.

A launch effect depends on where sales come from. Human validation should address the proposed alternatives, price presentation, and target population. A profitable offer remains subject to a separate argument about the procedure used to induce acceptance.

Source: [Midpoint activity](activities/S05.md). [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 27: The Option to Leave

The option to decline is part of the choice set.

![A customer can enter a tea market or take an unobstructed path home.](assets/choice_exit.png)

**Image description:** A customer can enter a tea market or take an unobstructed path home.

An outside option is both a demand alternative and part of a feasible choice. Its quality matters when interpreting willingness to pay.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Feature and Price Comparisons

Product-rating research: compare a primary source with a cheaper auxiliary source in a synthetic example.

Invented means. Auxiliary bias includes an overall shift and a price effect.

**Figure description:** At low price, primary means rise from 3.1 to 3.9 and auxiliary means from 3.3 to 4.1 when the feature changes from standard to premium. With the feature standard, raising price reduces the primary mean from 3.1 to 2.1 and raises the auxiliary mean from 3.3 to 3.5. Both panels use the same rating scale; navy circles denote primary and orange squares auxiliary means.

[Editable TikZ](../06_Lecture_Notes/figures/M04_auxiliary_contrasts.tex)

Feature and price are each coded -1 and +1. The imposed primary coefficients are (3, 0.4, -0.5), and auxiliary bias adds 0.8 + 0.6 times price. Both sources preserve the 0.8-point feature contrast, while their price contrasts have opposite signs. No human or model responses were collected. The Gaussian model treats the response as a continuous rating score.

Source: (Jasin et al., 2026). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7734298

## Slide 29: Research Accuracy and Source Allocation

Source precision is response count divided by known noise variance:

$$
\begin{gathered}t=\frac{N_P}{\sigma_P^2},\qquad s=\frac{N_A}{\sigma_A^2}\\[0.35em]\operatorname{MSE}(\widehat\beta)=\frac{2}{t}+\frac{1}{t+s}\end{gathered}
$$

Primary precision $t$ identifies intercept and price. Both sources inform the feature through $t+s$.

Here t = N_P / sigma_P squared and s = N_A / sigma_A squared. The loss sums squared errors across the three primary coefficients with the fixed -1/+1 coding. Auxiliary bias is restricted to intercept and price. Known bias features, linear means, and independent Gaussian errors support the calculation. Full derivation and Python are in M4 Section 4.24.

Source: (Jasin et al., 2026). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7734298

## Slide 30: The Cost of Informative Responses

The saving depends on source costs, noise, and which response features bias can imitate.

**Figure description:** In the invented four-profile design, the orange curve approaches 33.33 percent asymptotic savings as the information-cost ratio approaches zero and reaches zero at one third. The navy dashed line stays at zero when bias includes every response feature. The open zero-cost endpoint is a limit.

[Editable TikZ](../06_Lecture_Notes/figures/M04_auxiliary_value.tex)

The information-cost ratio is auxiliary cost times auxiliary variance divided by primary cost times primary variance. The criterion is worst-case MSE for the full three-coefficient primary vector. The one-third limit is specific to this design and loss. It is not a general rule that cost savings equal the share of unconfounded coefficients.

Source: (Jasin et al., 2026). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7734298

## Slide 31: Accuracy and Research Cost

| Design | Primary | Auxiliary | Cost | MSE |
| --- | --- | --- | --- | --- |
| Primary Only | 300 | 0 | 300.00 | 0.010000 |
| Mixed Sources | 216 | 1,296 | 228.96 | 0.009921 |

Invented costs: 1 and 0.01. The 23.68% saving assumes zero auxiliary feature bias.

With both source variances set to one, the mixed allocation places 54 primary and 324 auxiliary observations at each profile. The asymptotic calculation saves 24.29 percent; rounding each source-profile count upward yields the feasible allocation in the table, which need not be the exact integer optimum. A complete budget also includes setup, human validation, and monitoring costs. Reproduce the allocation with allocate_responses.py in the Auxiliary_Data example. The identifying exclusion is consequential. More synthetic responses cannot test it by themselves. The separate M7 Section 7.37.4 comparison spends 300 units on human-only, pooled, or corrected mean estimation. At correlation 0.1 its independent-pilot correction has MSE 0.003844 versus 0.003333 for human-only estimation; at correlation 0.8 it has MSE 0.001899. These are exact invented moments for a different estimand, with the pilot explicitly charged.

Source: (Jasin et al., 2026). https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7734298

## Slide 32: Customer Alternatives and AI Pricing

- Customer value depends on the offered outcome and implementation effort.
- Better tools can make internal analysis a stronger alternative.
- Lower seller costs and lower willingness to pay can occur together.

Under a quasilinear comparison, the buyer price ceiling is delivered value minus buyer burden and outside-option utility. Use a common customer and horizon. Product design can reduce integration and verification effort, while competitive improvements raise the value of the alternative. The conditional numerical comparison appears in Session 14 and M8 §8.17.

Source: Marketing Analytics Lecture Notes, M4 §4.16.

## Slide 33: Information and the Pricing Objective

Two synthetic restaurants: expected demand intercept $\widehat a$, cost $c=2$, substitution $\delta=0.5$.

$$
p^N=\frac{(1-\delta)\widehat a+c}{2-\delta}\qquad p^J=\frac{\widehat a+c}{2}
$$

Independent owners maximize their own profits. Joint pricing maximizes their combined profit.

Demand has two equally likely states with intercepts 10 and 14, and a common signal identifies the state correctly with probability r. Each independent firm chooses its price in dollars per meal equivalent while treating its rival’s price as fixed. A joint profit objective instead includes the rival’s profit, changing the price-setting incentive even when preferences, costs, and information remain fixed. M4 derives the interior solutions and supplies the complete program and quantity-corner checks.

Source: Original synthetic model. M4 Section 4.26. ../03_Data_and_Code/Pricing_Competition/README.md

## Slide 34: Profits and Consumer Surplus

Synthetic market; dollars per market-day. Costs and preferences stay fixed.

**Figure description:** Four bars stack total firm profit and consumer surplus for independent and joint pricing at signal accuracies 0.5 and 1. Bar height equals total welfare in the specified two-restaurant economy.

[Editable TikZ](../06_Lecture_Notes/figures/M04_pricing_welfare.tex)

Within independent pricing, perfect information raises profit from 29.63 to 30.81 and reduces consumer surplus from 32.30 to 30.81. Mean posted price stays 5.33, while quantity-weighted paid price rises to 5.47. At accuracy 0.5, joint pricing raises profit to 33.33 and reduces consumer surplus to 19.33. These are different changes in an original model. No observed Wendy's outcome or legal conclusion is estimated.

Source: Original synthetic model. M4 Section 4.26. ../03_Data_and_Code/Pricing_Competition/README.md

## Slide 35: Price Presentation and Customer Understanding

- A base price and a mandatory fee determine the total paid.
- A stated-choice task can reveal different responses to equivalent totals.
- The feasible pricing design depends on the applicable rule and industry.

The FTC's fee rule addresses live-event tickets and short-term lodging. Its scope should remain explicit. A response difference to fee framing does not itself authorize a particular presentation.

Source: FTC Rule on Unfair or Deceptive Fees FAQ. https://www.ftc.gov/business-guidance/resources/rule-unfair-or-deceptive-fees-frequently-asked-questions

## Slide 36: Demand, Value, and Permission

A fitted purchase probability does not supply every premise of a welfare claim.

**Figure description:** Three comparisons attach choice, value, and permission to their distinct supporting premises.

[Editable TikZ](figures/S05_values.tex)

Willingness to pay incorporates purchasing power and available alternatives. A demand fit can inform response while leaving monetary welfare and permissible targeting unresolved. Identify the additional value and authority premises at the point where the recommendation uses them.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 37: The Same Ranking Leaves Welfare Unresolved

Product choice: identical purchase probabilities and preference rankings can support different monetary valuations.

Same purchases and ranking: USD 4.80 gain or USD 4.90 loss per customer.

**Figure description:** Left: cumulative alternative-minus-baseline purchase changes of +5, −5, −5, and 0 percentage points across four rank cutoffs. Right: gains under value systems (100,2,1,0) and (100,99,98,0).

[Editable TikZ](../06_Lecture_Notes/figures/M04_ordinal_welfare.tex)

Synthetic one-product purchases have baseline probabilities (.40,.30,.20,.10) and alternative probabilities (.45,.20,.20,.15). Values are dollars per purchased product. The best and worst values and strict ranking agree across scenarios. Other burdens and prices are common; incremental procedure cost is zero. Expected values change from 40.80 to 45.60 in the first scenario and from 89.30 to 84.40 in the second. Independent checks and complete Python are in M4 §4.29.

Source: M4 §4.29. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 38: The Valuation Premise

- More top-ranked purchases can coexist with more bottom-ranked purchases.
- Cardinal value gaps determine the balance.
- Check every cumulative rank cutoff.
- Justify procedure costs and customer permission separately.

If every cumulative change is nonnegative, consumption value weakly rises for every ordered value system. The example has mixed signs. Precise purchase measurement does not determine the value gaps. The comparison changes a welfare premise, while the previous demand-completion example changes an unobserved demand curve. Both remain conditional model exercises. Choosing a practice adds reasons about authorization and burdens.

Source: M4 §4.29. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md

## Slide 39: Heterogeneous Demand and the Pricing Interpretation

- Limited alternatives can produce accurately predicted price insensitivity.
- Flexible fit leaves preference, dependence, and market power to be distinguished.
- Compare outside options, costs, instruments, priors, and conduct assumptions.

Integrating individual choice probabilities constructs aggregate demand under a specified distribution and model. It does not turn response into a justification for charging more. A normal random-coefficient model retains restrictions; Bayesian precision can depend on priors when parameters are partially identified. Compare the identified set with conditional posterior conclusions and test plausible departures from exclusion restrictions (Jiang et al., 2009; Moon and Schorfheide, 2012; Conley et al., 2012). M4 §4.30.

Source: ../01_Resources/47_Evidence_Standards_and_Error_Costs/README.md

## Slide 40: Integration Has No General Markup Direction

For an interior single-product profit maximum with differentiable demand and constant marginal cost:

$$
\frac{p-c}{p}=\frac{1}{|\varepsilon|}
$$

Lower absolute price elasticity implies a larger markup under these conditions.

Here p is price, c is constant marginal cost, and epsilon is the own-price elasticity at the optimum. Differentiating (p-c)q(p) gives q+(p-c)q′=0. Multiproduct substitution and ownership require different equations. Flexible heterogeneity has no inherent tendency to lower the inferred markup. Identification can distinguish competing conduct models and support enforcement under stated restrictions (Berry and Haile, 2014). Assess the specification and its use rather than attributing a direction to integration itself.

Source: ../01_Resources/47_Evidence_Standards_and_Error_Costs/README.md

## Slide 41: A Reservation Price Includes Purchasing Power

- Synthetic budgets: USD 100 and USD 1,000; identical service increment.
- Reservation payments: USD 18.13 and USD 181.27.
- Exchanging budgets reverses the ranking.

The one-period example uses u(m,x)=log(m)+0.2x, where x indicates service access and m is remaining money. Indifference gives w=b(1-exp(-0.2)). The same functional form and service increment are held fixed while budgets change. The comparison isolates purchasing power, with no measured claim about equal need or moral worth. Full Python and checks are in M9 §9.77; M4 §4.32 connects the result to product decisions.

Source: ../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/README.md

## Slide 42: Which Principle Gives the Higher Bid Priority?

- Explain cost recovery, scarce capacity, and the outside option.
- Include excluded people and feasible allocation alternatives.
- Defend the distributive premise behind the recommendation.

Monetary valuation combines willingness and ability to pay (Dworkin, 1980, pp. 191–197). A demand estimate may be useful even when the resulting allocation raises an ethical objection. A price mechanism can also support supply or reduce arbitrary rationing. Compare actual alternatives and justify the principle through affected persons’ reasons (Scanlon, 1998). M4 §4.32 and M9 §§9.77, 9.82.

Source: ../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/README.md

## Slide 43: A High Willingness to Pay Has Several Sources

- Resources and alternatives affect willingness to pay.
- Urgency can make a constrained customer less price-sensitive.
- A claim about poorer households needs evidence about their circumstances.

Interpreting willingness to pay as a sufficient moral reason to charge more requires an additional premise. A customer under necessity may have a strong reason to object even when the price is accurately predicted to be accepted. A majority receiving lower offers does not establish a benefit to poorer households. The public-reassurance case separates estimated willingness to pay, personal circumstances, and reasons for priority. Ask what evidence would establish the distributional interpretation. M4 §4.32.1 and M9 §9.92.6.

Source: Marketing Analytics Lecture Notes. [M4 lecture notes](../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md)

## Slide 44: A Virtual Customer Has a Selected History

- Earlier purchases can coexist with a later decision to stop spending.
- Change the retained goal and compare the recommendation.
- Validate predictions with people; establish authorization separately.

A fictional customer has previously decided to avoid recurring payments. A firm can retain that goal or remove it from the representation. The local experiment tests whether the supplied record affects choices. An accurate purchase forecast still requires a further premise before the firm may act for the person.

Source: (Yoshizawa and Kanai, 2026). Original course experiment: [Virtual Twins](../03_Data_and_Code/Virtual_Twins/README.md). [M7 §§7.36.3–7.36.5](../06_Lecture_Notes/modules/M07_Prediction_and_Machine_Learning.md).

## Slide 45: Product-Design Discussion

- How much of C's demand comes from existing products?
- Which design change would identify the price tradeoff?
- What evidence could change the launch recommendation?

The recommendation depends on substitution, incremental contribution, and costs. An appealing new-product share can coexist with little category expansion.

Source: M4, Section 4.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M04_Conjoint_Segmentation_and_CLV.md
