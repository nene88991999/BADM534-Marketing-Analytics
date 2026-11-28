# Published Tables, Failed Premises, and Electricity Reassurance

## Source and Scope

The reviewed source is the 42-page October 12, 2026 SSRN version of *The Cost of Intelligence* (Rana et al., 2026), preserved in [collection 41](../41_Statistical_Claims_and_Decisions/PAPER_COMPANION.md). Its main residential sample has 627 utility-quarter observations from 41 treated utilities in 2020–2025. The outcome is utility-average residential revenue per MWh. The observations are not utility-years or household bills.

The [transcription](../../03_Data_and_Code/Statistical_Forensics/data/reported_coefficients.csv) covers every nonblank slope/SE pair in Tables 1–7. Checks below use reported summaries. They neither reproduce the synthetic controls nor establish fabrication. The source's preferred overall residential estimate is positive, and its prose expressly recognizes residential spillovers. The invalidated object is a specified statement or inference, not every empirical result in the paper.

## Findings from the Published Record

| Source Anchor | Check and Finding | Consequence |
|---|---|---|
| Tables 1–7 | All 48 star categories are compatible with a normal reference after allowing reported rounding. | These entries supply no demonstrated star-reporting error under that reference. |
| Table 2, column 4 | The printed 0.261/0.158 gives normal p≈0.0986; all rounding-compatible Student t values with 40 degrees of freedom give p>0.10. | The reference distribution needs clarification. A clustered SE alone does not establish which test was used. |
| p. 26, Table 4 discussion | Reported Wald p=0.101 implies a conservative rounding envelope [0.1005, 0.1015]. | The description of marginal significance is inconsistent with the displayed p<0.10 convention. This does not prove equal effects. |
| p. 25 versus Table 2, column 4 | The earlier-window coefficient is described as 0.28; Table 2 reports 0.261. Their rounding envelopes do not overlap. | This is a numerical reporting discrepancy requiring correction or identification of a different specification. |
| p. 24 versus Table 2, column 3 | The prose describes residential estimates as positive; column 3 is −0.060. | The sentence overgeneralizes across specifications. The preferred estimate remains positive. |
| Table 5 and p. 28 | The fully interacted printed sums are −0.002 and −0.235. Rounding permits the prose's −0.002 and −0.23. | These combinations are compatible. Missing covariances prevent independently reconstructing their SEs. |
| Table A.4; pp. 3, 24 | 166.85−123.59=43.26; the reference estimated increment is 1.749; its share is 4.04%. | The 95.96% remainder has no identified allocation to inflation, fuel, or modernization from this subtraction. |
| Tables 6 and 7 | Cost uses 22 utilities/377 observations; sales uses 42/648 for 2020–2025. The cost outcome is already divided by sales. | Comparing these regressions does not isolate infrastructure from electricity-procurement costs. |

The rounding results hold for conventional nearest rounding, with both tie endpoints included conservatively. A different source version, test convention, or undocumented specification could explain a discrepancy; it must be supplied before it can repair the published argument.

## A Subgroup Null Does Not Establish an Absence of Costs

Table 4, column 4 reports a four-owner slope of 0.158 with SE 0.160, in dollars per MWh per exposure percentage point. The normal 95% interval is approximately [−0.156, 0.472]. Rounding expands the outer envelope only slightly, to approximately [−0.157, 0.473]. The interval includes positive price effects. A conclusion of no economically important increase would require an economically justified threshold and an analysis that excludes increases exceeding it. Zero-null nonrejection supplies neither.

The other-owner coefficient is 1.042 with SE 0.477. Their printed difference is 0.884. With the marginal SEs held fixed, covariance feasibility alone allows the difference SE to range from 0.317 to 0.637; corresponding normal p-values range from about 0.0053 to 0.1652. These are mathematical bounds over possible correlations, not alternative estimates of the actual covariance. They explain why separate stars cannot establish the contrast. The paper's directly reported p=0.101 resolves its stated test more directly than any invented covariance would (Gelman and Stern, 2006).

## An Insignificant Sales Effect Does Not Identify a Cost Channel

Table 7, column 1 reports 291 with SE 493 quarterly MWh per added MW. The normal 95% interval is approximately [−675, 1257]. Substantial additional sales remain compatible with this calculation. The paragraph on p. 31 uses sales insignificance to favor a structural infrastructure interpretation, then acknowledges imprecision and the possibility of additional consumption. That acknowledgment leaves the mechanism unresolved; it does not supply the missing exclusion.

Let C denote total cost and Q total sales for the same utility and period. The cost-per-MWh outcome is C/Q. A rise in that ratio can reflect its numerator, denominator, or both. Jointly interpreting cost and sales therefore requires consistent units, overlapping observations, timing, and a decomposition supported by the institutional model. The published table comparison does not provide those conditions. Evidence consistent with investment costs remains useful for further inquiry, while an identified allocation between channels remains unsupported.

## The HBS Extension and Its Ontological Premises

The HBS article dated November 12, 2026 presents the four-owner subgroup as having produced no consumer electricity cost increase. It also reports a positive overall residential increment and discusses future price uncertainty [(Kost, 2026)](https://www.library.hbs.edu/working-knowledge/blaming-data-centers-for-higher-electric-bills-its-not-that-simple). The historical subgroup assurance exceeds Table 4. Later qualifications about future prices do not repair that inference.

The extension also changes the object of assessment. A utility price aggregates revenue and electricity use across customers. Household expenditure depends on individual consumption, tariffs, fixed charges, and timing; affordability adds resources and competing needs. Two synthetic populations can each generate total revenue of 204 dollars and total consumption of 2 MWh. Bills of 102 and 102 dollars in one population and 150 and 54 dollars in another produce the same average price. Relative to a 100-dollar baseline bill, the largest burden is 2 dollars in one and 50 in the other. The aggregate statistic cannot decide between them.

The ontological criticism is therefore specific: the reassurance requires a representation of household burdens that the reported object does not contain. This does not place electricity bills beyond possible empirical knowledge. It identifies omitted distinctions needed for the claim being promoted. Table 2's positive overall estimate should remain visible because removing it would misrepresent the study in the opposite direction.

## Responsibility for Public Reassurance

A possible harm mechanism is that an institutionally authoritative assurance reduces attention to unresolved cost allocation, weakens demands for guarantees or disclosure, and leaves residents with fewer opportunities to challenge obligations. The numerical and logical gaps are demonstrated here. Changed beliefs, approval decisions, and actual losses from this article have not been established. Evidence for those links would include dated citations in hearings, policy documents, decisions, and stakeholder testimony.

The moral assessment can nevertheless evaluate the communication practice. An affected household has a reason to object when an institution represents an unresolved burden as absent. A feasible alternative is to report the positive overall result, the uncertain developer comparison, and the measured outcome accurately. Timely communication and public understanding are legitimate interests, but they do not require categorical reassurance. Applied contractualist reasoning supports correction when the more accurate alternative preserves those benefits while reducing the risk of misleading affected people (Scanlon, 1998, chapter 5). Inductive risk explains why the consequences of erroneous reassurance belong in this assessment (Douglas, 2000).

Studies of academic health communication associate exaggerated institutional statements with exaggerated news (Sumner et al., 2014; Bratton et al., 2019). Their setting differs from electricity policy, and they establish no HBS-specific causal effect. The appropriate conclusion is a duty to scrutinize and correct an unsupported public assurance, with downstream harm retained as a mechanism requiring its own evidence.

## A Supported Replacement

The study reports positive average residential price effects in its preferred specification. The four-owner estimate is imprecise and leaves positive effects unresolved. Its developer comparison does not meet the stated 10% cutoff. These utility-average results do not establish an absence of household burdens or identify the causes of the remaining observed price increase.
