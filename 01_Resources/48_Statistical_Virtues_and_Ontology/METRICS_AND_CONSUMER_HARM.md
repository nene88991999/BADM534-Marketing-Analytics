# Metrics, Statistical Rigor, and Consumer Harm

By Nathan Yang

A retailer deciding whether to investigate an unusually high charge needs evidence about the charge, its explanation, and the customer's exposure. A dashboard showing fewer flagged cases can reflect better conduct, a different customer population, or a less sensitive detection rule. Treating every decline in flags as an improvement in customer welfare gives the reporting procedure authority that its calculations have not earned. The important managerial question is what changed for the customer.

## Measurement, Incentives, and Institutional Purpose

Performance measures influence which cases receive attention and which outcomes count as success. The opening of *The Tyranny of Metrics* uses *The Wire* and the phrase “juking the stats” to examine this displacement of institutional purpose. The later discussion distinguishes measurement difficulties, gaming, and outright cheating (Muller, 2018, introduction, pp. 1–4; chapter 2, pp. 23–25). The creator interview includes the school-testing scene and discussion of organizational incentives ([Simon, interview with Moyers, n.d.](https://billmoyers.com/content/writerproducer-david-simon-on-true-crime/)). These sources motivate an institutional question; a fictional scene supplies no evidence of misconduct in a particular marketing study.

The chapter's recurring flaws translate into concrete questions for marketing analytics. The examples below are hypothetical applications of the supplied pages.

| Recurring Flaw | Marketing Application | Evidence to Preserve |
|---|---|---|
| Measuring the easily measured | Clicks substitute for understanding; retained accounts substitute for voluntary loyalty. | Comprehension, submitted cancellation requests, and the process that produced the record. |
| A simple metric for a complex objective | Average prediction error becomes the sole criterion for customer protection. | Group-specific errors, serious individual burdens, and the costs of false flags. |
| Inputs and process substitute for outcomes | Completed model reviews or case closures count as successful protection. | Whether exposure ended, charges were corrected, or a customer's objection was answered. |
| Standardization removes context | One complaint code combines confusion, coercion, ordinary dissatisfaction, and unresolved evidence. | Original accounts, coding definitions, disagreements, and consequential context. |
| Creaming | Easy cases receive attention while customers with sparse histories are excluded. | Eligibility rules, excluded cases, case difficulty, and population denominators. |
| Lowering standards | A firm calls a request resolved when an automated reply has been sent. | The original resolution criterion and the customer's actual outcome. |
| Omission or reclassification | An unresolved pricing complaint becomes “no issue” after a statistical threshold is missed. | The estimate, uncertainty, rule version, unresolved status, and reasons for closure. |
| Cheating | Records or outcomes are deliberately falsified. | Independent records supporting the allegation and an opportunity to examine contrary evidence. |

These distinctions matter because a misleading metric can arise without fraudulent intent. The supplied chapter also recognizes that measurement can solve real problems. A criticism must identify the substitution and its consequence. Replacing a poor metric with unexamined discretion leaves the accountability problem unresolved.

## How Rigor Can Be Used to Juke the Stats

In a consumer-protection setting, rigorous computation can support a misleading institutional conclusion when an organization rewards fewer detected problems, selects a model or reporting rule that suppresses flags, and presents the resulting count as proof of benign conduct. Every reported calculation could be reproducible while the conclusion remains unsupported. Affected customers can disappear from the institution's account even though their exposure continues.

This is the relevant sense in which rigor can be used to juke the stats in favor of sellers charging exploitative prices. The benefit comes from converting unresolved evidence into permission or reassurance. Establishing deliberate manipulation requires additional evidence about rule selection, incentives, concealed alternatives, or knowing misrepresentation. An observed statistical tradeoff alone establishes none of those intentions. A legal finding of price gouging also requires the applicable legal elements and transaction evidence.

The inference deserves direct criticism: **a procedure's failure to flag a harmful case does not clear the practice that produced it.** A policy that repeatedly demands a signal the available data are unlikely to deliver can make serious complaints practically inadmissible. Its advocates owe affected people a justification for that burden, including an explanation of feasible investigation or provisional protection.

## The Connection to Hierarchical Heterogeneity Methods

The course's [method crosswalk](../../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/METHOD_CROSSWALK.md) identifies the conditional normal coefficient update documented for `bayesm::rhierLinearModel` (Rossi, 2025). The source version, implementation contributors, and matrix calculation are recorded there. The synthetic comparison holds the hyperparameters fixed. It does not reproduce the full hierarchical sampler or establish the power of every application of the method.

Partial pooling can improve estimation when group histories are noisy. When the pooled mean is low, however, the same operation can move an unusually harmful group's estimate toward zero. A fixed posterior lower-bound rule may then require a larger raw signal before flagging that group. The relevant object for criticism is the estimator together with the detection rule and its subsequent institutional use.

Three methodological changes require separate analysis. Adding uninformative controls can reduce precision under a given design. Conditioning on a consequence of treatment can change the estimand or introduce bias. Shrinkage toward a low mean can alter detection under a selected threshold even while reported conditional intervals narrow. Their mechanisms differ. Increasing the prior heterogeneity variance weakens pooling in the scalar example below, so the direction cannot be inferred from the word heterogeneity.

### A Reproducible Comparison

The synthetic population contains equally sized customer groups: 90% have effect zero and 10% have effect two. One effect unit is $10 per consumer per month, so members of the harmed groups face $20 monthly exposure. Each group supplies one noisy signal with normal error of standard deviation one. The working normal prior is centered at zero and is misspecified for this two-point population. The comparison changes its variance while holding signals, population composition, and exposure fixed.

The unpooled estimate is the signal. The pooled estimate multiplies that signal by a positive weight of 2/7; its conditional posterior variance is also 2/7. The decision rule flags a group when its one-sided 95% posterior lower bound exceeds zero. All values below come from [the checked calculation](../../03_Data_and_Code/Heterogeneity_and_Consumer_Protection/README.md#precision-and-missed-harm).

| Quantity and Denominator | Unpooled | Pooled, Weight 2/7 |
|---|---:|---:|
| Conditional posterior standard deviation, effect units | 1.0000 | 0.5345 |
| MSE, averaged over all groups, squared effect units | 1.0000 | 0.2857 |
| MSE, among harmed groups, squared effect units | 1.0000 | 2.1224 |
| Detection probability, among harmed groups | 63.88% | 14.07% |
| Actual false-flag probability, among unharmed groups | 5.00% | 0.1045% |
| Annual exposure among missed harmed consumers, 10,000 consumers | $86,698 | $206,235 |
| Detection after calibrating both rules to actual 5% false flags | 63.88% | 63.88% |

The annual quantity is expected exposure among missed cases: 10,000 consumers times the 10% harmed share times $20 times 12 months times the miss probability. Interpreting its difference as realized preventable loss additionally requires effective protection for detected cases. It contains no estimate of actual retailer behavior, intervention effectiveness, administrative costs, or the burdens of false flags.

Average MSE improves by 71.43%, but the nominal posterior rule detects 49.81 percentage points fewer harmed groups. This is a serious objection to evaluating protection solely through average estimation accuracy. The accompanying fall in actual false flags supplies a substantive defense of the more conservative rule. Both consequences must enter the decision.

**Calibration is decisive in this construction.** Multiplication by a known positive weight is invertible and preserves signal rankings. Calibrating both rules to the same actual 5% false-flag rate yields the same 63.88% detection. The apparent sensitivity loss under the nominal posterior rule therefore does not demonstrate destruction of information or an inferior receiver-operating-characteristic curve. In an empirical application, the true states needed for this calibration may be unobserved. Validation data, sensitivity analysis, and explicit operating assumptions then matter.

The strongest warranted criticism of the hierarchical approach is conditional: its use as the sole gatekeeper for protection can favor firms when minority harms are shrunk toward a benign pooled mean and missed flags are translated into reassurance. The source documentation establishes the update; the constructed example establishes this possible use. Neither establishes that Rossi advocates that interpretation or deliberately manipulates evidence. Assessing a named paper requires its actual priors, likelihood, hyperparameter uncertainty, outcome, decision rule, calibration, and stated conclusion.

## Data as Artifacts and the Reasons Owed to Customers

A complaint database is created through reporting, eligibility, coding, aggregation, and closure decisions. The distinction between an event and a created record makes these choices available for criticism. The philosophical account of dependent artifacts motivates attention to creation and identity (Thomasson, 1999, chapter 3; [course application](../../06_Lecture_Notes/modules/M02_Customer_Data_and_Visualization.md#233-a-dataset-is-a-created-object)). Applying that account to data leaves the truth of a particular pricing claim dependent on evidence. A closed case and an unharmed customer remain different objects.

An institutional rule also needs justification to people whose complaints it filters out. Someone facing a substantial recurring charge can reasonably question why an improvement dominated by the unaffected majority should extinguish their opportunity for inquiry. A firm or employee can object to costly false accusations and poorly designed restrictions. A Scanlonian assessment compares these individual reasons under feasible principles, preserving their severity and circumstances (Scanlon, 1998, chapter 5). Lower average error supplies relevant information, but it does not settle this comparison.

For the conference-call exercise, preserve the original utterance, audience, question, coding rule, and contrary passages. A favorable coded statement about pricing restraint is a record of a statement. Whether prices or burdens changed requires further evidence. Metric targets can influence what organizations say and what analysts count; this is a testable hypothesis about production of the record. The [interview and investor-call comparison](../42_Qualitative_Evidence/PRICE_SETTING_INTERVIEWS.md) states the available evidence and matching limitations.

## A Defensible Reporting Rule

Retain three distinct conclusions: a concern is flagged; evidence supports a burden below a specified material threshold; or the burden remains unresolved. State the relevant population, horizon, outcome, threshold, and uncertainty procedure. A nonsignificant coefficient generally belongs in the unresolved category unless additional evidence supports the bounded claim. A dashboard should retain unresolved and excluded cases instead of silently recoding them as successful protection.

Evaluate estimation error, group detection, actual false flags, exposure, and the consequences of acting or waiting. Use predeclared materiality thresholds where feasible, preserve alternative specifications, and report which interpretation would change with better evidence. A rigorous method earns authority through the fit between its question, its operating properties, and the decision it supports.

## Sources and Reading Scope

- Jerry Z. Muller (2018), *The Tyranny of Metrics*, Princeton University Press. Supplied chapter 2, pp. 23–25, and selected passages in the [publisher's introduction](https://assets.press.princeton.edu/chapters/i11218.pdf), printed pp. 1–9, inform this guide. The complete book and the pictured edition's new preface were not reviewed. Chapter 2 is the basis for the recurring-flaws table.
- David Simon, interview with Bill Moyers, *Bill Moyers Journal*, [hosted transcript](https://billmoyers.com/content/writerproducer-david-simon-on-true-crime/), n.d. The source contains *The Wire* dialogue and discussion of institutional incentives. Only the text transcript was consulted.
- Peter E. Rossi (2025), `bayesm` 3.1-7, [`rhierLinearModel` documentation](https://github.com/cran/bayesm/blob/453ae30857cf09a0c537f4deab64ed193493c8c9/man/rhierLinearModel.Rd). See the local crosswalk for implementation attribution and the distinction between conditional and full hierarchical inference.
- T. M. Scanlon (1998), *What We Owe to Each Other*, chapter 5, and Amie L. Thomasson (1999), *Fiction and Metaphysics*, chapter 3. Relevant records and reading scope are in [the course source collection](catalog.json) and [the data-and-truth collection](../45_Data_Truth_and_Norms/README.md).

The marketing examples, statistical critique, reporting rule, and student tasks are original course applications. The user-supplied photographs and copyrighted source pages are not included in the public course repository.
