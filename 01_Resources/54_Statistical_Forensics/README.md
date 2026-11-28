# Statistical Forensics and Public Claims

A published table can constrain the conclusions that a reader is entitled to draw. Arithmetic identities, feasible moments, reported uncertainty, and sample definitions can expose a contradiction without access to the original observations. Each conclusion must identify what failed: a reported number, an inferential premise, a measurement claim, or a proposed action.

The [23-source catalog](catalog.json) groups reporting consistency, feasible statistics, anomaly detection, and public communication. Two unchanged CC BY 4.0 PDFs accompany original annotations. This is a targeted review of methods relevant to published numerical tables, checked on November 28, 2026, rather than an exhaustive census of data forensics. Image forensics, malware analysis, and financial transaction investigations are outside this scope.

## Reading Routes

| Question | Readings | What the Method Establishes |
|---|---|---|
| Does a p-value agree with its statistic? | F01–F03; F17 | Conditional numerical consistency after checking rounding, tails, degrees of freedom, and adjustments |
| Could any stated sample produce these moments? | F04–F08 | Feasibility under specified support, weighting, sample size, and rounding rules |
| Are patterns unusually regular or repeated? | F09–F16 | A diagnostic under an explicit generating model, followed by investigation |
| Does a public claim preserve the evidence? | F18–F23 | The relation between source, interpretation, institutional communication, and responsibility |

Begin with the [case assessment](CASE_ASSESSMENT.md), then select a method whose conditions match the reported quantity. The original [Python example](../../03_Data_and_Code/Statistical_Forensics/README.md) screens all 48 slope/SE entries in Tables 1–7 and preserves both compatible and incompatible cases. The [optional exercise](../../07_Labs/Statistical_Forensics/README.md) requires a correction proportional to the finding.

## Reporting Consistency

Recompute a p-value only after identifying its test family and reference distribution. A clustered SE does not by itself specify the degrees of freedom used for the test. A multiple-testing adjustment, one-sided hypothesis, or corrected denominator can also explain disagreement with a simple reconstruction. Automated extraction can miss table entries and malformed text. Manual checking remains necessary for a consequential allegation (Nuijten et al., 2016; Schmidt, 2017).

Comparing stars across two coefficients leaves the uncertainty of their difference unresolved. The contrast variance includes their covariance. The paper's direct Wald p-value is therefore more relevant to a developer comparison than the two separate tests against zero (Gelman and Stern, 2006).

## Feasibility of Reported Statistics

An unweighted mean of integer responses must be an integer sum divided by the sample size. Its rounding interval must contain such a value. Joint constraints on the mean and sample SD also involve integer squared sums and parity. Known lower and upper response bounds add further restrictions (Brown and Heathers, 2017; Anaya, 2016; Allard, 2018). Weighted means, missing items, transformed responses, and different denominators change the feasible set.

Reconstruction methods produce samples compatible with summaries (Heathers et al., 2018). Several different samples may fit the same moments. A failed heuristic search does not prove impossibility; an exhaustive bounded enumeration or mathematical infeasibility proof can. The course's small integer examples use exhaustive enumeration. Revenue-per-MWh outcomes and regression coefficients lack the integer-response conditions for GRIM.

## Distributional Anomalies and Their Limits

Unexpectedly similar dispersions, duplicated patterns, or implausible recruitment can motivate scrutiny (Simonsohn, 2013; Bolland et al., 2016). Baseline comparisons require the actual assignment process; dependent variables and stratified or blocked randomization change the null distribution (Carlisle, 2017; Mascha et al., 2017). Synthetic-control fit is deliberately optimized, so unusually close pre-treatment fit is not a randomization anomaly.

Digit tests require a justified distribution of digits for the particular observations. A table mixing coefficients, standard errors, counts, and percentages supplies no common Benford null. Numeric range alone is an unreliable rule for eligibility (Diekmann, 2007; Hill, 2020). Detection methods also need validation against genuine data and realistic alternatives (Hartgerink et al., 2019). A passing screen does not certify the study, and a flagged pattern does not identify an actor or establish intent.

## From Table Scrutiny to Public Responsibility

Academic publicity can carry exaggeration into news. Observational studies of health communication document an association between overstated institutional statements and subsequent coverage (Sumner et al., 2014; Bratton et al., 2019). They motivate scrutiny of the HBS article's own wording; they do not establish its downstream influence.

The philosophical issue concerns the object and authority of reassurance. Utility-average revenue per MWh leaves household incidence, affordability, and future liabilities unresolved. Converting that result into an assurance to residents adds premises for which the table supplies no warrant. Inductive risk concerns the consequences of such inferential errors (Douglas, 2000). Contractualist reasoning asks whether affected people could reasonably reject a communication principle when a feasible, more accurate statement preserves the research contribution (Scanlon, 1998).

## Source Access and Reuse

Full-text downloads of the GRIMMER and SPRITE preprints and the communication replication were blocked by their hosts during this review. Author explanations, indexed records, and abstracts are identified separately in the catalog. No access controls were bypassed. Third-party software was inspected through documentation and was not executed. Existing related collections cover [research integrity](../52_Research_Integrity_and_Replication/README.md), [harm bounds](../51_Modern_Power_and_Harm_Bounds/README.md), and [data, truth, and norms](../45_Data_Truth_and_Norms/README.md).
