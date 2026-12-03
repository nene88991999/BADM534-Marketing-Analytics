# Statistical Claims and Marketing Decisions

A decision requires an effect, uncertainty, an economically meaningful comparison, and an account of affected people. These resources connect p-values, power, equivalence, and public claims to that decision.

## Sources and Course Uses

- [(Lakens, 2022, Chapter 1)](https://lakens.github.io/statistical_inferences/01-pvalue.html): definitions and interpretation of p-values. M3 §3.19 uses original store simulations; M6 §6.32 separates detection from campaign profit.
- [(Lakens, 2022, Chapter 9)](https://lakens.github.io/statistical_inferences/09-equivalencetest.html): interval hypotheses and equivalence. M9 §9.25 uses hypothetical cancellation-time summaries with full Python.
- [(Rana et al., 2026)](RanaKapsNetessine_WorkingPaper2026.pdf), *The Cost of Intelligence: Impacts of AI Data Centers on US Electricity Prices*: recurring case in M2 §2.28, M3 §3.19, M6 §6.33, M8 §8.31, and M9 §9.26. Read the [paper companion](PAPER_COMPANION.md) and [claim assessment](CLAIM_ASSESSMENT.md).
- [(Kost, 2026)](https://www.library.hbs.edu/working-knowledge/blaming-data-centers-for-higher-electric-bills-its-not-that-simple): HBS public interpretation, used as an example of overstatement assessed against Table 4. The [communication guide](PUBLIC_COMMUNICATION_AND_PUBLICATION.md) provides two further readings and a premise-by-premise comparison.
- [(Thomasson, 2025)](https://doi.org/10.1093/9780197787830.003.0011) and [Norms and Necessity](https://academic.oup.com/book/33564): concepts, rules, and their functions. Contemporary applications distinguish measurements, household burdens, and authority.
- [(Kant, 1785)](https://www.gutenberg.org/files/5682/5682-h/5682-h.htm): universal law and humanity formulations; the course's public-reassurance application is an analytical argument.

The [programs](../../03_Data_and_Code/Statistical_Inference/README.md) reproduce the numerical examples used in Sessions 4, 9, and 14, and the [optional ungraded lab](../../07_Labs/Statistical_Inference/README.md) extends those comparisons. The [source review](SOURCE_REVIEW.md) records each reading’s version, access, rights, and reading scope.

## Logical Arguments and Inverse Power

The [argument record](ARGUMENT_ASSESSMENT.md) connects the paper's claims to missing premises, counterexamples, and narrower supported conclusions. M9 §9.27 develops validity, soundness, quantifiers, extrapolation, and authority. M6 §6.34 implements [the inverse-power approach (Andrews, 1989)](https://doi.org/10.2307/1913623), with scalar thresholds and a synthetic joint-test example. Complete Python, aggregate outputs, and two editable TikZ figures accompany the notes.

The main electricity comparison asks whether the test could detect a consequential increase before interpreting nonrejection as reassurance. At the pooled reference exposure, a true $2/MWh increase produces nonrejection in 52.8% of repetitions under the fixed Gaussian approximation. The four-developer slope has separate 50% and 80% detection thresholds of 0.314 and 0.448 dollars/MWh per exposure point. M8 §8.31.1 applies those information limits to the categorical HBS claim. M6 §6.46.4 connects the same question to controls and pooling in pricing investigations, distinguishing lost precision, a changed estimand, and subgroup shrinkage. Adjustment can change precision in either direction [(Freedman, 2008)](https://stat-www.berkeley.edu/~census/neyregr.pdf); its causal role must be justified before interpreting the result (Cinelli et al., 2024).

## Institutional Exposure and Household Bills

The [institutional assessment](INSTITUTIONAL_ASSESSMENT.md) connects the project pipeline to treatment timing, donor eligibility, cost recovery, and the distinction between average prices and household expenditure. M6 §6.35 supplies complete synthetic Python examples and an editable diagram; M2 §2.28.1 and M9 §9.27.6 develop measurement and the missing-premise argument.

## Public Claims and Affected People

[Public Communication and Publication](PUBLIC_COMMUNICATION_AND_PUBLICATION.md) connects the HBS overstatement, statistical insignificance, pricing communication, and the decision to revise or publish a claim. M8 §8.31.1 and the optional lab distinguish nonrejection from a justified conclusion about harm. [Stakeholders and Reasons](../15_Marketing_Dialectics/07_Stakeholders_and_Reasons/README.md) supplies the philosophical reading guide.

## Measurement Validity and Ontological Scope

[M9 §9.42.4](../../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md) maps the paper’s recorded objects to the broader claims that need validation. It separates realized revenue per MWh from bills and affordability, operating capacity from financial exposure, developer identity from business model, and an average from household incidence. The [philosophy and measurement guide](../15_Marketing_Dialectics/08_Logic_and_Analytical_Arguments/README.md) links the measurement-validity framework (Adcock and Collier, 2001) and the ontological spectrum. Complete bill calculations remain in M2 §2.28.1 and M6 §6.35.

## Modern Power and Harm Bounds

The [newer-method collection](../51_Modern_Power_and_Harm_Bounds/README.md) and [price calculations](../../03_Data_and_Code/Modern_Power/README.md) extend the inverse-power discussion with explicit positive-margin tests, scalar equivalence, and imposed bias bounds. The six price comparisons in M6 §§6.47–6.51 leave the displayed increases unresolved. Full-panel and joint pre-trend procedures require additional inputs.

## Belief Calibration and Comparability Across Studies

[P-Values and Conditional Belief Bounds](PVALUE_CALIBRATION.md) supports M6 §6.32.1 with a formal sufficient condition, prior sensitivity, and a distinction between posterior bounds and decision probabilities. [Electricity Studies and the Claims They Support](STUDY_COMPARISON.md) compares three historical estimands, checks functional-form transformations, and translates a price estimate into hypothetical monthly burdens. M6 §6.33.4, M8 §8.31.2, and M9 §9.60.6 connect those calculations to evidence synthesis and public claims. Sessions 9 and 14 and the optional statistical-inference practice use these comparisons.

## Deeper Power and Identification Assessment

The [detailed assessment](DEEPER_POWER_ASSESSMENT.md), [PDF](DEEPER_POWER_ASSESSMENT.pdf), and [reproducible calculations](../../03_Data_and_Code/Data_Center_Power/README.md) examine 50 published coefficient–SE pairs and 83 donor diagnostics. The analysis distinguishes detection from power to establish a small effect, reconstructs conditional developer-contrast intervals, assesses time-window and customer-class comparisons, bounds donor concentration, and verifies how post-entry fixed effects absorb initial additions. It also examines operating-characteristic interactions, the sales mechanism, multiplicity, conditional magnitude errors, and bias-sensitive reassurance. Positive industrial effects and the strong MW-based experience interaction are retained. Calculations condition on the published standard errors; the utility panel has not been replicated.

## Internal Consistency and Replication Provenance

The [consistency assessment](INTERNAL_CONSISTENCY_ASSESSMENT.md) and [PDF](INTERNAL_CONSISTENCY_ASSESSMENT.pdf) apply rounding-aware capacity accounting, p-value reconstruction, sample checks, donor-summary reconstruction, and duplicate screening. Table A.3's large-facility subset implies at least 156.395 MW more capacity than the full inventory after allowing for rounding. All 48 regression star categories remain compatible with a normal reference, and the donor summaries reconcile. The assessment identifies further prose-table discrepancies and the records needed to determine whether corrections affect estimation. These findings establish reporting and reconciliation requirements without inferring deliberate fabrication.
