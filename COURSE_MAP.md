# Course Map

Marketing Analytics connects a managerial decision to evidence, implementation, interpretation, and reasons for action. The [Spring 2027 syllabus](02_Syllabus/Marketing_Analytics_Syllabus.md) and [15-session plan](05_Slides/SESSION_PLAN.md) provide dates and coverage. Assessments and AI permissions remain subject to released requirements in [course.json](course.json). There are no guest speakers.

## Topics and Resource Routes

| Module | Managerial Question | Core Topics | Resource Guide | AI-Assisted Practice |
| --- | --- | --- | --- | --- |
| M1 | What data and calculations inform a marketing decision? | Python, notebooks, reproducible analysis | [Python and Data](01_Resources/01_Python_Data_and_Reproducibility/README.md) | Turn a short specification into small functions; check a hand-worked example. |
| M2 | Which customer patterns deserve attention? | Data preparation, joins, summaries, visualization | [Customer Data and Visualization](01_Resources/02_Customer_Data_and_Visualization/README.md) | Generate a cleaning pipeline and chart; verify totals, units, and denominators. |
| M3 | How do observed customer characteristics relate to outcomes? | Regression, interpretation, diagnostics | [Regression](01_Resources/03_Regression_and_Statistical_Foundations/README.md) | Build and inspect a model; explain coefficients and distinguish association from causal effects. |
| M4 | Which product designs, customer groups, or retention priorities should receive attention? | Conjoint, segmentation, customer lifetime value | [Conjoint, Segmentation, and CLV](01_Resources/04_Conjoint_Segmentation_and_CLV/README.md) | Compare product profiles, segmentations, or repeat-purchase forecasts; check assumptions and stability. |
| M5 | What does customer language reveal about products and service? | Text, social media, sentiment, optional networks | [Text and Social Analysis](01_Resources/05_Text_Social_and_Network_Analysis/README.md) | Build a transparent text baseline, compare alternatives, and assess examples manually. |
| M6 | Did a marketing intervention change outcomes? | Experiments, causal estimands, identification, uncertainty, recommendation policy evaluation | [Causal Inference and Experiments](01_Resources/06_Causal_Inference_and_Experiments/README.md) | Simulate or analyze an experiment and contrast it with a confounded comparison. |
| M7 | Which customers are likely to respond, and which products should they see? | Prediction, validation, decision thresholds, recommender models, ranking, LLM explanations | [Prediction and ML](01_Resources/07_Prediction_and_Machine_Learning/README.md) | Build a leakage-aware pipeline; compare baselines and assess decision costs. |
| M8 | How can newer methods improve a specific marketing decision? | Adaptive recommendations, customer goals, platform incentives, marketing mix modeling, generative AI | [Current Topics](01_Resources/08_Current_Topics_in_Marketing/README.md) | Evaluate one extension against a simpler approach and state the supported conclusion. |
| M9 | Which practices ought a firm to pursue? | Kantian critique, reasonable rejection, stakeholder reasons, data artifacts, and research responsibility | [Marketing Dialectics](01_Resources/15_Marketing_Dialectics/README.md) | Defend premises, test counterexamples, and compare feasible principles. |

## Notes and Learning Workflow

Marketing Dialectics begins in Session 1 on January 20 and receives substantial foundational coverage in Session 2 on January 27. Students examine claims, factual and normative premises, customer agency, role responsibilities, and reasonable rejection before applying later analytical methods. Session 14 develops advanced applications to AI, public claims, and regulation. Module identifiers organize the reference notes; M9 is part of the opening teaching sequence.

Begin with [M9 §§9.1–9.4](06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#91-when-a-commercial-result-becomes-a-claim-about-customers), [§9.11](06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#911-confucian-perspectives-on-marketing-conduct), and [§9.30](06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#930-what-a-company-ought-to-do) alongside M1 and the opening M2 material. These sections support the first two sessions’ argument and cancellation activities.

Read the [Preface](06_Lecture_Notes/Preface.md), then the relevant [module notes](06_Lecture_Notes/README.md). The two PDF volumes include linked contents, editable TikZ figures, complete Python, and an alphabetized [glossary](06_Lecture_Notes/Glossary.md).

Each [session deck](05_Slides/README.md) contains 45 conceptual slides. The [midpoint activity](05_Slides/activities/README.md) connects the class discussion to evidence and a reasoned decision; the notes and example folders supply the full calculation.

Define the decision and observation unit, inspect inputs, implement small steps, verify calculations, and explain the supported conclusion. AI assistance does not replace responsibility for those choices. [Coding resources](01_Resources/09_AI_Assisted_Coding/README.md) and the [Student and LLM Guide](LLM_GUIDE.md) support this workflow.

## Recurring mHealth Applications

| Module | Application |
| --- | --- |
| M1 | Chunked loading, keys, join coverage, repeated totals, duplicate review, and sanity checks. |
| M2 | Breadth, calorie-share variety, missing days, and nutrition-informed screening sensitivity. |
| M3 | Exact next-calendar-day regression, customer effects, clustered intervals, and range restrictions. |
| M4 | Earlier-period behavioral segments, later logging, and separately imposed choice/CLV scenarios. |
| M5 | Familiar versus new descriptions, source-label ambiguity, and text-classification evaluation. |
| M6 | Historical variance, user-level randomization, power, and logging versus nutrition outcomes. |
| M7 | Frozen candidates, chronological validation, whole baskets, and recommendation baselines. |
| M8 | A fixed novelty-bonus comparison and the distinction between offline scores and intervention value. |

Full code is printed in the [notes](06_Lecture_Notes/README.md) and saved with [verified outputs](03_Data_and_Code/mHealth/recurring_examples/README.md). [Nutrition resources](01_Resources/12_Nutrition_and_Dietary_Data_Quality/README.md) support the measurement and filtering discussion.

## Recurring Decisions

- **Causal information and individual harm:** M2 §2.1.1 examines treatment versions; M6 §§6.58.2–6.58.3 compares exact intervention laws; M7 §7.52 assesses benchmark validity; M9 §9.91 examines reasons for action. Sessions 2, 10, 11, and 14 use the [source guide](01_Resources/55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md) and [optional exercise](07_Labs/Evidence_Standards/COUNTERFACTUAL_HARM.md).
- **Causal findings and intellectual authority:** M1 §1.1.1 and M2 §2.1 examine how questions and records are selected; M5 §5.28.1 defends the independent value of interpretation. M6 §§6.1.1 and 6.58–6.59 distinguish causal purposes, individual harm, and inquiry open to rival explanations. M9 §§9.89–9.90 examine truth, explanatory unity, and the authority claimed for causal methods. The [critical reading](01_Resources/55_Identification_and_Consumer_Protection/MIXTAPE_REVIEW.md) and [argument exercise](07_Labs/Philosophical_Arguments/CAUSAL_AUTHORITY.md) preserve source defenses and require conditions for revision. Sessions 1, 2, 7, 9, 10, and 14 integrate these questions.
- **Household electricity costs:** measurement in M2, regression in M3, qualitative disclosures in M5, inverse power and project exposure in M6, communication in M8, and stakeholder justification in M9. The critique distinguishes weak detection from evidence of negligible harm.
- **Pricing and consumer protection:** demand in M4, controls and pooling in M6, pricing systems in M8, and individual reasons, authority, and legal frameworks in M9.
- **Subscription fees and retention:** lifetime value in M4 and Session 6 leads to the sunk-cost salience case in M9 §9.7 and Session 14. The worked comparison separates current benefits from pressure to justify a past payment.
- **AI-generated evidence:** source selection, text representation, workflow checks, model updates, and correction recur across M1–M9. The [auxiliary-data comparison](01_Resources/31_Auxiliary_Data_and_Bias_Geometry/CALIBRATION_AND_ASSUMPTIONS.md) connects empirical support for bias restrictions to finite human-calibration budgets and the authority to represent customers.
- **Data as artifacts:** recording rules in M2 lead to evidence access, confidentiality, responsibility, and maxims in M9 §§9.51–9.65.

## Worked Examples and Practice

Each example guide identifies inputs, provenance, dependencies, commands, outputs, and verification scope. Module references below identify direct links in the notes. The [lab index](07_Labs/README.md) lists public practice; released assignment briefs determine any graded use.

| Example and Runnable Code | Modules | Guided Practice |
| --- | --- | --- |
| [AI Evidence and Evaluation](03_Data_and_Code/AI_Evidence_and_Evaluation/README.md) | M5 | [Practice](07_Labs/AI_Evidence_and_Evaluation/README.md) |
| [AI Experimentation and Pricing](03_Data_and_Code/AI_Experimentation_and_Pricing/README.md) | M6, M9 | [Practice](07_Labs/Scanlon_Pricing/README.md) |
| [AI Workflow Evaluation and Economics](03_Data_and_Code/AI_Workflows/README.md) | M6, M7, M8 | See worked example |
| [AI Workflow Evaluation](03_Data_and_Code/Agent_Workflows/README.md) | M1, M6, M7, M8 | [Practice](07_Labs/Agent_Workflows/README.md) |
| [Analytical Arguments and Counterexamples](03_Data_and_Code/Analytical_Arguments/README.md) | M4, M6 | [Practice](07_Labs/Philosophical_Arguments/README.md) |
| [Anomaly Detection and Retail Diagnosis](03_Data_and_Code/Anomaly_Diagnosis/README.md) | M7 | [Practice](07_Labs/Anomaly_Diagnosis/README.md) |
| [Human and Synthetic Evidence for Product Design](03_Data_and_Code/Auxiliary_Data/README.md) | M3, M4, M6, M7, M9 | [Practice](07_Labs/Auxiliary_Data/README.md) |
| [Bad Controls and Project Exposure](03_Data_and_Code/Bad_Controls/README.md) | M3, M6 | [Practice](07_Labs/Bad_Controls/README.md) |
| [Clustering Optimization and Customer Segments](03_Data_and_Code/Clustering_Optimization/README.md) | M4 | [Practice](07_Labs/Clustering_Optimization/README.md) |
| [Conflicts of Interest and Engagement Objectives](03_Data_and_Code/Conflicts_of_Interest/README.md) | M8, M9 | [Practice](07_Labs/Conflicts_of_Interest/README.md) |
| [Conformal Prediction: Data and Code](03_Data_and_Code/Conformal_Prediction/README.md) | M7 | See worked example |
| [Consumer Agency in Recent Marketing Research](03_Data_and_Code/Consumer_Agency_Literature/README.md) | M2, M4, M5 | See worked example |
| [Data Production and Access](03_Data_and_Code/Data_Production/README.md) | M2 | [Practice](07_Labs/Data_Truth_and_Norms/README.md) |
| [Digital Usage and Customer Access](03_Data_and_Code/Digital_Usage/README.md) | M2, M3, M4 | [Practice](07_Labs/Digital_Usage/README.md) |
| [Discount Response Curves and Marketing Decisions](03_Data_and_Code/Dose_Response/README.md) | M6, M8 | [Practice](07_Labs/Dose_Response/README.md) |
| [Earnings Calls: Pricing Communication](03_Data_and_Code/Earnings_Calls/README.md) | M2, M5, M6 | See worked example |
| [Evidence, Claims, and Decisions](03_Data_and_Code/Evidence_Governance/README.md) | M7, M9 | [Practice](07_Labs/Evidence_Governance/README.md) |
| [Evidence Thresholds and the Costs of Error](03_Data_and_Code/Evidence_Standards/README.md) | M6 | [Practice](07_Labs/Evidence_Standards/README.md) |
| [Identification, Detection, and Protection](03_Data_and_Code/Identification_and_Protection/README.md) | M6, M9 | [Practice](07_Labs/Evidence_Standards/README.md#identification-and-the-cost-of-waiting) |
| [Demand for Generative-AI Subscriptions](03_Data_and_Code/GenAI_Demand/README.md) | M2, M4, M8 | See worked example |
| [Network Compression and Customer Decisions](03_Data_and_Code/Graph_Coarsening/README.md) | M5, M7 | [Practice](07_Labs/Graph_Coarsening/README.md) |
| [Heterogeneity and Consumer Protection](03_Data_and_Code/Heterogeneity_and_Consumer_Protection/README.md) | M4, M6 | [Practice](07_Labs/Evidence_Standards/README.md) |
| [Inference Efficiency and Customer-Service Outcomes](03_Data_and_Code/Inference_Efficiency/README.md) | M7 | [Practice](07_Labs/Inference_Efficiency/README.md) |
| [Evaluating AI Evidence and Model Updates](03_Data_and_Code/LLM_Revalidation/README.md) | M2, M5, M7 | See worked example |
| [Learning Design and Outcome Comparisons](03_Data_and_Code/Learning_Design/README.md) | M2, M6 | [Practice](07_Labs/AI_Augmented_Learning/README.md) |
| [Synthetic Lecture Examples](03_Data_and_Code/Lecture_Examples/README.md) | M1, M2, M3, M4, M5, M6, M7, M8 | See worked example |
| [Marketing Dialectics: Renewal and Customer Intent](03_Data_and_Code/Marketing_Dialectics/README.md) | M9 | See worked example |
| [McDonald's Ice-Cream Availability](03_Data_and_Code/McBroken/README.md) | M2, M6, M7 | See worked example |
| [Power, Equivalence, and Harm Bounds](03_Data_and_Code/Modern_Power/README.md) | M6 | [Practice](07_Labs/Statistical_Inference/README.md) |
| [Cancellation Records and Customer Evidence](03_Data_and_Code/Ontology_and_Evidence/README.md) | M2 | [Practice](07_Labs/Ontology_and_Evidence/README.md) |
| [Prices, Budgets, and Justification](03_Data_and_Code/Price_Theory_and_Justification/README.md) | M9 | [Practice](07_Labs/Scanlon_Pricing/README.md) |
| [Demand Information, Pricing, and Consumer Surplus](03_Data_and_Code/Pricing_Competition/README.md) | M4 | [Practice](07_Labs/Pricing_Competition/README.md) |
| [Changing Text Representations in mHealth](03_Data_and_Code/Representation_Alignment/README.md) | M5, M7 | [Practice](07_Labs/Representation_Alignment/README.md) |
| [Representation Quality and Customer Decisions](03_Data_and_Code/Representation_Evaluation/README.md) | M7 | [Practice](07_Labs/Representation_Evaluation/README.md) |
| [Reproducible Product Recommendations](03_Data_and_Code/Reproducible_Recommendations/README.md) | M1 | [Practice](07_Labs/Reproducible_Recommendations/README.md) |
| [Research Integrity and Replication](03_Data_and_Code/Research_Integrity/README.md) | M2 | [Practice](07_Labs/Research_Integrity/README.md) |
| [Retail Availability and Customer Access](03_Data_and_Code/Retail_Accessibility/README.md) | M2, M5, M8 | [Practice](07_Labs/Retail_Accessibility/README.md) |
| [Statistical Graphics for Marketing Decisions](03_Data_and_Code/Statistical_Graphics/README.md) | M2, M7 | See worked example |
| [Statistical Inference and AI-Assisted Analysis](03_Data_and_Code/Statistical_Inference/README.md) | M3, M6, M9 | [Practice](07_Labs/Statistical_Inference/README.md) |
| [Subscription Fees and the Next Purchase](03_Data_and_Code/Sunk_Cost_Salience/README.md) | M9 | [Practice](07_Labs/Philosophical_Arguments/README.md) |
| [Synthetic Consumers and Product Screening](03_Data_and_Code/Synthetic_Consumers/README.md) | M4, M5 | [Practice](07_Labs/Synthetic_Consumers/README.md) |
| [Training Mixtures and Conditional Service Outcomes](03_Data_and_Code/Training_Data_Mixtures/README.md) | M7 | [Practice](07_Labs/Training_Data_Mixtures/README.md) |
| [Utility Disclosures and Household Costs](03_Data_and_Code/Utility_Cost_Recovery/README.md) | M5 | [Practice](07_Labs/Qualitative_Evidence/README.md) |
| [Virtual Twins and Customer Reasons](03_Data_and_Code/Virtual_Twins/README.md) | M4, M7, M8, M9 | [Practice](07_Labs/Virtual_Twins/README.md) |
| [mHealth: Food Logging and Personalized Recommendations](03_Data_and_Code/mHealth/README.md) | M1, M2, M3, M4, M5, M6, M7, M8 | See worked example |

## Reading Routes

Use the [resource library](01_Resources/README.md) and [additional module catalog](01_Resources/00_Index/README.md) for readings and access records. Their coverage overlaps. The [resource integration guide](06_Lecture_Notes/RESOURCE_INTEGRATION.md) connects adapted reference notebooks to executed course examples; downloaded outputs alone do not establish execution.

For sunk-cost salience, begin with the [subscription case and publication review](01_Resources/15_Marketing_Dialectics/10_Personalization_and_Consumer_Autonomy/README.md). The other reviewed papers remain optional reading routes with their own evidence and access limits.

[Identification and consumer protection](01_Resources/55_Identification_and_Consumer_Protection/README.md) connects Mixtape readings, staggered-design power, and the justification of qualitative inquiry. The electricity-cost case distinguishes grounds for investigation, causal attribution, and a remedy.

## Interactive Article Scrutiny

The [Scanlonian Scrutiny app](https://nene88991999.github.io/BADM534-Marketing-Analytics/scanlon/) connects M9 §§9.30–9.31, 9.69, and 9.86 to a student's chosen article. Its [reading guide](08_Wiki/scanlon/GUIDE.md) develops the evidence, personal positions, principles, strongest reply, and revision condition. Students can work entirely locally and export their assessment; an optional prompt supports a second reading with their own LLM.

## Historical Tobacco Advertising

The [complete case](03_Data_and_Code/Tobacco_Advertising/README.md) carries archival evidence through M1–M9. Its [method map](03_Data_and_Code/Tobacco_Advertising/METHOD_MAP.md) distinguishes observed commercial calculations, lung-cancer mortality, synthetic exercises, and normative premises. [Notes](06_Lecture_Notes/cases/Tobacco_Advertising.md), a [45-slide alternative class sequence](05_Slides/C01_Tobacco_Advertising.md), and a [midpoint activity](07_Labs/Tobacco_Advertising/README.md) are available.

## Grubhub: Fees, Exit, and Consumer Agency

The [worked case](03_Data_and_Code/Grubhub/README.md) spans M1–M9 through observed prices, source interpretation, descriptive regression, clusters, text retrieval, and separate synthetic choice, retention, experiment, prediction, and adaptive-policy calculations. The [method map](03_Data_and_Code/Grubhub/METHOD_MAP.md) states the supported question for each module. [Notes](06_Lecture_Notes/cases/Grubhub.md) and a [45-slide alternative session](05_Slides/C02_Grubhub.md) connect the calculations to informed choice and reasonable rejection.

## Utility Calls and Household Costs

The [standalone qualitative case](06_Lecture_Notes/cases/Utility_Calls_and_Household_Costs.md) develops text retrieval and directed coding in M5, exposure and timing in M6, and proportionate inquiry in M9. The [source-linked Python example](03_Data_and_Code/Utility_Cost_Recovery/README.md) preserves forecasts, requests, approvals, offsets, and household payments as distinct evidence objects. [C03](05_Slides/C03_Utility_Calls_and_Household_Costs.md) is a 45-slide alternative sequence with a 25-minute [activity](07_Labs/Qualitative_Evidence/CASE_STUDY.md); it adds no calendar meeting.

## Abstraction and the Interpretation of Harm

[The reading route](01_Resources/58_Abstraction_Institutions_and_Explanation/README.md) connects measurement in M2, heterogeneity in M4, institutional text evidence in M5, power in M6, and reasonable justification in M9. The [comparison](01_Resources/58_Abstraction_Institutions_and_Explanation/CASE_COMPARISON.md) distinguishes additional controls, flexible distributions, pooling, and integration. A [25-minute discussion](01_Resources/58_Abstraction_Institutions_and_Explanation/DISCUSSION.md) can accompany the utility-call or pricing example.

The [induction comparison](06_Lecture_Notes/modules/M09_Marketing_Dialectics.md#9676-repetition-induction-and-the-nuance-trap) connects M7 §7.1.1 to Marketing Dialectics. Sessions 11 and 14 distinguish computational convergence, predictive support, and the justification of action under uncertainty.

[Nike and predictive scope](01_Resources/58_Abstraction_Institutions_and_Explanation/NIKE_AND_PREDICTIVE_SCOPE.md) connects M4 customer value, M7 validation, and M9 induction. The case distinguishes a forecast within an existing marketplace from evidence supporting a change to that marketplace.

[Conceptual engineering and the cost of rigor](01_Resources/58_Abstraction_Institutions_and_Explanation/CONCEPTUAL_ENGINEERING.md) connects M4 hierarchical updating, M6 detection and identification, and M9 reasonable rejection. The [worksheet](07_Labs/Philosophical_Arguments/COST_OF_RIGOR.md) asks students to develop a concept and test its application against a counterexample.

[Public analytical promises](01_Resources/58_Abstraction_Institutions_and_Explanation/PUBLIC_ANALYTICS_CLAIMS.md) connect M7 §7.1.3 and M9 §§9.67.8–9.67.9 to Nike’s reversal. The [discussion](07_Labs/Philosophical_Arguments/PUBLIC_ANALYTICS_CLAIMS.md) separates technical credibility, strategic evidence, and permissible action.

## Relations and Research Synthesis

[Relations and unity](01_Resources/45_Data_Truth_and_Norms/07_Relations_and_Unity/README.md) connects entity linkage in M2 §2.33.3, recovery evidence in M6 §6.43, and argument assessment in M9 §§9.60.4–9.60.6. Session 14 applies these distinctions to [marketing meta-analysis](01_Resources/45_Data_Truth_and_Norms/07_Relations_and_Unity/META_ANALYSIS.md): comparability, statistical heterogeneity, and generalization to a managerial decision.

The [AI benchmark and evaluation guide](01_Resources/27_AI_Inference_Efficiency/DEEPINFER.md) connects M7 §§7.31.4 and 7.32.3–7.32.5 with runtime records in M1, grader comparisons in M5, service outcomes in M8, and evidence comparability in M9. [Optional practice](07_Labs/Inference_Efficiency/EVALUATION_PROTOCOL.md) preserves raw responses and distinguishes task coverage, repetition, format validity, and completed actions.

## Calibration and Study Comparability

M6 §§6.32.1 and 6.33.4 connect [belief calibration and study comparability](01_Resources/41_Statistical_Claims_and_Decisions/README.md#belief-calibration-and-comparability-across-studies) to Sessions 9 and 14, M8 §8.31.2, M9 §9.60.6, and [optional practice](07_Labs/Statistical_Inference/README.md#calibrate-evidence-and-compare-electricity-studies).

## Documentary Premises and Methodological Form

Sessions 1–2 use the [eight-minute evidence comparison](07_Labs/Philosophical_Arguments/FORM_AND_EVIDENCE.md), with an explicitly invented retailer table and a separate published historical case. M6 §6.1.1 and M9 §9.90.8 examine documentary premises, research priorities, explanatory connections, and reasons for action. Session 14 returns to the argument through the [source guide](01_Resources/55_Identification_and_Consumer_Protection/METHODOLOGICAL_FORM_AND_EVIDENCE.md) and the existing causal-authority discussion.

## AI Decision Rights and Customer Authorization

[Decision Rights, Customer Authorization, and AI](01_Resources/35_Agent_Workflow_Evaluation/DECISION_RIGHTS.md) connects M1 §1.25.1, M8 §8.30.2, and M9 §§9.20.1–9.20.4 with Sessions 1 and 14. The [retention-campaign worksheet](07_Labs/Agent_Workflows/DECISION_RIGHTS.md) allocates authority across selection, drafting, recommendation, contact, and account changes. Students compare feasible automation with manual processing and assess the strongest individual objections. The six-minute introduction and 25-minute alternative use existing meeting allocations.

## Intelligence, Control, and Objectives

[Intelligence, System Control, and Justified Objectives](01_Resources/35_Agent_Workflow_Evaluation/INTELLIGENCE_AS_A_RESOURCE.md) connects M1 §1.25.1, M8 §8.30.3, and M9 §9.20.5. Sessions 1 and 14 distinguish architectural possibility, evidence of effective control, and reasons justifying an objective. The campaign discussion examines shared information, concentrated authority, and a customer’s reason for an unobstructed cancellation.

## Regret, Revenue, and Collective Exit

The [reading guide](01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md) links M5 §5.29.1 on measurement, M8 §§8.2.4–8.2.5 on consumer experience and revenue counterfactuals, and M9 §§9.46.1–9.46.2 on reflective endorsement and nonuser externalities. Sessions 7, 12, 13, and 14 use selected comparisons. The [optional exercise](07_Labs/Conflicts_of_Interest/REGRET_AND_COLLECTIVE_EXIT.md) combines evidence assessment, [synthetic accounting](03_Data_and_Code/Conflicts_of_Interest/README.md#usage-shares-and-revenue-counterfactuals), and competing principles.

## Pricing Rules, Comparisons, and Justification

[The pricing guide](01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/UNJUST_PRICES.md) links M2 §2.39 on offer records, M6 §6.60 on experiments, M8 §8.37 on policy objectives, and M9 §9.92 on public justification. Sessions 3, 9, and 14 select these comparisons. The [optional exercise](07_Labs/Scanlon_Pricing/PRICING_RULES.md) examines rival explanations for different offers and the strongest objections to alternative pricing principles.

## Mohist Reasoning and Marketing Science

M9 §§9.93–9.94 develop constrained choice, analogy, individual objections, and principles of use. Session 2 introduces the Mohist distinctions; Session 14 applies them to the [50-paper Scanlonian Audit](01_Resources/60_Marketing_Science_Scanlon_2020_2025/SCANLONIAN_AUDIT.md). The [source collection](01_Resources/59_Mohist_Dialectics/README.md) preserves the full-book access gap and the public supplement’s scope. These resources add no assessment requirements.

## Scanlonian Audit and Student Workflow

The [50-paper Scanlonian Audit](01_Resources/60_Marketing_Science_Scanlon_2020_2025/SCANLONIAN_AUDIT.md) records source evidence, personal objections, strongest defenses, and revision conditions. The [student LLM instructions](01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_WITH_LLM.md) and [report template](01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_TEMPLATE.md) support independent assessments. The [editable TikZ workflow](06_Lecture_Notes/figures/M09_scanlonian_audit.md) maps the process. These resources add no graded requirements or assessment-specific AI permissions.

## Philosophy and Consumer Research

M9 §9.1.1 and Sessions 1–2 connect philosophy in and of consumer research to construct definitions, evidence, and reasons for action. The [source synthesis](01_Resources/61_Philosophy_and_Consumer_Research/PHILOSOPHY_AND_MARKETING_DIALECTICS.md) includes the strongest methodological replies and qualifications to the focal review. The optional cancellation discussion uses existing activity time; grading and meeting allocations remain unchanged.

## Personalized Pricing and Public Reassurance

The [critical assessment](01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/PERSONALIZED_PRICING_REASSURANCE.md) connects willingness to pay in M4 §4.32.1, validation in M6 §6.60.1, pricing alternatives in M8 §8.37.1, and individual reasons in M9 §§9.14.2 and 9.92.6. The [student workflow](07_Labs/Scanlon_Pricing/PUBLIC_REASSURANCE.md) can supply Session 14's existing midpoint case.

## Pricing Accounts and Data Artifacts

Use the [existing earnings-call extension](03_Data_and_Code/Earnings_Calls/INTERVIEWS_AND_INVESTOR_CALLS.md) with the [pricing-interview assessment](01_Resources/42_Qualitative_Evidence/PRICE_SETTING_INTERVIEWS.md). M2 §2.33.4 traces data production, M5 §§5.14.5–5.14.6 compares audiences and evidence, and M9 §9.61.3 develops the artifactual and contractualist arguments. Sessions 2, 7, and 14 incorporate the comparison within existing time allocations.

## Metrics and the Use of Statistical Rigor

M2 §2.33.5, M4 §4.31.5, M6 §6.46.7, M8 §8.34.2, and M9 §9.57.7 connect metric incentives to the interpretation of customer records and statistical flags. Sessions 2, 4, 6, and 14 use the [source guide](01_Resources/48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md). The [optional LLM exercise](07_Labs/Evidence_Standards/METRICS_AND_MISSED_HARM.md) evaluates the synthetic comparison, including the matched-calibration reply and a reporting rule that preserves unresolved exposure.

The consumer-choice extension adds M1 §1.24.1, M2 §2.33.6, and M9 §9.1.2, with coverage in Sessions 1, 2, and 14. Students assess usable information, authority to delegate, and the limits of numerical representations before treating disclosure or model complexity as a justification for a practice.

M2 §2.33.7, M8 §8.34.3, and M9 §9.57.8 apply the closing ten-item checklist to measurement purpose, incentives, costs, participation, and correction. Sessions 2, 13, and 14 integrate these comparisons within existing discussion. The [measurement-use extension](07_Labs/Evidence_Standards/METRICS_AND_MISSED_HARM.md#choosing-whether-and-how-to-measure) asks students to defend retaining, revising, or discontinuing a measure and answer the strongest objection.

M6 §6.46.7 and M9 §9.57.9 examine “juking the rigor” through model constructs, empirical interpretation, and institutional authority. Session 14 slide 19 and the [optional ten-minute extension](07_Labs/Evidence_Standards/METRICS_AND_MISSED_HARM.md#model-constructs-and-institutional-authority) require the missing premises and the strongest methodological defense.

## Economic Models, Evidence, and Policy Authority

M1 §1.24.2, M6 §6.59.2, and M9 §9.94.6 distinguish conditional results, empirical applicability, and reasons for a policy. The [paired source assessment](01_Resources/48_Statistical_Virtues_and_Ontology/ECONOMICS_AND_SCIENTIFIC_RIGOR.md) compares the economics-teaching essay with public primary sources on money creation, minimum wages, and trade. Sessions 1, 10, and 14 use the comparison within existing discussion time. The [optional LLM exercise](07_Labs/Evidence_Standards/ECONOMIC_MODELS_AND_POLICY.md) requires the strongest qualifying passage, a revised criticism, and a Scanlonian comparison of feasible rules. Its five phases fit Session 14's existing 25-minute activity after preparatory reading; grading and meeting allocations are unchanged.
