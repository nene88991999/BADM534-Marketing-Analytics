# What Additional Complexity Explains

## The Decision and the Object of Inquiry

A useful addition to an analysis changes what can be learned about a stated decision. In the electricity case, the decision concerns investigating obligations that may reach residents. In the pricing case, it concerns investigating burdens that an aggregate or pooled estimate may conceal. Both require specifying the affected people, period, outcome, and available response before evaluating the statistical method.

| Question | Electricity Costs | Pricing and Heterogeneity |
| --- | --- | --- |
| What is observed? | Utility-level revenues, sales, rates, or disclosures, according to the source | Purchases, prices, account characteristics, or estimated responses |
| What is the substantive concern? | A resident’s charges, exposure to future obligations, or affordability | A consumer’s burden from prices, targeting, or restricted alternatives |
| Which inferential step needs support? | Connecting a measured average price to household obligations and welfare | Connecting fitted variation to preferences, constraints, and group-specific harm |
| Which additional record could clarify it? | A cost-allocation order, tariff, minimum-payment contract, or bill | An available-alternative record, randomized price variation, account-level burden, or sensitivity calculation |
| What could weaken the concern? | An enforceable arrangement covering the relevant costs without residential exposure | Evidence that the relevant consumers retain affordable alternatives and that the proposed protection rule does not miss their burden |
| What conclusion follows before the missing link is resolved? | A specified mechanism may justify targeted inquiry | A specified estimation-and-decision mechanism may justify targeted inquiry |

Measurement requires an argument connecting the indicator to the substantive concept (Cronbach and Meehl, 1955; Adcock and Collier, 2001). The distinction remains consequential even if computation is exact. A highly precise estimate of the wrong outcome leaves the decision-relevant question open.

## Four Different Operations in Heterogeneity Analysis

| Operation | Analytical Purpose | Consumer-Harm Question |
| --- | --- | --- |
| Add observed controls | Address a specified source of confounding, improve precision, or estimate a conditional comparison | Does conditioning remove part of the harm mechanism, induce selection, or change the population and estimand? |
| Make a heterogeneity distribution more flexible | Represent variation that a restrictive distribution misses | Which observations distinguish taste variation from constraints, information, or exposure to targeting? |
| Partially pool group estimates | Share information and reduce estimation error for noisy groups | Does shrinkage toward a low mean suppress flags for a small group under the chosen protection rule? |
| Integrate over latent quantities | Average quantities under a specified distribution or posterior | Which assumptions govern the averaging, which groups determine the result, and which burdens disappear in an aggregate summary? |

The saved aggregate-demand working paper uses Gaussian random coefficients and demand shocks (Jiang et al., 2007). The course’s normal hierarchical example examines a different, explicitly documented conditional operation (Rossi, 2025). Neither should be described as an unrestricted procedure that can absorb every observation. The criticism should identify the actual specification and the inference that exceeds it.

### A Conditional Pooling Calculation

To isolate the influence of pooling, let an observed group estimate be $y_j$ with sampling variance $s_j^2$. Let its underlying effect have a normal prior with mean $\mu$ and variance $\tau^2$. With those quantities fixed, its posterior mean is

$$m_j=w_jy_j+(1-w_j)\mu,\qquad w_j=\frac{\tau^2}{\tau^2+s_j^2}.$$

The weight on the group’s own estimate rises with prior dispersion and falls with sampling noise. When the group estimate is positive and the common mean is low, pooling reduces the estimated burden. Whether this reduces detection depends on the interval and decision rule as well as the mean. The [source-to-equation crosswalk](../../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/METHOD_CROSSWALK.md) gives the exact conditional specialization of the package implementation. The [worked example](../../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/README.md) reports the constructed comparison, including the role of calibration and its synthetic population.

A small harmed group can therefore receive less attention even when an average error criterion improves. This establishes a possible conflict between the estimation criterion and the protection decision. Its scope is the specified population, prior, and rule. Full hierarchical sampling updates additional quantities and can produce different uncertainty. Increased heterogeneity dispersion also reduces pooling in this calculation.

## What Makes a Criticism Explanatory

An objection should identify a premise, specify why it matters, and describe an observation that could challenge it. This discipline applies equally to statistical and philosophical arguments. Unspecified additions can obstruct explanation (Healy, 2017). Concepts with uncertain referents can also accommodate incompatible interpretations too easily (Ermakoff, 2017).

For electricity, the premise might be that the selected price measure represents the household burden discussed publicly. The consequential missing relationship is cost allocation and recovery over the relevant horizon. A tariff or order can clarify that relationship. For pricing, the premise might be that fitted choice variation supports a benign account of different prices. The missing relationship concerns available alternatives, targeting, and the interpretation of consumer choice. Independent variation or institutional records can discriminate between accounts.

Careful description contributes evidence before every causal parameter is settled (Besbris and Khan, 2017). In the [utility-call case](../../06_Lecture_Notes/cases/Utility_Calls_and_Household_Costs.md), statements are coded by their evidentiary role and linked to their original context. Cost-recovery language can justify tracing a mechanism; realized household pass-through requires corroboration. This discipline also preserves evidence of offsets or protections that weakens the proposed mechanism.

## A Scanlonian Comparison

Consider a principle under which a technically elaborate model is sufficient to dismiss a complaint whenever its preferred estimate fails to cross a conventional threshold. A resident facing an essential-service charge or a consumer facing restricted alternatives can object that this principle makes protection depend on evidence they do not control. The analyst must also consider the personal burdens that an erroneous investigation or intervention would impose. Reasonable rejection concerns these reasons and the available alternatives; technical skill alone cannot settle the principle (Scanlon, 1998).

A defensible response can begin with a proportionate request for information. State the suspected mechanism, the affected people, the evidence sought, and the conditions for closing or extending the inquiry. A factual conclusion should track the evidence obtained. The [uncertainty readings](READINGS.md#uncertainty-and-reasons-for-action) distinguish the consequences of error from evidence about truth (Douglas, 2000; Manski, 2021).
