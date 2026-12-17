# Lecture Notes

By Nathan Yang

[Complete Notes](Marketing_Analytics_Lecture_Notes.pdf) | [Marketing Dialectics](Marketing_Dialectics.pdf) | [Preface](Preface.md) | [Glossary](Glossary.md)

Both PDF volumes have linked contents and a glossary. Markdown modules provide searchable prose, figure descriptions, source links, and complete runnable Python. TikZ sources produce vector figures in the PDFs and matching PNG previews in Markdown. The [course map](../COURSE_MAP.md) connects examples, readings, and practice across modules; the [syllabus](../02_Syllabus/Marketing_Analytics_Syllabus.md) establishes current coverage and logistics.

The [45-slide session decks](../05_Slides/README.md) develop the conceptual comparisons for class. The notes retain the derivations, complete programs, and extended cases needed to reproduce and scrutinize those comparisons. [Midpoint worksheets](../05_Slides/activities/README.md) connect the class discussions to the relevant evidence.

The [relations and unity guide](../01_Resources/45_Data_Truth_and_Norms/07_Relations_and_Unity/README.md) supports M2 §2.33.3, M6 §6.43, and M9 §§9.60.4–9.60.6. The comparison of marketing meta-analyses examines the construct, dependence, heterogeneity, and decision target behind a pooled result.

## Modules and Syllabus Coverage

Marketing Dialectics begins in Session 1 on January 20 and receives substantial foundational coverage in Session 2 on January 27. Students examine claims, factual and normative premises, customer agency, role responsibilities, and reasonable rejection before applying later analytical methods. Session 14 develops advanced applications to AI, public claims, and regulation. Module numbering identifies reference chapters rather than the order of first classroom use. The opening reading route is M9 §§9.1–9.4, §9.11, and §9.30 alongside M1 and the first M2 examples.

| Module | Notes and Core Coverage | Cases and Figures |
| --- | --- | --- |
| M1 | [Marketing Decisions, Data, and AI-Assisted Python](modules/M01_Marketing_Analytics_and_Python.md): analytical questions, observation units, joins, Python objects and functions, reproducibility, verification | Renewal response versus incremental value; duplicate-key joins; order value; coupon-campaign specification |
| M2 | [Customer Data, Measurement, and Visualization](modules/M02_Customer_Data_and_Visualization.md): customer tables, missingness, denominators, cohorts, charts, uncertainty, Pyramid Principle | Campaign-mix reversal; retention triangle; online grocery baskets and repeated purchases; variety and concentration |
| M3 | [Regression, Interpretation, and Marketing Decisions](modules/M03_Regression.md): OLS, controls, omitted variables, transformations, interactions, inference, diagnostics, panels | Rival presence and market demand; message effects by tenure; advertising contribution |
| M4 | [Product Preferences, Customer Segments, and Lifetime Value](modules/M04_Conjoint_Segmentation_and_CLV.md): conjoint design, logit, willingness to pay, substitution, clustering, scaling, CLV | Bundle cannibalization; nearest-neighbor reversal; nonlinear retention value; segment retention support |
| M5 | [Text, Social Media, and Customer Networks](modules/M05_Text_Social_and_Network_Analysis.md): text representation, TF-IDF, embeddings, sentiment, topics, annotation, networks | Complaint prevalence and precision; LLM label validation; network brokerage; engagement versus sales |
| M6 | [Causal Effects and Marketing Experiments](modules/M06_Causal_Inference_and_Experiments.md): estimands, selection, randomization, confidence intervals, power, adjustment, DiD, RD, IV, spillovers, recommendation policy evaluation | Email assignment and profit uncertainty; counterfactual trends; exposure-adjusted recommendation values; MovieLens information effects; staggered-design detection |
| M7 | [Prediction, Machine Learning, and Marketing Actions](modules/M07_Prediction_and_Machine_Learning.md): targets, regularization, trees, ensembles, validation, leakage, metrics, calibration, thresholds, recommender models, ranking, LLM explanations | Rare purchases; coupon targeting; NDCG; food variety and customer goals; goal-weight switches; explanation credibility |
| M8 | [Current Topics and Integrated Marketing Decisions](modules/M08_Current_Topics_and_Integrated_Decisions.md): adaptive recommendation, customer goals and platform incentives, media carryover and saturation, budget allocation, generative AI evaluation | Sleep-reminder campaign; Netflix personalization; content assessments and attitude experiments; relevance versus variety; marginal returns; AI workflow time |
| M9 | [Marketing Dialectics](modules/M09_Marketing_Dialectics.md): Kantian critique, respect for persons, conflicting interests, and Confucian conduct | Renewal and intent; advertising effects; personalization; environmental claims; sunk-cost salience; stakeholder reasons; data artifacts; the right to an inquiry |

## Data and Reproduction

[Synthetic lecture calculations](../03_Data_and_Code/Lecture_Examples/README.md) provide hand-checkable benchmarks. The [data and code index](../03_Data_and_Code/README.md) links empirical applications, transformed mHealth records, complete programs, and verification records. Each example states its population, inputs, restrictions, units, and interpretation.

M9 §9.7 examines a recommendation to make prepaid subscription fees salient (Iyengar, Park, and Yu, 2022). Its [synthetic comparison](../03_Data_and_Code/Sunk_Cost_Salience/README.md) holds current value fixed while changing pressure to justify the fee. M4 and Sessions 6 and 14 connect this case to retention, consumer surplus, and the authority to reconsider.

## Measurement Traditions and Evidence for Protection

M6 §6.58 distinguishes average effects from the joint distribution of individual counterfactual outcomes. M9 §9.89 develops a critique of causal curricula through truth, unity, data artifacts, and reasonable rejection. The [chapter review](../01_Resources/55_Identification_and_Consumer_Protection/CHAPTER_REVIEW.md) preserves source-specific objections and counterevidence; the [exact calculations](../03_Data_and_Code/Causal_Evidence_and_Unity/README.md) distinguish marginal truths from common-witness and harm claims.

M6 §§6.52–6.55 separate identification, detection, and grounds for inquiry, with [complete synthetic Python](../03_Data_and_Code/Identification_and_Protection/README.md). M9 §9.86 evaluates causal teachings, reasonable protection, and a household-cost investigation. M6 §§6.33–6.34 develops inverse power (Andrews, 1989); §6.46 examines detection after heterogeneity adjustment. M8 §8.31.1 and M9 §§9.26, 9.83 assess the HBS reassurance and compare human burdens with residual shareholder returns. [Evidence standards practice](../07_Labs/Evidence_Standards/README.md) connects these calculations to reasons for investigation or protection. The [course map](../COURSE_MAP.md#recurring-decisions) supplies the other recurring case routes.

## Editing and Building

Edit [Preface.md](Preface.md), [Glossary.md](Glossary.md), the Markdown files in `modules/`, and the TikZ files in `figures/`. Keep glossary terms alphabetized and preserve their numbered section references. The build resolves those references inside the full PDF; references to M1–M8 in the standalone Dialectics glossary link to the complete notes PDF in the same folder. The shared palette and figure styles are in [figures/style.tex](figures/style.tex). The colors follow the [official Illinois brand palette](https://brand.illinois.edu/visual-identity/color): Illini Blue `#13294B` and Illini Orange `#FF5F05`, with limited supporting colors. Labels, line styles, and symbols supplement color.

The [build script](build_notes.py) uses Pandoc to assemble the modules into [LaTeX source](Marketing_Analytics_Lecture_Notes.tex), substitutes the TikZ source for each Markdown figure, and compiles the PDF with Tectonic. It preserves first-paragraph indentation conventions and prefixes document anchors by module. Tectonic may download TeX packages on its first run.

From the repository root, with Python, Pandoc, and Tectonic available:

```sh
python3 06_Lecture_Notes/build_notes.py
```

To regenerate the PNG figure companions as well, install Pillow and make Poppler's `pdftoppm` available, then run:

```sh
python3 06_Lecture_Notes/build_notes.py --figures
```

To refresh selected previews, append `--figure-name M02_map_footprint` to the `--figures` command and repeat `--figure-name` for each changed figure. All lecture PDFs are still rebuilt.

Executable paths can be supplied with `--pandoc`, `--tectonic`, and `--pdftoppm`. Intermediate files go into the ignored `build/` folder. The generated `.tex` and PDF are committed so the notes can be read without installing a build environment. The compiled PDF uses the TikZ sources directly, not raster images.

After changes, run the relevant analyses and `python scripts/check_lecture_code.py` from the repository root, inspect compilation warnings, and visually inspect all affected pages and figure previews. Update navigation when adding a module or moving a source. Follow [AGENTS.md](AGENTS.md) for editing conventions and [the root agent guide](../AGENTS.md) for course authority and student support.

## Working with an LLM

Provide the relevant module, example README, and [agent guide](../AGENTS.md). Require exact source paths, units, assumptions, and independent numerical checks. The notes support learning; assignment briefs supply assessment-specific permissions and requirements. Regenerate the public context with `python3 scripts/build_llm_context.py` after reviewing changes.

## Tobacco Advertising and Consumer Agency

[Detailed Markdown](cases/Tobacco_Advertising.md) | [Standalone PDF](Tobacco_Advertising_Case.pdf) | [Data and Python](../03_Data_and_Code/Tobacco_Advertising/README.md) | [Slides](../05_Slides/C01_Tobacco_Advertising.md)

The complete case is included before the glossary in both note volumes. Its health outcome is lung-cancer mortality. Historical ads, commercial measurement, and explicit normative premises support the argument; campaign-attributable deaths remain unestimated. M1–M9 contain corresponding links, with the ethical argument in §9.87.

## Grubhub Case

[Fees, Exit, and Consumer Agency](cases/Grubhub.md) connects the historical record with current menu observations and separate synthetic decisions. The case is included before the glossary in both note volumes and is also available as [Grubhub_Case.pdf](Grubhub_Case.pdf). Complete Python and eight editable TikZ figures accompany the empirical and philosophical argument.

## Virtual Twins and the Authority to Represent

M4 §4.23.4 introduces customer commitments; M7 §§7.36.3–7.36.5 develops component interventions, continuity tests, and complete Python reanalysis; M8 §8.11 examines migration; M9 §9.18.5 separates prediction, representation, authorization, and possible artificial moral standing. [Inputs, code, and model outputs](../03_Data_and_Code/Virtual_Twins/README.md) support [optional practice](../07_Labs/Virtual_Twins/README.md).

## Utility Calls, Infrastructure Costs, and Household Bills

[Detailed Markdown](cases/Utility_Calls_and_Household_Costs.md) | [Standalone PDF](Utility_Calls_and_Household_Costs_Case.pdf) | [Data and Python](../03_Data_and_Code/Utility_Cost_Recovery/README.md) | [Slides](../05_Slides/C03_Utility_Calls_and_Household_Costs.md)

The case is included before the glossary in both note volumes. Three boxed call excerpts, eight editable TikZ figures, complete case Python, and a midpoint investigation connect qualitative institutional context to the interpretation of household-cost claims. The corpus contains six selected documents and ten source-checked annotations, with no estimated data-center causal share.

## Induction and Explanatory Scope

M9 §9.67.6 connects the chicken example to the nuance trap, heterogeneity, and household-cost interpretation. M7 §7.1.1 distinguishes numerical convergence from support for a future prediction. An editable TikZ diagram and glossary entries separate repeated observations, competing mechanisms, and the reasons for action.

M7 §7.1.2 and M9 §9.67.7 connect Nike’s channel reversal to the chicken analogy. The acquisition, management accounts, and reported outcomes have distinct evidentiary roles. An editable TikZ diagram identifies conditions a channel decision can change.

## Conceptual Engineering and Evidentiary Burdens

M9 §§9.56.2–9.56.4 develops concept creation through the proposed cost of rigor. It connects the hierarchical update in M4, synthetic detection comparisons in M6, and reasonable rejection. An editable TikZ diagram compares institutional rules; the [worksheet](../07_Labs/Philosophical_Arguments/COST_OF_RIGOR.md) asks students to define, apply, and challenge the concept.

## Public Analytics Claims

M7 §7.1.3 and M9 §§9.67.8–9.67.9 connect public endorsements to Nike’s strategic reversal. The [source comparison](../01_Resources/58_Abstraction_Institutions_and_Explanation/PUBLIC_ANALYTICS_CLAIMS.md) retains attribution, qualifications, and counterexamples. A shared TikZ diagram separates forecast performance, strategic benefit, and permissible action.

## AI Benchmarks and Evaluation Procedures

The [DeepInfer guide](../01_Resources/27_AI_Inference_Efficiency/DEEPINFER.md) supports M7 §§7.31.4 and 7.32.3–7.32.5, with connections in M1, M5, M8, and M9. The [fixed-response example](../03_Data_and_Code/Inference_Efficiency/README.md#fixed-responses-and-evaluation-rules) includes complete Python, exact roster assessment, and alternative scoring rules. All values in that example are synthetic.

## Calibration and Study Comparability

M6 §§6.32.1 and 6.33.4 add [conditional p-value calibration](../01_Resources/41_Statistical_Claims_and_Decisions/PVALUE_CALIBRATION.md) and [electricity-study comparability](../01_Resources/41_Statistical_Claims_and_Decisions/STUDY_COMPARISON.md), with complete Python and household-threshold calculations. M8 §8.31.2 and M9 §9.60.6 connect the comparisons to public claims and evidence synthesis.

M1 §1.1.1, M2 §2.1, M5 §5.28.1, M6 §§6.1.1 and 6.59, and M9 §9.90 extend the critique to methodological authority. The arguments examine conceptual premises, interpretive inquiry, access-driven research agendas, prosecutorial persuasion, explanatory unity, and the personal burdens of evidentiary rules. The [optional exercise](../07_Labs/Philosophical_Arguments/CAUSAL_AUTHORITY.md) requires a source passage, its strongest defense, a feasible alternative, and conditions for revision.

## Causal Information and Individual Harm

M2 §2.1.1 examines treatment versions. M6 §§6.58.2–6.58.3 compares complete hard-intervention laws and unresolved individual harm, with full runnable Python. M7 §7.52 assesses the information used in causal benchmarks. M9 §9.91 connects identified effects to reasons for action. The [source guide](../01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md), [exact example](../03_Data_and_Code/Causal_Evidence_and_Unity/README.md#all-hard-interventions-and-individual-harm), and [optional practice](../07_Labs/Evidence_Standards/COUNTERFACTUAL_HARM.md) preserve assumptions and inspection scopes.

## Documentary Premises and Evidential Authority

M6 §6.1.1 and M9 §9.90.8 connect identification to the documentary support for assignment rules. The [source guide](../01_Resources/55_Identification_and_Consumer_Protection/METHODOLOGICAL_FORM_AND_EVIDENCE.md) distinguishes the essay's argument, the official comment and retraction records, and philosophical course applications. The [short exercise](../07_Labs/Philosophical_Arguments/FORM_AND_EVIDENCE.md) separates an invented retailer display from a published historical case.

## AI Decision Rights and Customer Authorization

M1 §1.25.1 introduces authority across an AI workflow. M8 §8.30.2 connects review costs with effective intervention and changing permissions. M9 §§9.20.1–9.20.4 develops the ambiguity-and-risk framework, individual burdens, justified objectives, supervision, and persistent consequences. The [source guide](../01_Resources/35_Agent_Workflow_Evaluation/DECISION_RIGHTS.md) records full article and abstract-only briefing inspection; the [campaign exercise](../07_Labs/Agent_Workflows/DECISION_RIGHTS.md) is hypothetical and ungraded.

## Bias Restrictions and Human Calibration

M3 §3.16, M4 §4.24, M6 §6.28, and M7 §7.37 distinguish conditional guarantees from evidence supporting the bias model. M7 §§7.37.4–7.37.5 contain an exact fixed-budget calibration comparison and complete Python. M9 §9.18.6 examines the authority to use corrected estimates to represent customers. The [source guide](../01_Resources/31_Auxiliary_Data_and_Bias_Geometry/CALIBRATION_AND_ASSUMPTIONS.md) and [optional lab](../07_Labs/Auxiliary_Data/README.md) connect the statistical and dialectical questions.

## Intelligence, Control, and Objectives

The [critical resource reading](../01_Resources/35_Agent_Workflow_Evaluation/INTELLIGENCE_AS_A_RESOURCE.md) connects M1 §1.25.1, M8 §8.30.3, and M9 §9.20.5. It separates architectural possibility, evidence of control, and justified objectives, preserving source qualifications about concentrated ownership and the scope of related empirical evidence.

## Regret, Revenue, and Consumer Authority

M5 §5.29.1, M8 §§8.2.4–8.2.5, and M9 §§9.46.1–9.46.2 connect reported regret to measurement, economic counterfactuals, and philosophical questions about endorsement. The [critical source guide](../01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md) preserves study-specific populations and access limits. The [complete synthetic program](../03_Data_and_Code/Conflicts_of_Interest/regret_revenue.py) accompanies M8, with [optional practice](../07_Labs/Conflicts_of_Interest/REGRET_AND_COLLECTIVE_EXIT.md).

## Prices, Experiments, and Public Justification

M2 §2.39 defines comparable offers; M6 §6.60 evaluates experimental alternatives; M8 §8.37 distinguishes pricing objectives; M9 §9.92 develops the philosophical argument. The [critical source review](../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/UNJUST_PRICES.md) preserves counterarguments and inspection limits. The [optional exercise](../07_Labs/Scanlon_Pricing/PRICING_RULES.md) asks students to distinguish pricing mechanisms and defend a feasible principle.

## Mohist Reasoning and Principles of Use

M9 §§9.93–9.94 connect Mohist disputation to Scanlonian assessment of advertising and personalization. The [Mohist guide](../01_Resources/59_Mohist_Dialectics/README.md) records the unavailable complete book and available supplement; the [journal review](../01_Resources/60_Marketing_Science_Scanlon_2020_2025/README.md) records corpus coverage and reading scope.

## Scanlonian Audit and Student Workflow

The [50-paper Scanlonian Audit](../01_Resources/60_Marketing_Science_Scanlon_2020_2025/SCANLONIAN_AUDIT.md) records source evidence, personal objections, strongest defenses, and revision conditions. The [student LLM instructions](../01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_WITH_LLM.md) and [report template](../01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_TEMPLATE.md) support independent assessments. The [editable TikZ workflow](../06_Lecture_Notes/figures/M09_scanlonian_audit.md) maps the process. These resources add no graded requirements or assessment-specific AI permissions.

## Philosophy and Consumer Research

M9 §9.1.1 and Sessions 1–2 connect philosophy in and of consumer research to construct definitions, evidence, and reasons for action. The [source synthesis](../01_Resources/61_Philosophy_and_Consumer_Research/PHILOSOPHY_AND_MARKETING_DIALECTICS.md) includes the strongest methodological replies and qualifications to the focal review. The optional cancellation discussion uses existing activity time; grading and meeting allocations remain unchanged.

## Personalized Pricing and Public Reassurance

M9 §9.14.2 preserves three welfare benchmarks; §9.92.6 develops the critical argument about the authority of public reassurance. M4 §4.32.1, M6 §6.60.1, and M8 §8.37.1 connect household circumstances, validation, and pricing alternatives. The [source assessment](../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/PERSONALIZED_PRICING_REASSURANCE.md) and [student practice](../07_Labs/Scanlon_Pricing/PUBLIC_REASSURANCE.md) identify source-access limits and the strongest economic reply.

The [pricing-account comparison](../01_Resources/42_Qualitative_Evidence/PRICE_SETTING_INTERVIEWS.md) connects M2 §2.33.4, M5 §§5.14.5–5.14.6, and M9 §9.61.3. The [conference-call exercise](../03_Data_and_Code/Earnings_Calls/INTERVIEWS_AND_INVESTOR_CALLS.md) preserves competing audience hypotheses, source construction, and the distinction between statements and outcomes.

The [metrics guide](../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md) connects M2 §2.33.5, M4 §4.31.5, M6 §6.46.7, M8 §8.34.2, and M9 §9.57.7. The [optional LLM exercise](../07_Labs/Evidence_Standards/METRICS_AND_MISSED_HARM.md) requires the matched-calibration reply and distinguishes fewer flags from reduced exposure.

M1 §1.24.1, M2 §2.33.6, and M9 §9.1.2 extend the metrics lesson to selective representation, usable information, and the conditions for exercising agency. The [optional extension](../07_Labs/Evidence_Standards/METRICS_AND_MISSED_HARM.md#information-and-the-models-boundaries) compares a disclosure dashboard with the evidence needed to establish informed endorsement.

M2 §2.33.7, M8 §8.34.3, and M9 §9.57.8 apply the closing measurement checklist to behavioral responses, collection and opportunity costs, practitioner and customer participation, and the authority to correct a record. The [measurement-use exercise](../07_Labs/Evidence_Standards/METRICS_AND_MISSED_HARM.md#choosing-whether-and-how-to-measure) compares feasible alternatives and requires a reasoned decision about continuing the measure.

M6 §6.46.7 and M9 §9.57.9 connect the [juking-the-rigor argument](../01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md#juking-the-rigor-model-constructs-and-institutional-authority) to the premises linking a model’s constructs to empirical claims and decisions about customers. The numerical example and its matched-calibration result are unchanged.

## Prediction, Evidence, and Permission

M2 §2.33.8, M6 §6.59.1, M7 §7.1.4, and M9 §9.94.5 connect measured targets, causal premises, policy-dependent validation, and the principle of use. The [source guide](../01_Resources/48_Statistical_Virtues_and_Ontology/PATTERNS_PREDICTIONS_AND_ACTIONS.md) records selected public passages from Hardt and Recht (2022). The [optional LLM exercise](../07_Labs/Evidence_Standards/PREDICTION_TO_PERMISSION.md) requires a claim-transition table, the strongest defense, personal objections, and a revision condition.

## Economic Models, Evidence, and Policy Authority

M1 §1.24.2, M6 §6.59.2, and M9 §9.94.6 distinguish conditional results, empirical applicability, and reasons for a policy. The [paired source assessment](../01_Resources/48_Statistical_Virtues_and_Ontology/ECONOMICS_AND_SCIENTIFIC_RIGOR.md) compares the economics-teaching essay with public primary sources on money creation, minimum wages, and trade. Sessions 1, 10, and 14 use the comparison within existing discussion time. The [optional LLM exercise](../07_Labs/Evidence_Standards/ECONOMIC_MODELS_AND_POLICY.md) requires the strongest qualifying passage, a revised criticism, and a Scanlonian comparison of feasible rules. Its five phases fit Session 14's existing 25-minute activity after preparatory reading; grading and meeting allocations are unchanged.
