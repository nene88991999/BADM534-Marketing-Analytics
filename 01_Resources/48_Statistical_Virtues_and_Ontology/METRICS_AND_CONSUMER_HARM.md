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

## Juking the Rigor: Model Constructs and Institutional Authority

A firm defending personalized pricing may describe estimated preferences as convenient modeling assumptions, then use a consumer-surplus calculation to dismiss a customer's complaint. The first statement limits the representation's asserted scope; the second gives it authority over the person's interests. The connection between the two requires an argument. **Rigor can be juked when an institution uses precision within a model to avoid defending the model's authority over the decision.**

The philosophical analogy concerns the work assigned to an object despite a disclaimer about its existence. The supplied passage characterizes Meinongian positions that allow objects described as nonexistent to possess properties and play a role in determining the truth of statements about them (Azzouni, 2010, pp. 56–57). This is a competing position under examination. The broader project questions an automatic connection between singular discourse and an existing referent; its public author summary introduces the problem through fictional names and apparently empty demonstratives (Azzouni, 2012, public extract). These arguments concern semantics and ontology. The following institutional comparison is an original course application.

| Claim in a Hypothetical Pricing Defense | Premise That Requires Support |
|---|---|
| Estimated preferences represent the customer. | The representation captures the interests relevant to this decision. |
| Modeled consumer surplus increases. | The assumptions connecting the modeled choices and welfare are defensible in this setting. |
| The average outcome is favorable. | The distribution and significance of individual burdens have been considered. |
| Continued pricing is acceptable. | The imposed burdens can be justified to affected people under feasible alternatives. |

Correct calculation within a representation leaves these further premises to be defended. A modeled segment, average, or parameter may be useful and well supported. The question is which conclusions its properties warrant about actual people. Calling the representation an abstraction neither establishes its empirical adequacy nor proves that its referents are fictitious. A disclaimer has practical significance only if the conclusions and decisions respect its scope.

The institutional asymmetry becomes visible when a modeled welfare improvement receives immediate standing while a customer's account of hardship must satisfy a demanding causal threshold. Identify which claims each party must support, what evidence is available to them, and what follows while the concern remains unresolved. A firm may have good reasons to require dependable evidence, including avoiding false accusations and costly mistakes. Those reasons must answer the affected person's objection to having a serious concern dismissed through an inadequately supported representation. Compare investigation, provisional protection, continued use, and correction under their actual costs and authority.

The pooling example below makes this distinction concrete. The numerical calculation concerns how an estimation and reporting rule treats a fixed signal. The institutional inference occurs when fewer flags are treated as evidence of safer conduct. Actual false flags also decline, and matching them restores equal detection in this construction. Preserve that defense while challenging an unsupported assurance. The analogy supplies a question about methodological authority; findings of deliberate manipulation or actual price gouging require their own evidence.

The connection to data as artifacts is similarly specific. A dataset or model output can exist as a created representation while its claims about customers require further support. An artifactual account of fictional characters and an account of discourse without corresponding existents offer different philosophical positions. Their use in the course preserves that disagreement and asks what warrants the move from a representation to a claim about the world. M9 §9.57.9 and the [student extension](../../07_Labs/Evidence_Standards/METRICS_AND_MISSED_HARM.md#model-constructs-and-institutional-authority) apply this question to the use of rigor.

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

## Information, Consumer Choice, and Responsibility

The supplied consumer-choice passage questions the inference from providing information to enabling a good decision. It identifies circumstances in which people face complex comparisons, anxiety, or little reason to investigate before a need becomes urgent (Muller, 2018, supplied excerpt; page number not visible). The practical implication is to examine the conditions under which information can be used. A disclosure count measures provision; evidence of understanding and a feasible opportunity to act concern different outcomes.

For a hypothetical subscription renewal, compare a policy that displays a long pricing notice and treats continued payment as informed endorsement with a policy that makes the relevant charge intelligible, permits prompt exit, and allows the customer to request help. The first policy transfers the work of finding, interpreting, and acting on information to the customer. A firm can then invoke the existence of disclosure as an answer to a complaint even when those conditions remain unresolved. This use of information can protect a harmful practice by placing the burden of avoiding it on the person exposed.

The strongest defense of disclosure concerns access to information, accountability, and a person's authority to decide. Those benefits remain important. The assessment asks whether the actual design supports their exercise. Customers may reasonably prefer independent advice or deliberate delegation, with an effective means of challenge or revision. Support and delegation also require scrutiny of conflicts, costs, and the authority granted. Doubts about comprehension do not automatically justify overriding an informed choice.

The excerpt also connects demand for measurement to diminished trust in professional judgment. This motivates a further institutional question: who now makes the consequential judgments? Choosing an outcome, a comparison population, and an acceptable error burden still requires decisions. A metric can relocate those judgments into definitions and thresholds that appear impersonal. Oversight should make the choices and their justification inspectable, including whose evidence can challenge them. Evaluate professional discretion and metric-based oversight through their actual performance and the reasons for allocating authority.

In the Scanlonian comparison, identify the person's situation and the feasible alternative. A customer can object to bearing serious avoidable costs because an organization regards a notice as sufficient protection. A provider can object to an impracticable assistance requirement, and another customer can object to burdensome restrictions on a choice they understand. Compare these reasons through the actual requirements of each policy. An aggregate disclosure rate settles none of them.

## Analytical Tools Shape the Questions Asked

The passage headed “The Lure of IT” identifies the attraction of easily tabulated quantities and portable performance measures (Muller, 2018, p. 47). Its discussion of spreadsheets presents a warning about selective representations through a quotation attributed to Levy (1984). The quotation is consulted through the supplied book page. A model can represent selected aspects of a business accurately while omitting relationships that matter to a decision. More columns and faster computation do not establish that the omitted relationships have been represented.

This observation connects directly to data as artifacts. A dataset's fields, categories, and joins embody choices about what will be preserved and compared. A customer may appear as an account, a predicted response, or a revenue stream while their reasons for refusing a practice remain outside the representation. The artifact can be useful and accurate within its declared scope. Extending its conclusion requires evidence and concepts adequate to the wider claim.

The same question applies to AI-assisted analysis. A generated dashboard can compute every requested metric correctly while inheriting a narrow brief. Ask which decision the analysis serves before asking for additional output. Preserve consequential circumstances outside the table, and identify which missing observations or relationships could reverse the recommendation. The supplied page also discusses career incentives for portable metrics; applying that mechanism to a particular manager requires evidence about their incentives and reporting choices.

| Recorded Result | Proposed Interpretation | Conditions or Evidence Still Needed |
|---|---|---|
| A notice was displayed | The customer understood the charge | Relevant comprehension under the actual presentation and circumstances. |
| A customer continued paying | The terms were informed and acceptable | Understanding, practical alternatives, ability to refuse, and reasons justifying the imposed terms. |
| A dashboard gained variables | The business is represented more adequately | Consequential relationships, valid measurement, coverage, and the decision's requirements. |
| A performance score improved | Customers experienced better outcomes | Comparable populations, stable definitions, and evidence about the outcomes themselves. |

The connection to “juking the stats” is the unsupported conversion of a recorded achievement into a broader defense of conduct. Fewer flags can be converted into harmlessness; a displayed notice can be converted into informed endorsement; model complexity can be converted into adequate understanding. Each inference has premises that should remain open to challenge. The book's historical claim about the effectiveness of patient empowerment is not independently established by the supplied excerpt; this lesson adopts the question about usable information without asserting a general finding about health-care outcomes.

## Decide Whether and How to Measure

A manager considering a complaint-resolution target must choose the information to collect, the use of that information, and the consequences attached to the result. A useful diagnostic measure can behave differently after it determines bonuses, staffing, or sanctions. The closing checklist addresses these decisions together, including the possibility that a measure costs more than it contributes (Muller, 2018, chapter 16, pp. 177–183). The following questions paraphrase its ten items and apply them to marketing decisions.

| Checklist Item and Pages | Question for a Marketing Decision | Evidence or Comparison to Preserve |
|---|---|---|
| 1. Object and response, p. 177 | How might customers, employees, or firms respond to being measured? | Changes in service, case selection, recording, and effort; beneficial responses as well as gaming. |
| 2. Usefulness, pp. 177–178 | Does the proxy answer a question that matters to the decision? | The customer interest, the proposed interpretation, and evidence connecting the measure to that interest. |
| 3. Additional measures, p. 178 | What decision would one more measure improve? | Incremental information, ranking uncertainty, and the marginal burden of collection. |
| 4. Alternatives, p. 178 | What would be lost by dispensing with standardized measurement? | Practitioner experience, customer testimony, other records, and the limitations of each alternative. |
| 5. Purpose and audience, pp. 178–180 | Who will see the result, and what will it determine? | Distinct uses for learning, support, public accountability, pay, promotion, and sanctions. |
| 6. Acquisition costs, p. 180 | Whose time and attention does collection consume? | Collection, processing, analysis, and work displaced by reporting; uncertainty about these costs. |
| 7. Management's demand, pp. 180–181 | What unresolved question motivates the request for a metric? | A stated decision and evidence that the requested information addresses it, including local knowledge management lacks. |
| 8. Development and participation, p. 181 | Who defines the standard and can revise its interpretation? | Practitioner knowledge, representative participation by affected people, and a continuing role in evaluation. |
| 9. Goal diversion, p. 182 | Which responses could improve the score while damaging the underlying objective? | Selection, task substitution, coding changes, and feasible safeguards weighed against the measure's benefits. |
| 10. Limits, pp. 182–183 | Which problems remain after measurement or disclosure? | Authority, resources, judgment, and a feasible remedy; the option to simplify, change the use, or stop a measure. |

An additional variable earns its place through the decision it improves. The book suggests that measures may be more useful for identifying extreme cases than finely ranking similar performers (p. 178). Assess that claim against the instrument's uncertainty and intended comparison. A reliable ranking in one setting supplies no general warrant for finer rankings elsewhere. Likewise, the costs of collection include time diverted from serving customers, even when a precise monetary valuation of that time is unavailable.

The demand for a dashboard can reflect a real accountability problem or a manager's lack of local knowledge (pp. 180–181). Identify the problem before choosing the display. Practitioner participation can reveal what a closure code conceals, while customer participation can reveal whether the underlying problem was resolved. Neither group's participation guarantees a sound standard. Their evidence, incentives, disagreements, and authority to seek correction belong in the design.

## Learning, Incentives, and Changes in the Record

Consider two hypothetical uses of the same weekly complaint-closure rate. In the first, a service team uses it to locate delays and select cases for review. In the second, management uses it to determine bonuses. The statistic has the same formula, but its use changes the incentives surrounding its production. Employees might resolve problems faster, select easier cases, alter closure codes, or neglect important work outside the measure. These are competing mechanisms to investigate. A rising score alone does not distinguish them.

Preserve case-entry rules, unresolved cases, repeat contacts, the meaning and timing of closure, and independent evidence of the customer's outcome. Compare the periods and populations actually covered. A change after introducing bonuses is descriptive evidence; attributing it to the incentive requires a credible comparison and attention to other changes. Internal use can also carry high stakes, and external reporting can support legitimate accountability. Purpose, consequences, and access to correction determine the relevant comparison.

Rewards aligned with a valued professional purpose can support improvement. Misaligned rewards can divert effort, and even a useful measure can have predictable drawbacks (Muller, 2018, pp. 179–182). The decision is whether its expected contribution, safeguards, and alternatives justify retaining it. A reasonable design might preserve the diagnostic series while removing a misleading performance target. Another might retain the target with independent outcome review. The choice needs evidence about the costs of each arrangement.

The fixed-signal pooling illustration above holds the data-generating process constant and changes the estimation and reporting rule. It does not estimate behavioral responses to a new incentive. Keep two questions separate: how a rule treats given evidence, and how its institutional use changes the evidence subsequently produced. The first has a reproducible numerical answer in the course example; the second requires records about behavior, selection, and reporting. Neither supports attributing deceptive intent to a named researcher or firm without further evidence.

## Judgment, Transparency, and the Scanlonian Comparison

Publishing a score can make a burden visible while leaving the authority or resources to remedy it unchanged (Muller, 2018, pp. 182–183). A dashboard listing unresolved complaints therefore needs a specified route to investigation, correction, and review. The claim that transparency is useful requires a mechanism through which somebody can act on what becomes visible. Disclosure can still improve accountability even when it supplies only part of that mechanism.

Compare a rule that rewards closure counts with one that retains the count for diagnosis, checks customer outcomes, and permits challenges to classification. A customer has reason to object if their unresolved concern disappears from the success measure. An employee has reason to object to penalties that depend on case difficulty outside their control or consume time needed for service. Managers and other customers have reasons to demand dependable evidence and timely resolution. Assess the strength of these complaints under feasible alternatives. Their number or a combined satisfaction score does not perform the contractualist comparison.

The strongest reply is that discretion can conceal poor performance, impose inconsistent standards, or protect insiders. Measurement and external scrutiny can expose those failures. A defensible response therefore specifies how practitioners' judgment will be informed, challenged, and revised, together with how the metric will be used. The closing argument gives judgment a continuing responsibility for the weight assigned to numbers and the interests they leave unmeasured (p. 183). It supplies no exemption from giving reasons.

## A Defensible Reporting Rule

Retain three distinct conclusions: a concern is flagged; evidence supports a burden below a specified material threshold; or the burden remains unresolved. State the relevant population, horizon, outcome, threshold, and uncertainty procedure. A nonsignificant coefficient generally belongs in the unresolved category unless additional evidence supports the bounded claim. A dashboard should retain unresolved and excluded cases instead of silently recoding them as successful protection.

Evaluate estimation error, group detection, actual false flags, exposure, and the consequences of acting or waiting. Use predeclared materiality thresholds where feasible, preserve alternative specifications, and report which interpretation would change with better evidence. A rigorous method earns authority through the fit between its question, its operating properties, and the decision it supports.

## Sources and Reading Scope

- Jody Azzouni (2010), *Talking About Nothing: Numbers, Hallucinations and Fictions*, Oxford University Press. Reading scope: supplied cover and pp. 56–57, including the opening of §2.2, “The Meinongian Minority Tradition”; the [publisher's introduction abstract](https://academic.oup.com/book/34303/chapter-abstract/290903382); and the public extract of the author's [2012 symposium summary](https://doi.org/10.1093/analys/ans050), *Analysis* 72(2), 327–329. The complete book and full symposium summary were not reviewed. The passage characterizes a competing philosophical position; the marketing application is the course's argument. Catalog record V19 preserves this scope.
- Jerry Z. Muller (2018), *The Tyranny of Metrics*, Princeton University Press. Reading scope: supplied chapter 2, pp. 23–25; the supplied consumer-choice excerpt, whose page number is not visible; supplied p. 47, “The Lure of IT”; supplied chapter 16, pp. 177–183, including checklist items 1–10 and the conclusion; and selected passages in the [publisher's introduction](https://assets.press.princeton.edu/chapters/i11218.pdf), printed pp. 1–9. The complete book and the pictured edition's new preface were not reviewed. Chapter 2 is the basis for the recurring-flaws table. Chapter 16 is the basis for the measurement-use checklist, whose marketing questions and examples are course adaptations. Levy (1984) and Klarman (1991) appear as quotations on p. 47; their original works were not inspected for this extension.
- David Simon, interview with Bill Moyers, *Bill Moyers Journal*, [hosted transcript](https://billmoyers.com/content/writerproducer-david-simon-on-true-crime/), n.d. The source contains *The Wire* dialogue and discussion of institutional incentives. Only the text transcript was consulted.
- Peter E. Rossi (2025), `bayesm` 3.1-7, [`rhierLinearModel` documentation](https://github.com/cran/bayesm/blob/453ae30857cf09a0c537f4deab64ed193493c8c9/man/rhierLinearModel.Rd). See the local crosswalk for implementation attribution and the distinction between conditional and full hierarchical inference.
- T. M. Scanlon (1998), *What We Owe to Each Other*, chapter 5, and Amie L. Thomasson (1999), *Fiction and Metaphysics*, chapter 3. Relevant records and reading scope are in [the course source collection](catalog.json) and [the data-and-truth collection](../45_Data_Truth_and_Norms/README.md).

The marketing examples, statistical critique, reporting rule, and student tasks are original course applications. The user-supplied photographs and copyrighted source pages are not included in the public course repository.

## Prediction, Causal Premises, and Permission

The [prediction and action guide](PATTERNS_PREDICTIONS_AND_ACTIONS.md) extends the institutional-authority argument to a hypothetical personalized-pricing defense. Its table identifies the premises needed to connect a recorded target, prediction, causal effect, welfare calculation, individual burdens, and permission. The [student exercise](../../07_Labs/Evidence_Standards/PREDICTION_TO_PERMISSION.md) preserves genuine predictive performance and requires a serious defense of the proposed policy before judgment.
