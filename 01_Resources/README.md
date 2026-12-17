# Marketing Analytics Resource Library

Collected October 23, 2026 for Nathan Yang's planned version of **Marketing Analytics**. The collection follows Unnati Narang's eight-module Spring 2026 syllabus and adds resources for AI-assisted coding throughout the course. The Spring 2027 syllabus is available; wiki design and implementation remain pending.

## Start Here

The initial collection contained **117 annotated resources across 12 topic folders**, **14 PDFs**, **24 source notebooks**, **5 UCI dataset archives with extracted files**, and companion data, Python functions, and licenses. The 84 downloaded source files occupy approximately 82.5 MB before archive extraction. Web resources also have Finder bookmarks in each folder's `Links` directory.

1. Read the [Syllabus Coverage and Teaching Priorities](00_Course_Map_and_Teaching/Planning_Notes/README.md).
2. Review the [AI Coding and Assessment Notes](09_AI_Assisted_Coding/Teaching_Notes/README.md).
3. Choose starting data from the [Dataset Guide](10_Datasets_and_Project_Resources/Dataset_Guide/README.md).
4. Use the topic guides below to select short readings and source examples.
5. Consult the [Hosting and Interactivity Notes](11_GitHub_HTML_and_Interactive_Teaching/Design_Notes/README.md) when beginning wiki design.

## Topic Folders

| Folder | Coverage | Resources |
| --- | --- | ---: |
| [Course Map and Teaching](00_Course_Map_and_Teaching/README.md) | Across modules | 6 |
| [Python, Data, and Reproducibility](01_Python_Data_and_Reproducibility/README.md) | M1 | 10 |
| [Customer Data and Visualization](02_Customer_Data_and_Visualization/README.md) | M2 | 8 |
| [Regression and Statistical Foundations](03_Regression_and_Statistical_Foundations/README.md) | M3 | 7 |
| [Conjoint, Segmentation, and Customer Lifetime Value](04_Conjoint_Segmentation_and_CLV/README.md) | M4 | 12 |
| [Text, Social Media, and Network Analysis](05_Text_Social_and_Network_Analysis/README.md) | M5 | 9 |
| [Causal Inference and Experiments](06_Causal_Inference_and_Experiments/README.md) | M6 | 9 |
| [Prediction and Machine Learning](07_Prediction_and_Machine_Learning/README.md) | M7 | 10 |
| [Current Topics in Marketing](08_Current_Topics_in_Marketing/README.md) | M8 | 9 |
| [AI-Assisted Coding](09_AI_Assisted_Coding/README.md) | Across modules | 18 |
| [Datasets and Project Resources](10_Datasets_and_Project_Resources/README.md) | Across modules | 9 |
| [GitHub, HTML, and Interactive Teaching](11_GitHub_HTML_and_Interactive_Teaching/README.md) | Across modules | 10 |

## A Focused Starting Set

A manageable starting set is the Python marketing research notebooks (P10), pandas tutorials (P03), Wilke's visualization book (V01), ISLP and its labs (R01-R02), Sawtooth's conjoint readings (C01/C12), the segmentation book (C04), PyMC-Marketing CLV (C07), scikit-learn text features (X02), Facure's causal handbook (E01), the experimental-design paper (E06), scikit-learn pitfalls and evaluation (M02/M04), and one coding-assistant guide (AI01, AI03, or AI04). Use the seven coding studies AI09-AI14 and AI17 primarily for instructor preparation.

The eight modules already cover a substantial semester. Treat advanced Bayesian estimation, uplift, embeddings, recommendations, and full marketing mix modeling as alternatives for extensions or projects. Python remains the default; R sources provide conceptual or instructor references.

## How the Collection Was Selected

The search combined the syllabus topics with marketing decisions, teaching materials, datasets, Python implementations, AI coding practices, and static HTML execution. Sources favor authors, publishers, university projects, official package documentation, and original research. Text, notebooks, and exercises are preferred; videos are not required. An author repository is counted once even when multiple companion files are saved. A book and its separate code repository can have distinct records because they have different uses and licenses.

This is a broad curated foundation, not an exhaustive inventory of everything online. Each entry records the source, teaching use, priority, cautions, access/reuse notes, and available local files. General search results, unverified mirrors, bulk review dumps, and commercial registrations were not copied into the library.

## Verification and Access

All 117 source URLs were checked. 115 returned successful responses. Two useful reference leads have incomplete direct access: T06 (DecisionPro, HTTP 403) and D05 (GroupLens, timeout); both were found through official indexed pages. They are marked in their guides and are not required for the core collection. Successful retrieval confirms availability at collection time, not permanent access or technical suitability.

Downloaded PDFs were parsed; ZIP archives passed CRC checks; notebooks were checked as notebook JSON; file hashes and exact source URLs are recorded. Selected GitHub files use commit-pinned download URLs. **Source notebooks have not been executed or converted into assignments.** Their dependencies, remote assets, outputs, and data-loading paths require adaptation and execution checks during lesson development.

## Public Wiki Reuse

Keep the instructor resource library separate from the eventual public site. Publicly readable material does not automatically permit copying to GitHub. In particular, the Python for Data Analysis web text restricts copying, Train's electronic book restricts use to personal research and study, and the Kohavi paper explicitly prohibits redistribution. Link to those sources. Retain license notices for repository code and cite datasets. Open-license materials still require attribution and attention to third-party exceptions.

The historical syllabus remains an internal instructor reference in Dropbox and is excluded from Git publication. Its topic coverage and the differences between its two AI-use passages are summarized in the course map.

## Additional Material in the Shared Folder

A [separate index](00_Index/README.md) and additional module folders appeared during collection. They are preserved and have not been merged into this catalog. The counts and verification results above refer to the 117 entries in `RESOURCE_CATALOG.json` and the 12 linked topic folders.

## Files for Maintenance

[RESOURCE_CATALOG.json](RESOURCE_CATALOG.json) is the portable structured catalog for later filtering or import into the wiki. [_maintenance/README.md](_maintenance/README.md) explains source provenance, download and extraction manifests, link checks, and how to rebuild these guides. Review live AI documentation and package behavior again before the teaching term.

## Nutrition and Dietary Data Quality

The [nutrition methods collection](12_Nutrition_and_Dietary_Data_Quality/README.md) adds 14 cataloged sources on food records, usual intake, outliers, energy adjustment, reporting plausibility, and documented dietary reliability. Eleven government resources and two methods PDFs were downloaded. The copyrighted Black PDF remains in the instructor Dropbox folder; the public collection contains its summary and source links. The original Goldberg paper is linked from its abstract. These resources support the mHealth assessment and screening examples in M1–M3.

## Marketing Dialectics

[The categorized collection](15_Marketing_Dialectics/README.md) contains Kantian primary texts and scholarship, marketing ethics and evidence, industry cases, Hume and Smith on self-interest, and Confucian readings. The catalog identifies 41 source records, 35 downloaded files, versions, rights, reading scope, and nine full-work access gaps.

## AI Experimentation and Pricing

[Research and primary policy sources](16_AI_Experimentation_and_Pricing/README.md) support a Kantian case on AI-assisted A/B testing, personalized prices, commercial objectives, and customer consequences.

## PyStatlas Statistical Graphics

[A catalog of 61 examples and a module-specific guide](17_PyStatlas_Statistical_Graphics/README.md) support chart selection, interpretation, AI-assisted coding, and future static-wiki design. The source record distinguishes nine full script readings from metadata cataloguing.

## Conformal Prediction

[A focused guide and versioned notebook catalog](18_Conformal_Prediction/README.md) support demand intervals, segment coverage, complaint-label sets, and temporal revalidation. The course adaptations use original synthetic records and verified standard-library Python.

## AI Practice and Evaluation

[Selected Stanford CS193T activities](19_AI_Practice_and_Evaluation/README.md) motivate original exercises on source selection, evaluator reliability, and independent verification. The source record links public materials without republishing them. Full course Python, synthetic cases, and a practice lab accompany the notes.

## Clustering Optimization

[The clustering collection](23_Clustering_Optimization/README.md) preserves the e-means paper, pinned implementation documentation and licenses, o-means benchmark scope, and a catalog of six primary resources. Original executed CPU examples support the M4 extension; GPU methods remain advanced reading.

## Dose-Response Curves

[The dose-response collection](24_Dose_Response/README.md) links eight methodological and implementation resources, including nonlinear DML, doubly robust curves, hierarchical standardization, and continuous-DiD assumptions. The pinned MIT documentation preserves attribution; original executed course programs supply the examples.

## Spatial Networks and Retail Access

[The spatial-network collection](25_Spatial_Networks/README.md) records the city2graph review, pinned reference files, source licenses, and connections to retail access. [Original executed course programs](../03_Data_and_Code/Retail_Accessibility/README.md) separate graph reachability, map footprints, recorded restaurant availability, and customer behavior. The collection has its own `spatial-networks` catalog namespace.

## Anomaly Detection and Marketing Diagnosis

[The SHAD collection](26_Anomaly_Detection_and_Diagnosis/README.md) separates detecting an unusual pattern, locating implicated variables, interpreting an event, and choosing a response. It preserves the paper and selected repository files, with a source review covering timing, missingness, labels, and evaluation rules. Proposed retail, restaurant-availability, and mHealth applications connect to M2, M5, M7, M8, and M9. M7 §§7.29–7.30 now include [original executed Python and synthetic cases](../03_Data_and_Code/Anomaly_Diagnosis/README.md), with optional ungraded practice. Other module connections remain suggestions. The collection uses the `anomaly-diagnosis` catalog namespace.

## AI Inference Efficiency

[AI inference efficiency](27_AI_Inference_Efficiency/README.md) connects multi-token prediction to computational cost, component compatibility, and the unit of evaluation. The collection preserves the paper and nine pinned repository files, with a detailed source review and the implemented M7 §§7.31–7.32 comparison. The resource catalog uses the `inference-efficiency` namespace; model training and inference were not executed.

## Training Data Mixtures and Conditional Behavior

[The training-data collection](28_Training_Data_Mixtures/README.md) connects interactions between data sources to confounded features, regularization, conditional model evaluation, and evaluator validity. It preserves the paper and selected pinned repository files, with independently recomputed published aggregates. M7 §§7.33–7.35 contain [three executed course programs](../03_Data_and_Code/Training_Data_Mixtures/README.md), two TikZ figures, and a Session 11 comparison linked to M2, M3, M8, and M9. The collection uses the `training-data-mixtures` catalog namespace. No upstream model training or inference was executed.

## Synthetic Consumer Research

[The paper and pinned implementation review](29_Synthetic_Consumer_Research/README.md) connect product concept screening in M4 to text measurement in M5 and validation in M7. The guide distinguishes correlation attainment, response-distribution fit, and human purchasing outcomes, with six source-review arithmetic checks, two implemented course programs, ten independent course checks, and optional ungraded practice.

## Research Writing and AI-Assisted Coding

[The Suzuri review](30_Research_Writing_and_Coding/README.md) connects readable project files, source evidence, executable code, and independent checks. Nine pinned reference files support the assessment of export behavior, citation attachments, typesetting, and opt-in GitHub synchronization. An optional M1/M8 exercise and future wiki practices are proposed; no editor installation or new course requirement is introduced.

## Auxiliary Data and Bias Geometry

[The auxiliary-data collection](31_Auxiliary_Data_and_Bias_Geometry/README.md) connects M4 §4.24 research budgets to M7 §7.37 omitted-bias evaluation, with links in M3 and M6. Two complete programs, six independent checks, three TikZ figures, and optional ungraded practice separate feature comparisons from price bias and calculate cost at a common accuracy target. The paper's 74% and 32% savings remain attributed retrospective model calculations. The collection uses the `auxiliary-bias` catalog namespace.

## Graph Coarsening

[The GraCo review](32_Graph_Coarsening/README.md) examines network compression, aggregation weights, metric-dependent rankings, population restrictions, and label use. The collection preserves the CC BY paper and 21 pinned source files with their licenses, plus seven original arithmetic checks. [The implemented M5/M7 case](../03_Data_and_Code/Graph_Coarsening/README.md) adds two executed programs, nine independent checks, and optional practice. The source toolkit and GNN training remain unexecuted. The catalog namespace is `graph-coarsening`.

## Ontologies and Knowledge Representation

[The ontology review](33_Ontologies_and_Knowledge_Representation/README.md) connects explicit definitions and reasoning traces to data contracts, missing observations, attributed claims, and customer permissions. The implemented cancellation-record exercise appears in M1 §1.16 and M2 §2.25, with M5 §5.25 and M9 §9.19 connections, complete Python, and optional practice. The hosted revenue-definition case was checked; unlicensed application source is linked rather than copied. The catalog namespace is `ontology-representation`.

## Representation Evaluation

[The sparse-autoencoder review](34_Representation_Evaluation/README.md) connects aggregate reconstruction, feature stability, and decision-specific evaluation to M7, with M2/M4/M5/M9 applications. Thirteen licensed source files and saved-result tables accompany eight original source-review checks. The implemented M7 §§7.39–7.40 examples add two complete programs, six independent tests, and optional practice. Source models remain unexecuted. The catalog namespace is `representation-evaluation`.

## Agent Workflow Evaluation

[The survey and source review](35_Agent_Workflow_Evaluation/README.md) connect execution environments, context, tools, checks, and authority to an original mHealth coding exercise. The licensed paper is archived with attribution and a pinned source hash. The companion catalog is linked; no upstream code was executed.

## Representation Alignment

[Representation alignment](36_Representation_Alignment/README.md) connects Plato's Key and related research to original coordinate calculations and an executed mHealth text-classification comparison. The guide records source scope, rights, and the separation between internal neural states and locally fitted lexical features.

## Pricing Systems and Customer Choice

[The pricing-systems library](37_Pricing_Systems_and_Competition/README.md) contains six source records linking the Wendy's complaint, reporting, company statements, pricing research, and an agency argument. The source review preserves dates, jurisdiction, claim scope, and access limits. Three PDF reference copies remain in Dropbox only. Original course annotations, the synthetic model, and public links accompany M4, M8, and M9.

## Digital Usage and Inclusion

The [digital-usage library](38_Digital_Usage_and_Inclusion/README.md) archives the licensed article and supplement, pins the public release, and documents Census sources. Original calculations distinguish geographic activity from individual ability, reproduce the source example under two log conventions, and examine assistance and access.

## Statistical Inference and AI-Assisted Analysis

The [Fisher-R1 source collection](39_Statistical_Inference_and_AI/README.md) archives the licensed paper and a benchmark question, documents the inspected repository, and distinguishes answer agreement from statistical calibration. Original mHealth and store-randomization examples connect M1, M3, M6, and M9.

## Econometric Coding Workflows

[The coding-workflow collection](40_Econometric_Coding_Workflows/README.md) connects the November 2026 Galiani, López, and Sosa study to execution feedback, silent errors, prompt-effect scales, and costs. Three small CC0 aggregate tables support original Python exercises. The paper and complete replication release remain linked with their versions and rights.

## Statistical Claims, Household Burdens, and Agency

The [statistical-claims examples](41_Statistical_Claims_and_Decisions/README.md) connect repeated p-values, economic thresholds, equivalence, and a recurring data-center electricity case. M2 §2.28, M3 §3.19, M6 §§6.32–6.33, M8 §8.31, and M9 §§9.25–9.26 examine reported tables, measurement, causal interpretation, public reassurance, ontology, and household authority. Four complete Python programs and five original TikZ figures support the comparisons. Guided practice is optional and ungraded.

## AI-Augmented Learning

The [source review](43_AI_Augmented_Learning/README.md) connects alternative representations, embedded questions, and learning evaluation to original course applications. It identifies the paper version, later report, access scope, and rights. [Complete Python](../03_Data_and_Code/Learning_Design/README.md) and an [electricity lesson](../08_Wiki/pilot/README.md) support M1, M2, M6, and M9.

## Conflicts of Interest and Engagement

The [supplemental philosophy and evidence guide](15_Marketing_Dialectics/09_Conflicts_of_Interest/README.md) contains nine selected source records, including an unchanged CC BY 4.0 reward-learning article. It supports M9 §§9.45–9.49 and the synthetic feed example. Its count describes this supplement and must not be added to overlapping catalog counts as unique resources.

## Bad Controls and Project Exposure

[22 methods readings and 8 institutional sources](44_Bad_Controls_and_Project_Exposure/README.md) cover adjustment, selection, time-varying covariates, anticipation, synthetic controls, and phantom projects. The [case assessment](44_Bad_Controls_and_Project_Exposure/CASE_ASSESSMENT.md) distinguishes in-period evidence from subsequent reporting and identifies the records needed to assess actual donor exposure.

## Data, Truth, and Norms

The [categorized collection](45_Data_Truth_and_Norms/README.md) covers Thomasson, data epistemology, truth, inductive risk, critical interaction, undone science, classification, and household electricity evidence. The [electricity assessment](45_Data_Truth_and_Norms/ELECTRICITY_ASSESSMENT.md) separates verified collection, selective access, missing linkage, causal identification, and proposed disclosure rules.

The [relations and unity readings](45_Data_Truth_and_Norms/07_Relations_and_Unity/README.md) connect relational claims and truthmaking to data interpretation. The [marketing meta-analysis guide](45_Data_Truth_and_Norms/07_Relations_and_Unity/META_ANALYSIS.md) examines construct comparability, heterogeneous effects, and the decision population.

## Measurement, Evidence Standards, and Error Costs

The [historical guide](46_Measurement_and_Disciplinary_History/README.md) connects Cowles, disciplinary boundaries, the managerial turn in marketing, and the institutional authority of quantification. The [evidence-standards guide](47_Evidence_Standards_and_Error_Costs/README.md) develops conceptual engineering, inductive risk, heterogeneity, and asymmetric consequences of error. Eighteen historical records and twenty methodological, philosophical, and legal records identify inspection scope and contrary evidence. Seventeen new source PDFs remain local to Dropbox. A [complete synthetic Python example](../03_Data_and_Code/Evidence_Standards/README.md) compares conventional significance thresholds with expected-loss decisions and includes an editable Illinois-color figure.

## Statistical Virtues and Ontological Adequacy

The [16-source philosophical guide](48_Statistical_Virtues_and_Ontology/README.md) examines abstraction, the distinction between records and explanatory objects, institutional authority, value capture, and reasonable justification. M9 §§9.66–9.69 connects those arguments to the electricity, hierarchical-pooling, engagement, and restricted-data cases. The guide includes a serious empiricist reply and distinguishes full-text inspection from publisher summaries. Five new source copies remain local to Dropbox.

## Marketing Publications and Online Engagement

The [21-source guide](49_Online_Engagement_and_Agency/README.md) covers ten marketing and consumer-research papers, supporting economics evidence, three company documents, and a preliminary regulatory notice. It connects streaks, content sequences, uncertain rewards, gamification, and binge viewing to M5 §5.29 and M9 §§9.70–9.75. The [regret and collective-exit extension](49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md) adds measurement, revenue counterfactuals, and philosophical assessment in M5 §5.29.1, M8 §§8.2.4–8.2.5, and M9 §§9.46.1–9.46.2. Ten reference copies remain local to Dropbox; public annotations distinguish mechanisms, actual practice, explicit research citations, and evidence of harm.

## Chicago Price Theory and Moral Justification

The [13-source reading guide](50_Chicago_Price_Theory_and_Moral_Justification/README.md) connects price theory to willingness to pay, rational addiction, compensation, transaction costs, and enforcement errors. It distinguishes economic explanation from the premises required for a moral judgment. Seven newly retrieved PDFs remain local to Dropbox. M4 §4.32 and M9 §§9.76–9.82 provide the course applications.

## Modern Power Analysis and Harm Bounds

The [11-source collection](51_Modern_Power_and_Harm_Bounds/README.md) covers 2018–2026 work on panel power, staggered treatment, pre-trend equivalence, bias-aware inference, and synthetic-control uncertainty. Ten reference PDFs are stored locally; public files provide links, version metadata, and annotations. M6 §§6.47–6.51 and M9 §9.83 use reported electricity-price summaries to distinguish detection power from evidence excluding a specified burden.

## Data Governance and Research Integrity

[Corporate standing, responsibility, and maxims](45_Data_Truth_and_Norms/06_Corporate_Standing/README.md) and the [replication collection](52_Research_Integrity_and_Replication/README.md) connect M2 measurement checks to M9 ethical arguments. The [public Python example](../03_Data_and_Code/Research_Integrity/README.md) analyzes an openly licensed challenged artifact, with complete source code in the notes.

## Evidence, Claims, and Decisions

[Evidence Governance](53_Evidence_Governance/README.md) reviews a pinned repository protocol and its validator. The original course example distinguishes preserved records, supported claims, and justified decisions, using eight constructed claims about a reported electricity-price estimate. The curated catalog entry is EG01. Upstream source is linked without redistribution.

## Tobacco Advertising and Consumer Agency

[Historical readings and case evidence](56_Tobacco_Advertising_and_Consumer_Agency/README.md) connect archived ads, company records, and national lung-cancer mortality to the main methods and philosophical arguments across the course.

## Grubhub and Consumer Agency

[Folder 57](57_Grubhub_and_Consumer_Agency/README.md) connects the complaint, entered order, current observations, and philosophical readings to a complete case with reproducible code.

## Abstraction, Institutions, and Explanation

[The reading collection](58_Abstraction_Institutions_and_Explanation/README.md) connects the discipline of abstraction to electricity-cost interpretation and heterogeneity methods. Thirty-nine records cover conceptual engineering, Nike’s channel strategy, induction, the theoretical essay, and its symposium, measurement validity, institutional evidence, inverse power, and reasons for action. Twenty-five new files supplement nine existing course copies; five records lack a local full text. The [case comparison](58_Abstraction_Institutions_and_Explanation/CASE_COMPARISON.md) and [25-minute discussion](58_Abstraction_Institutions_and_Explanation/DISCUSSION.md) ask what each additional variable, model component, or institutional record contributes.

## Public Promises about Analytics

[The public-claims collection](58_Abstraction_Institutions_and_Explanation/PUBLIC_ANALYTICS_CLAIMS.md) compares 18 selected sources, their speakers, qualifications, and incentives. It connects the Nike chronology to forecast validation and moral justification. The separate register overlaps the core abstraction catalog at PUB12/N02.

## Benchmark Assumptions and Evaluation Procedures

The [DeepInfer guide](27_AI_Inference_Efficiency/DEEPINFER.md), catalog record IE05 in the `inference-efficiency` namespace, connects conditional token rates, repeated questions, preserved outputs, runtime configuration, and structured-output validity. Ten unchanged source files are retained locally. The [course example](../03_Data_and_Code/Inference_Efficiency/README.md#fixed-responses-and-evaluation-rules) uses authored responses and independent checks, with no upstream execution.

## Calibration and Study Comparability

[Conditional belief calibration](41_Statistical_Claims_and_Decisions/PVALUE_CALIBRATION.md) and [electricity-study comparability](41_Statistical_Claims_and_Decisions/STUDY_COMPARISON.md) connect p-values, source estimands, functional forms, and household burdens. The source records are in that folder’s catalog; original course calculations accompany M6 §§6.32.1 and 6.33.4.

## Causal Information and Individual Harm

[Collection 55](55_Identification_and_Consumer_Protection/CAUSAL_DESCRIPTION_GAP.md) adds the causal description gap and six related primary readings. M2, M6, M7, and M9 examine treatment versions, unresolved individual harm, benchmark validity, and the justification of action. The same guide is indexed as CDG01 in the curated catalog and `causal-description-and-individual-harm` in the additional catalog; these are overlapping entries.

## Pricing Rules and Justification

The [pricing review](50_Chicago_Price_Theory_and_Moral_Justification/UNJUST_PRICES.md) connects *Unjust Prices* to related philosophical, economic, behavioral, and research-ethics work. Source-specific reading scopes accompany the catalog. The course applications examine comparable offers, experimental alternatives, welfare criteria, and reasons owed to affected customers.

## Mohist Dialectics and Marketing Science

The [Mohist collection](59_Mohist_Dialectics/README.md) contains a public dialectics supplement and related literature, with a course synthesis and optional discussion. The [Marketing Science collection](60_Marketing_Science_Scanlon_2020_2025/README.md) supplies a 2020–2025 inventory, access records, and 50 cases in the Scanlonian Audit. Download and reading statuses are separate.

## Scanlonian Audit and Student Workflow

The [50-paper Scanlonian Audit](../01_Resources/60_Marketing_Science_Scanlon_2020_2025/SCANLONIAN_AUDIT.md) records source evidence, personal objections, strongest defenses, and revision conditions. The [student LLM instructions](../01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_WITH_LLM.md) and [report template](../01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_TEMPLATE.md) support independent assessments. The [editable TikZ workflow](../06_Lecture_Notes/figures/M09_scanlonian_audit.md) maps the process. These resources add no graded requirements or assessment-specific AI permissions.

## Philosophy and Consumer Research

M9 §9.1.1 and Sessions 1–2 connect philosophy in and of consumer research to construct definitions, evidence, and reasons for action. The [source synthesis](../01_Resources/61_Philosophy_and_Consumer_Research/PHILOSOPHY_AND_MARKETING_DIALECTICS.md) includes the strongest methodological replies and qualifications to the focal review. The optional cancellation discussion uses existing activity time; grading and meeting allocations remain unchanged.

## Pricing Accounts Across Audiences

The [pricing-interview guide](42_Qualitative_Evidence/PRICE_SETTING_INTERVIEWS.md) connects the NY Fed study, earnings-call research, and data as artifacts. Its [source register](42_Qualitative_Evidence/price_setting_sources.json) distinguishes acquired full texts, selected passages, abstracts, and access gaps. Downloaded reference copies are local only.

## Metrics and Consumer Harm

[The reading guide](48_Statistical_Virtues_and_Ontology/METRICS_AND_CONSUMER_HARM.md) connects the recurring measurement failures in *The Tyranny of Metrics* (Muller, 2018, pp. 23–25) and “juking the stats” in *The Wire* to the institutional use of a hierarchical detection rule. It preserves the stronger defense of pooling, actual false flags, and matched calibration. Reading scope is limited to the supplied pages, selected publisher-introduction passages, and the hosted creator-interview transcript.

## Economic Models, Evidence, and Policy Authority

M1 §1.24.2, M6 §6.59.2, and M9 §9.94.6 distinguish conditional results, empirical applicability, and reasons for a policy. The [paired source assessment](../01_Resources/48_Statistical_Virtues_and_Ontology/ECONOMICS_AND_SCIENTIFIC_RIGOR.md) compares the economics-teaching essay with public primary sources on money creation, minimum wages, and trade. Sessions 1, 10, and 14 use the comparison within existing discussion time. The [optional LLM exercise](../07_Labs/Evidence_Standards/ECONOMIC_MODELS_AND_POLICY.md) requires the strongest qualifying passage, a revised criticism, and a Scanlonian comparison of feasible rules. Its five phases fit Session 14's existing 25-minute activity after preparatory reading; grading and meeting allocations are unchanged.
