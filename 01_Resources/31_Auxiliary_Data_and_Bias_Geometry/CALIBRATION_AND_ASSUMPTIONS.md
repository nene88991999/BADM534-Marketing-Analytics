# Human Calibration and Assumptions about Bias

A manager deciding whether to replace customer interviews with generated responses needs to know which conclusions would change under plausible source errors. An allocation formula prices information under its stipulated model. Its usefulness for the research budget also depends on evidence for the restrictions that make the auxiliary source informative.

## Restrictions That Determine the Gain

The linear auxiliary-data model treats the response and bias feature dictionaries as known. Its guarantees allow arbitrary bias coefficients within that dictionary. Excluding a feature from the bias dictionary therefore supplies substantive identifying information. A significance screen supplies uncertain evidence about that exclusion. A coefficient omitted because its p-value exceeds a cutoff remains a plausible source of error (Jasin et al., 2026, Remark 1 and §6).

The [source review](SOURCE_REVIEW.md#feature-selection-is-an-important-teaching-opportunity) gives an exact sensitivity implication of Table 1, Panel B. Keeping the five primary features fixed and allowing Republican-indicator bias makes the bias dictionary contain every primary feature. Theorem 2 then implies zero auxiliary value under the expanded unrestricted-bias criterion. The reported p-value of 0.034 exceeds the chosen 0.01 cutoff, but establishes no zero restriction. The course calculation preserves the primary estimand and changes the admissible errors. It does not refit the survey or estimate a revised savings percentage.

The paper explicitly places feature selection and validation outside its formal allocation problem and reports qualitatively similar results under alternative selection procedures. Those qualifications matter. The critical issue is the empirical support for the restriction used in deployment. The theorem remains a valid conditional statement. Simulating from a selected model measures performance when that model generates the data; an independent human comparison can expose departures from its exclusions.

## Correcting a Specified Estimate

A second approach estimates prediction errors from paired human outcomes and predictions. For a population mean, the basic prediction-powered estimator adds an average human-minus-prediction residual to the prediction mean on an independent sample. The simple version requires a fixed predictor independent of inference observations and comparable sampling populations. With $n$ paired observations and $N$ independent predictions, its variance is $\operatorname{Var}(Y-F)/n+\operatorname{Var}(F)/N$. A large prediction sample leaves the uncertainty in the human residual correction in place (Angelopoulos et al., 2023).

This approach replaces a known linear bias dictionary with evidence about residual errors and sampling conditions. The prediction source can be systematically shifted while still helping a specified estimate. It can also add variance when its predictions track human outcomes poorly. Power tuning adjusts the contribution of predictions, with an asymptotic efficiency guarantee under the relevant conditions (Angelopoulos et al., 2024). Finite-sample analysis of mean estimation identifies cases where estimating that adjustment performs worse than using human labels alone (Mani et al., 2026).

The [original course calculation](../../03_Data_and_Code/Auxiliary_Data/CALIBRATION.md) prices an independent pilot explicitly. It uses exact moments for an invented normal population. Its pilot-weighted estimator is a separate teaching construction, not an implementation of PPI++. The observed-data samples and objectives also differ from the auxiliary-bias allocation model. A comparison should identify these differences before interpreting a ranking.

## Human Evidence Has Competing Uses

Human responses can train a model, estimate a correction, or evaluate performance on fresh cases. Assigning them all to training leaves no independent correction sample. Survey experiments find that allocating most of a limited human sample to rectification can outperform allocating it primarily to fine-tuning in their studied settings (Krsteski et al., 2026). The optimal division depends on prediction quality, sample size, outcome, and the inference procedure.

Conjoint analysis offers a direct marketing application of correcting the discrepancy between human and generated responses (Wang et al., 2026). Its estimators, empirical samples, and reported savings should be assessed within that study's setup. Savings percentages across these papers do not share a common population, accuracy criterion, or accounting boundary.

A representative human correction sample remains consequential. Reusing training observations for inference can understate uncertainty. Selection into the observed human sample can bias both corrected and human-only estimates. The practical synthesis connects these issues to survey sampling, missing-data methods, and data integration (Song et al., 2026). Calling the observed response a gold standard establishes an operational benchmark; the sampling frame and measurement instrument still determine which population quantity it measures.

## Representation and Managerial Authority

Correcting a population mean establishes a result about that quantity under the estimator's conditions. Generated individual answers, follow-up questions, and unmeasured outcomes require their own evaluation. This distinction is explicit in the survey-simulation discussion (Krsteski et al., 2026, §1).

The course's dialectical application asks what authority a firm gives the corrected estimate. An accurate average purchase-intention score can inform product research. Replacing a customer's objection with a generated favorable answer raises a separate question about the person's reasons and authority over the decision. Students should defend the inference from observed records to the target quantity, then defend the inference from that quantity to the proposed action. M9 §9.18.6 develops the Scanlonian application. The cited statistical papers do not establish that philosophical conclusion.

## Readings and Review Scope

| Catalog ID | Source | Use and Scope |
|---|---|---|
| AB01 | [Jasin, Lin, and Zhang (2026), *Bias Geometry and the Value of Auxiliary Data*](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7734298) | Main-text review and Table 1 sensitivity; see the existing detailed source review. |
| AB02 | [Angelopoulos, Bates, Fannjiang, Jordan, and Zrnic (2023), *Prediction-Powered Inference*](https://arxiv.org/abs/2301.09633) | Mean correction, sampling conditions, and connections to earlier statistical methods; §§1.1–1.4. |
| AB03 | [Angelopoulos, Duchi, and Zrnic (2024), *PPI++: Efficient Prediction-Powered Inference*](https://arxiv.org/abs/2311.01453) | Introduction, assumptions, and power-tuning formulation in the March 2024 version. |
| AB04 | [Mani, Xu, Lipton, and Oberst (2026), *No Free Lunch: Non-Asymptotic Analysis of Prediction-Powered Inference*](https://proceedings.mlr.press/v306/mani26b.html) | Published abstract reviewed for the finite-sample qualification; no appendix or empirical replication. |
| AB05 | [Wang, Zhang, and Zhang (2026), *Large Language Models for Market Research: A Data-Augmentation Approach*](https://doi.org/10.1287/mksc.2025.0009) | Publisher abstract reviewed for the conjoint application and correction strategy. |
| AB06 | [Krsteski, Russo, Chang, West, and Gligorić (2026), *Valid Survey Simulations with Limited Human Data: The Roles of Prompting, Fine-Tuning, and Rectification*](https://aclanthology.org/2026.acl-long.498.pdf) | Published abstract and introduction, with the accessible preprint's introduction and method overview; no code execution. |
| AB07 | [Song, Kluger, Parikh, and Gu (2026), *Demystifying Prediction-Powered Inference*](https://hdsr.mitpress.mit.edu/pub/dwrc1xcp/release/2) | Abstract and introduction reviewed for sampling assumptions, data reuse, and the reported illustrative failures. |

IDs refer to the `auxiliary-bias` namespace in [catalog.json](catalog.json). Links establish access, not republication permission. The public materials contain original explanations and calculations. No additional third-party PDF or source code is redistributed.
