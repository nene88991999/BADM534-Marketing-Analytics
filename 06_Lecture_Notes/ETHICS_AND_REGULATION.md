# Ethics and Regulation in Marketing Analytics

Marketing decisions affect customers' information, access, time, money, and ability to choose. A commercial metric captures only some of these consequences. Evaluate the action, the customer outcome, and the relevant legal obligation separately, then explain how each affects the decision.

## Connections Across the Course

Marketing Dialectics begins in Session 1 on January 20 and receives substantial foundational coverage in Session 2 on January 27. Students examine claims, factual and normative premises, customer agency, role responsibilities, and reasonable rejection before applying later analytical methods. Session 14 develops advanced applications to AI, public claims, and regulation. The opening reading route is M9 §§9.1–9.4, §9.11, and §9.30.

| Module | Decision and Analytical Question | Notes | Sessions |
| --- | --- | --- | --- |
| M1 | Which customer fields are needed, and where may an AI coding tool process them? | [1.11: Customer Data and the Coding Environment](modules/M01_Marketing_Analytics_and_Python.md#111-customer-data-and-the-coding-environment) | 1 |
| M2 | Whose behavior disappears when a cleaning rule excludes observations? | [2.18: Sample Restrictions and Customer Representation](modules/M02_Customer_Data_and_Visualization.md#218-sample-restrictions-and-customer-representation) | 2–3 |
| M3 | Does the evidence support the claim customers will understand? | [3.13: Regression Evidence and Advertising Claims](modules/M03_Regression.md#313-regression-evidence-and-advertising-claims) | 4 |
| M4 | Does a higher lifetime value arise from useful service or difficulty leaving? | [4.15: Retention, Customer Value, and Choice](modules/M04_Conjoint_Segmentation_and_CLV.md#415-retention-customer-value-and-choice) | 5–6 |
| M5 | Does generated language summarize an experience or invent one? | [5.13: Review Provenance and Generated Language](modules/M05_Text_Social_and_Network_Analysis.md#513-review-provenance-and-generated-language) | 7 |
| M6 | What does an experiment optimize, and which customer consequences does it measure? | [6.17: Experimental Objectives and Customer Outcomes](modules/M06_Causal_Inference_and_Experiments.md#617-experimental-objectives-and-customer-outcomes) | 9–10 |
| M7 | Who receives a consequential offer after the delivery algorithm operates? | [7.19: Prediction, Delivery, and Access](modules/M07_Prediction_and_Machine_Learning.md#719-prediction-delivery-and-access) | 11–12 |
| M8 | How do adaptive choice procedures affect profit and customer value, and which rules cover the action? | [8.14–8.15: Retention and Regulatory Scope](modules/M08_Current_Topics_and_Integrated_Decisions.md#814-retention-procedures-profit-and-customer-value) | 13–15 |

## Primary Sources and Their Scope

The entries below were checked on November 2, 2026. Their dates and legal status matter to interpretation. Recheck the source when using it for a later business decision.

| Source | Status and Scope | Consequence for an Analysis |
| --- | --- | --- |
| [FTC Policy Statement Regarding Advertising Substantiation](https://www.ftc.gov/legal-library/browse/ftc-policy-statement-regarding-advertising-substantiation) | Agency policy describing the reasonable-basis requirement for objective advertising claims. Express and implied claims matter; support must exist before dissemination. | Match the evidence to the claim, product, population, and consequences. Predictive fit alone does not establish a causal product benefit. |
| [FTC Consumer Reviews and Testimonials Rule: Questions and Answers](https://www.ftc.gov/business-guidance/resources/consumer-reviews-testimonials-rule-questions-answers) | Agency guidance on the rule, effective October 21, 2024. Provisions address specified conduct involving false reviews, testimonials, incentives, suppression, and influence indicators. Knowledge conditions differ by provision. | Preserve actual experience and provenance. Mere hosting is treated differently from business creation or purchase of fake reviews. AI use alone does not determine whether a testimonial is false. |
| [FTC Rule on Unfair or Deceptive Fees: Frequently Asked Questions](https://www.ftc.gov/business-guidance/resources/rule-unfair-or-deceptive-fees-frequently-asked-questions) | Agency guidance on the rule effective May 12, 2025, covering live-event tickets and short-term lodging. | Define the covered transaction and required price components. This rule's sector coverage does not establish an identical price-display rule for every retailer. |
| [FTC Negative Option Rule ANPRM Announcement](https://www.ftc.gov/news-events/news/press-releases/2026/03/ftc-seeks-public-comment-response-advance-notice-proposed-rulemaking-regarding-negative-option) | March 2026 advance notice seeking input on possible amendments. It refers to the vacated 2024 rule. The notice itself does not adopt replacement obligations. | Keep proposals separate from operative obligations. Examine current federal and applicable state sources before assessing a subscription process. |
| [United States v. Meta Platforms, Inc.](https://www.justice.gov/crt/case/united-states-v-meta-platforms-inc-fka-facebook-inc-sdny) | DOJ case record for a housing-advertising settlement approved June 27, 2022, resolving Fair Housing Act allegations about targeting and delivery. | Assess actual delivery as well as advertiser-selected audiences. The case concerns housing access and does not establish the same legal standard for every marketing model. |

## A Retention-Procedure Case

A firm compares direct renewal with optional interactions before the same final offer. In the synthetic example, renewal probabilities are 0.10, 0.20, and 0.60. Firm margin is 11 dollars per renewal, and the customer loses 10 dollars from a renewal under the imposed preference ordering. Relative to direct choice at 0.20, selecting the 0.60 procedure increases expected firm profit by 4.40 dollars and lowers expected customer value by 4 dollars per eligible customer. Combined surplus rises by 0.40 dollars. The aggregate gain therefore coexists with a distributional loss.

These conclusions require the stated stakes and stable probabilities. A measured renewal increase alone does not identify customer value. Evaluate informed willingness to continue, cancellation completion, elapsed time, subsequent charges, and the ability to refuse optional interaction. The [complete calculation](../03_Data_and_Code/Lecture_Examples/retention_welfare.py), [aggregate table](../03_Data_and_Code/Lecture_Examples/retention_welfare.csv), and [TikZ figure](figures/M08_retention_welfare.tex) reproduce the imposed comparison.

## Discussion and Applied Work

For a proposed marketing action, identify the customer population, the information available, and the commercial objective. Describe the customer's feasible choices and the consequences outside that objective. Select a benchmark, a customer outcome, and a measurement horizon. Then identify the jurisdiction, covered conduct, effective date, and authority of the relevant primary source. A proposed assessment or discussion exercise does not establish an assignment requirement or grade weight.

## Incorporating New Material

New references should change the relevant method, example, figure, or coding check wherever the argument applies. Update the affected module notes and session companions together, then update the [session plan](../05_Slides/SESSION_PLAN.md), syllabus planning documents, and [resource integration map](RESOURCE_INTEGRATION.md). Check legal propositions against primary sources and record status and scope. Incorporate the instructor's own ideas directly into course explanations without naming, citing, linking, or uploading the underlying papers.

## Pricing Communication and the Scope of Evidence

M8 §8.16 and Session 14 connect the earnings-call case to operational pricing rules and customer outcomes. The [FTC January 2025 staff research summaries](https://www.ftc.gov/system/files/ftc_gov/pdf/p246202_surveillancepricing6bstudy_researchsummaries_redacted.pdf), pp. 1–3, concern US intermediary tools. Status: research publication under Section 6(b); no rule effective date. Checked November 2, 2026. The document supplies no finding against firms in the teaching corpus.

The [February 27, 2024 Wendy's statement](https://www.wendys.com/blog/wendys-digital-news-update) supplies a company clarification date for M6 §6.18. Its assertions establish what the company communicated, with realized practices and outcomes requiring separate evidence. No causal effect or broader legal status is inferred from that event.

## Cancellation Policy and Consumer Agency

Checked November 5, 2026. The [official source record](../01_Resources/13_Consumer_Agency_and_Recent_Research/Policy/README.md) adds the July 2025 Eighth Circuit vacatur, February 2026 FTC recodification, March 2026 advance notice, October 2026 information-collection notice, ROSCA, California's strengthened Automatic Renewal Law, and New York City's rule effective October 1, 2026. Each entry preserves jurisdiction, scope, instrument, and date. M8 §8.19 and Session 14 distinguish operative obligations from proposals and connect cancellation completion to customer intent.

The [literature codebook](../03_Data_and_Code/Consumer_Agency_Literature/CODEBOOK.md) separates reported concerns, inferred dual use, protective mechanisms, and missing evidence. Clusters describe selected papers. University affiliation communities describe shared publications and cannot establish institutional intent or a rate of agency erosion.

## Marketing Dialectics and Environmental Claims

M9 §§9.8 and 9.10 separate regulatory findings, philosophical evaluation, and the institutional burden of substantiating an interested claim. UK ASA rulings on Shell dated [June 7, 2023](https://www.asa.org.uk/rulings/shell-uk-ltd-g22-1170842-shell-uk-ltd.html) and [April 9, 2025](https://www.asa.org.uk/rulings/shell-uk-ltd-g24-1248246-shell-uk-ltd.html) were checked November 6, 2026. The first upheld the overall-environmental-impression issue while rejecting a separate electricity issue; the second did not uphold the complaint about a different ad with qualifying context. These are decisions on specific communications, not statutes with a general effective date. The 2025 ruling expressly applies the code wording relevant to the earlier complaint. The [resource guide](../01_Resources/15_Marketing_Dialectics/04_Industry_and_Regulation/README.md) retains source links and local snapshots.

## AI Experimentation and Personalized Pricing

M6 §6.21, M8 §8.20, and M9 §§9.14–9.18 examine commercial outcomes, customer surplus, and Kantian duties separately. The [primary policy record](../01_Resources/16_AI_Experimentation_and_Pricing/02_Policy/README.md), checked November 6, 2026, covers the FTC August proposal and October inquiry, New York's existing disclosure law, pending surveillance-pricing legislation, and price-gouging scope. The paper review preserves explicit safeguards and distributional findings that constrain criticism.

## Intervention Intensity and Customer Judgment

M8 §8.22 compares known synthetic revenue, profit, and complaint-constrained choices. M9 §9.18.1 distinguishes that optimization from justification of the marketing practice, including consent, truthful communication, and effective refusal. The assumed complaint response and 3% cap have no legal or ethical authority. This extension makes no new claim about the status of a regulation.

## Feasible Alternatives and Service Priorities

M8 §8.23 and M9 §9.18.2 connect [retail accessibility](../03_Data_and_Code/Retail_Accessibility/README.md) to customer purposes, service reliability, and the firm's choice of objective. Equal store-availability rates can accompany different population-access gains. The five-minute threshold, population weights, and profit gains are imposed teaching inputs. Kantian and Confucian reasoning supplies questions about maxims, respect, and conduct; the numerical threshold creates no ethical or legal safe harbor. The observed restaurant comparison contains no causal evidence about customer substitution or consumer harm.

## Evidence for Meaningful Customer Choice

M7 §§7.33–7.35 and M9 §9.18.3 use [training mixtures and conditional service outcomes](../03_Data_and_Code/Training_Data_Mixtures/README.md) to examine claims about customer protection. A fixed synthetic roster has identical aggregate resolution across two versions while cancellation outcomes deteriorate. Kantian respect for customer ends and Confucian responsibilities of service support evaluating consequential contexts directly. The published training experiments identify conditional model behavior under specified conditions; they provide no finding about a firm's intention, legal liability, or prevalence of commercial misconduct.

## Synthetic Personas and Consumer Representation

M9 §9.18.4 examines the authority a firm assigns to generated accounts of customer preferences. Kantian respect directs attention to actual people's purposes and opportunities for judgment. Confucian trustworthiness requires an accurate account of whose responses support the claim and responsible engagement with contrary evidence. M4 §4.23 and M5 §5.23 supply synthetic examples in which ranking, anchors, and aggregation alter the decision. These calculations establish measurement distinctions and do not identify a firm's motives.

The [source assessment](../01_Resources/29_Synthetic_Consumer_Research/SOURCE_REVIEW.md) distinguishes generated purchase-intent ratings from human preferences, observed purchases, and consent. Session 14 uses five minutes within its existing philosophical discussion for consumer representation. This addition makes no new legal-status claim.

## Agent Authority and Customer Requests

M9 §9.20 distinguishes technical permissions, company authority, customer authorization, and ethical justification. The cancellation example connects a firm-directed retention condition to Kantian respect for the customer’s reasons and Confucian attention to a service’s role. Session 14 incorporates the discussion within its existing definitions and permission block. This is a philosophical application; it introduces no new claim about a jurisdiction’s legal requirements.

## Model Agreement and Independent Reasons

M9 §9.21 distinguishes shared model representations, independent factual support, customer purposes, and justification for a marketing action. The mHealth reference categories in M5 §5.26 and M7 §7.43 measure agreement with recorded source labels. Their reproducibility does not establish nutritional correctness or permission. The philosophical application extends the existing Kantian and Confucian discussion without adding a legal claim.

## Shared Pricing Systems and Competition

M8 §8.28 and M9 §9.22 examine the November 23, 2026 complaint in Garcia v. The Wendy's Company and NCR Voyix Corporation, No. 8:26-cv-04886-LKG (D. Md.). The pleading alleges Sherman Act Section 1 price fixing and unlawful information exchange. The [source record](../01_Resources/37_Pricing_Systems_and_Competition/SOURCE_REVIEW.md), checked November 25, distinguishes those allegations, the 2022 NCR announcement, the 2024 Wendy's clarification, and a March 2024 DOJ/FTC submission in a separate hotel-pricing case. The submission is a litigation argument, with no effective date as a new rule or holding about Wendy's. The live docket was inaccessible, so later filings were not independently verified.

[M4 §4.26](modules/M04_Conjoint_Segmentation_and_CLV.md) separates changes in demand information from changes in pricing objectives using an original synthetic market. Exact profits and consumer surplus are conditional model results. Ethical evaluation concerns truthful explanation, customers' purposes and alternatives, and the responsibilities attached to pricing authority.

## Digital Usage, Assistance, and Customer Choice

M8 §8.29 and M9 §9.23 examine the difference between offering assistance and imposing a digital channel. The [geographic usage case](../03_Data_and_Code/Digital_Usage/README.md) supplies area-level context. It supplies no individual ability, consent, or customer-service outcome. Kantian critique examines the inference from geographic activity and the authority claimed over a person; Confucian role responsibilities motivate responsive service while preserving correction and customer choice. The proposed assistance evaluation introduces no new legal claim or graded requirement.

## Statistical Evidence and Advertising Claims

M9 §9.24 examines a joint test of consumer-credit advertising coefficients and the premises needed to infer customer benefit. Kantian respect for judgment and refusal and Confucian responsibilities in a relationship of reliance connect the statistical claim to comprehension, repayment burdens, and customer reasons. The benchmark's reference p-value is not presented as a course-replicated empirical finding. M1, M3, and M6 supply separate checks of statistical design and reporting. This addition makes no new legal or policy-status claim.

## Coding Competence and Responsibility

M1 §1.19 and M9 §9.24 connect correct numerical implementation to responsibility for the chosen question and customer-facing action. M7 §7.46 examines errors in customer allocation that preserve aggregate activity. M8 §8.30 separates hypothetical monetary losses from the justification of customer treatment. The [coding-workflow evidence](../01_Resources/40_Econometric_Coding_Workflows/README.md) supplies no new legal proposition or autonomous welfare judgment.

## Statistical Claims and the Ethics of Public Reassurance

The [resource and claim assessment](../01_Resources/41_Statistical_Claims_and_Decisions/README.md) connects Lakens’s inference guidance with the data-center electricity paper. M2 §2.28 distinguishes average prices, household incidence, and ownership categories. M3 §3.19 simulates repeated p-values; M6 §§6.32–6.33 compare detection with profit and reconstruct power, bounds, subgroup tests, sales mechanisms, and residual arithmetic. M8 §8.31 evaluates public communication. M9 §§9.25–9.26 develop equivalence, ontology, reasons, authority, Kantian duties, and Confucian trustworthiness. Four full Python listings and five editable Illinois-color figures accompany the notes. Sessions 4, 9, and 14 add eleven slides within existing allocations. The case distinguishes verified academic coverage from unverified company dissemination, demonstrated interpretation problems from replication questions, and possible harm from established consequences.

## Logical Assessment and Inverse Power

M6 §6.34 develops the inverse-power approach (Andrews, 1989) with specified alternatives, nuisance parameters, and directional sensitivity. M9 §9.27 reconstructs the electricity arguments through premises, counterexamples, measurement, extrapolation, and household authority. The [argument record](../01_Resources/41_Statistical_Claims_and_Decisions/ARGUMENT_ASSESSMENT.md) links claims to evidence and repairs. Two complete Python examples and two editable TikZ figures support the discussion. Sessions 9 and 14 use selected examples within existing meeting allocations; extended calculations remain optional ungraded practice.

## Project Costs and the Scope of Customer Protection

The institutional example distinguishes operating entry from requests, investment, cancellation, and allowed recovery. The [source record](../01_Resources/41_Statistical_Claims_and_Decisions/INSTITUTIONAL_ASSESSMENT.md) identifies Ohio Power's July 23, 2025 tariff effective date and the February 17, 2026 FERC concurrence's federal transmission scope. A commissioner's reasoning, an operator's service terms, and reported customer protection are distinct evidence. These sources motivate investigation; they do not establish contracts, contamination, or household harms in the paper's historical sample. M6 §6.35 and M9 §9.27.6 connect enforceable obligations to cost incidence and opportunities for review.

## Stakeholder Reasons and Public Communication

M9 §§9.28–9.32 evaluates proposed duties through Scanlonian reasonable rejection and distinct stakeholder theories. These are philosophical arguments, not newly established legal requirements. The hypothetical university-branded headline remains separate from the verified HBS coverage. The [communication record](../01_Resources/41_Statistical_Claims_and_Decisions/PUBLIC_COMMUNICATION_AND_PUBLICATION.md) distinguishes public evidence, institutional hypotheses, and publication remedies.

## Utility Disclosures and Qualitative Substantiation

M5 §5.27 and M9 §9.33 connect public assurances to disclosed recovery mechanisms, household allocation, and the strongest contrary evidence. [The source register](../03_Data_and_Code/Utility_Cost_Recovery/sources.json) records date and provenance. Evergy's November 2026 release describes a request conditional on approval. The February 2025 NJBPU announcement reports a certified auction and a fixed-use price illustration, not household microdata or a data-center causal decomposition. Coding procedures and methodological references are in the [qualitative guide](../01_Resources/42_Qualitative_Evidence/README.md).

## U.S. Antitrust, Pricing, and Individual Reasons

The [antitrust source guide](../01_Resources/16_AI_Experimentation_and_Pricing/ANTITRUST_AND_REASONS.md), checked November 26, 2026, covers Sherman Act agreement and monopolization requirements, Robinson–Patman scope, antitrust injury, and damages tied to a liability theory. M9 §§9.38–9.39 connect those institutions to Scanlonian reasons and evidentiary safeguards. The RealPage documents are identified as allegations and proposed terms; the separately entered Greystar judgment is dated March 2, 2026. None establishes unlawful conduct by a researcher or by all users of pricing analytics. M9 §9.37 includes the INFORMS terms footnote and an argument about access to independent scrutiny.

## Logical Support and Ethical Justification

M9 §9.40 connects validity and premise support to the existing Scanlonian evaluation of pricing and public reassurance. M1 §1.20 introduces the five-step exercise; M4 §4.29 and M6 §6.38 supply exact numerical constructions. Students distinguish a supported criticism from a stronger accusation and identify evidence or reasons that would change either conclusion. The [logic guide](../01_Resources/15_Marketing_Dialectics/08_Logic_and_Analytical_Arguments/README.md) records the primary readings. These additions make no new legal claim or change to the recorded status of any policy.

[M9 §§9.41–9.43](../06_Lecture_Notes/modules/M09_Marketing_Dialectics.md) distinguish acknowledged epistemic limits from unknown unknowns and assess interpretations through an ontological spectrum. Electricity reassurance, personalized pricing, and cancellation connect to limits of cognition (Kant, 1781/1787), observational justification (Sellars, 1956), critical realism (Bhaskar, 2007), intentionality (Husserl, 1970), and normative reasons (Scanlon, 2009). Publication selection toward tractable questions remains a hypothesis separate from verified evidence of selection by result strength. Session 14 uses selected cases within its existing discussion blocks; the extended comparisons are optional practice.

## Conflicts of Interest, Judgment, and Engagement

M9 §§9.45–9.49 separates commercial adversity, a duty-based conflict, demonstrated bias, and wrongdoing. Valsan, the Institute of Medicine, Cain and coauthors, Lovett and Pettit, Balkin, and Khan and Pozen support distinct parts of the analysis; [the source guide](../01_Resources/15_Marketing_Dialectics/09_Conflicts_of_Interest/README.md) records scope. The fiduciary debate is normative and legal scholarship, not a statement of a universal current legal duty. The infinite-scroll case separates behavioral reward learning, neuroscience, economic self-control evidence, and clinical claims. The numerical comparison is entirely synthetic. Public-reassurance criticism does not assert an undocumented author motive or financial relationship.

## Research Design and Household Exposure

M9 §9.50 connects Scanlonian reasons to the population excluded by a convenient dataset. M6 §§6.41–6.42 distinguish zero operating additions from zero project exposure and preserve offsets and negative cases. The [source assessment](../01_Resources/44_Bad_Controls_and_Project_Exposure/CASE_ASSESSMENT.md) records the 2023 cancellation, 2025 risk discussion, and Ohio Power tariff approved July 9, 2025 and effective July 23, 2025. The tariff applies in that utility’s service territory. Its current operator page was checked November 26, 2026; no national rule or confirmed historical household loss is inferred.

## Disclosure, Truth, and Household Reasons

M9 §§9.51–9.54 distinguish semantic, epistemic, procedural/legal, and moral norms. The [source assessment](../01_Resources/45_Data_Truth_and_Norms/ELECTRICITY_ASSESSMENT.md) records household expenditure data already published by EIA, restricted access, customer-authorized sharing, and contract confidentiality described in January 2026 correspondence. U.S. Senate S. 5640, introduced September 30, 2026, proposes federal electricity and household-cost reporting; only the introduced text was verified on November 26, 2026. No operative duty, enactment, or effective date is asserted. The course’s Scanlonian argument concerns proportionate scrutiny and qualified public claims, with privacy protections and feasible access alternatives.

## Evidentiary Standards and the Costs of Error

M6 §§6.44–6.45 and M9 §§9.56–9.59 distinguish an inquiry, proportionate temporary protection, and a remedy. The [source collection](../01_Resources/47_Evidence_Standards_and_Error_Costs/README.md) records the error-cost debate and inductive-risk argument. A conditional philosophical criticism of an institutional standard establishes no empirical finding of deliberate manipulation or unlawful conduct.

United States merger guidance considers the totality of evidence, including documents, testimony, economic evidence, and structural presumptions ([DOJ and FTC, 2023, overview](https://www.justice.gov/atr/merger-guidelines/overview) and [§4.1](https://www.justice.gov/atr/merger-guidelines/tools/sources-of-evidence)). Checked November 27, 2026. These guidelines describe agency practice, are nonbinding, and create no independent effective-date duty for the classroom's hypothetical safeguards. Merger review concerns prospective threats to competition; other causes of action retain their separate elements. The existing [legal crosswalk](../01_Resources/16_AI_Experimentation_and_Pricing/ANTITRUST_AND_REASONS.md) distinguishes markups, price gouging, competition claims, and moral objections. The synthetic loss threshold is illustrative and does not replace applicable law.

## Online Engagement and Preliminary Design Findings

The [European Commission notice of February 6, 2026](https://digital-strategy.ec.europa.eu/en/news/commission-preliminarily-finds-tiktoks-addictive-design-breach-digital-services-act), checked November 27, 2026, records preliminary DSA findings concerning TikTok's design and risk mitigation. Its scope includes infinite scroll, autoplay, notifications, and recommendations, with attention to minors and vulnerable adults in the EU. The notice expressly leaves the investigation's outcome open. It is not a final liability determination, a new generally applicable ban, or an instrument establishing a new effective date.

M9 §§9.70–9.75 and Sessions 7 and 14 connect this dated record to [marketing mechanisms and industry cases](../01_Resources/49_Online_Engagement_and_Agency/README.md). Research findings, company disclosures, clinical claims, legal status, and philosophical justification retain distinct evidentiary roles. No claim links the regulatory finding causally to one of the selected academic papers.

## Price Theory, Rights, and Error Costs

M9 §§9.76–9.82 examines the moral premises connecting demand, monetary valuation, and institutional decisions. The [source guide](../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/README.md) includes historical common-law and antitrust arguments (Posner, 1980; Easterbrook, 1984). These sources explain normative positions and supply no new statement of current law. Moral judgment, an investigation threshold, and a legal violation require distinct premises. The current U.S. legal scope remains in the [antitrust record](../01_Resources/16_AI_Experimentation_and_Pricing/ANTITRUST_AND_REASONS.md).

## Power, Harm Margins, and Public Reassurance

M9 §9.83 links the electricity-price comparison to reasons owed to exposed households. The categorical four-developer reassurance in [HBS coverage](https://www.library.hbs.edu/working-knowledge/blaming-data-centers-for-higher-electric-bills-its-not-that-simple) exceeds what a zero-effect nonrejection establishes (Kost, 2026). M6 §§6.47–6.51 reconstruct six price-margin comparisons from the reported tables. The [source and verification guide](../01_Resources/51_Modern_Power_and_Harm_Bounds/README.md) records methods, versions, and execution scope.

The criticism concerns the specified price margins and the extension from a utility-average outcome to household harmlessness. It makes no finding of realized household injury, author intention, or legal liability. Requests for evidence and reversible safeguards require reasons appropriate to their burdens; they need not share the threshold for a final penalty.

## Research Responsibility for Unsupported Reassurance

M8 §§8.31–8.31.1 establish the inferential defects using the paper's reported estimates and the verified HBS statement. M9 §9.83 defends correction as an obligation to affected households under principles of truthful communication and reasonable justification. The claim assessment distinguishes a demonstrated reporting or interpretation error from intention, actual policy reliance, and realized injury. The [public-communication guide](../01_Resources/41_Statistical_Claims_and_Decisions/PUBLIC_COMMUNICATION_AND_PUBLICATION.md) records the comparison.

## Confidentiality, Responsibility, and Research Integrity

Checked November 27, 2026. The Kilts NielsenIQ materials are public access policies and advisory guidance, not legislation or an inspected executed contract. The [source assessment](../01_Resources/45_Data_Truth_and_Norms/06_Corporate_Standing/KILTS_CASE.md) records the distinction and dated provisions. The moral evaluation concerns corporate standing, justified restrictions, and affected people's opportunities to challenge a claim.

The [replication collection](../01_Resources/52_Research_Integrity_and_Replication/README.md) distinguishes journal notices, investigator claims, author responses, and independent course calculations. The signing article is retracted (2021); the self-concept article has the inspected expression of concern (2024); the deadlines article is retracted (2026). No personal fabrication finding is inferred from coauthorship, an unsuccessful replication, or a retraction. M9 §§9.65.7–9.65.8 and §9.84 connect these statuses to duties of care, maxims, and correction.

## Subscription-Fee Salience

M4 §4.15 and M9 §§9.7.1–9.7.3 distinguish current membership benefits from pressure to justify a past payment. The case evaluates the managerial recommendation in (Iyengar, Park, and Yu, 2022, p. 1116), with a separate synthetic spending comparison. Sessions 6 and 14 connect lifetime value to Kantian respect, the member’s reasons for objection, and feasible messages supporting prospective judgment. This is an ethical assessment; it establishes no legal violation or observed welfare loss. [Source Review](../01_Resources/15_Marketing_Dialectics/10_Personalization_and_Consumer_Autonomy/README.md) | [Code and Outputs](../03_Data_and_Code/Sunk_Cost_Salience/README.md)

## Identification and the Burden of Uncertainty

M6 §6.58 and M9 §9.89 examine what causal findings establish about individual burdens, common policy requirements, and justified action. The [critical review](../01_Resources/55_Identification_and_Consumer_Protection/MIXTAPE_REVIEW.md) connects the unity argument and data artifacts to reasonable rejection, retaining the source's methodological defenses. These are philosophical arguments and synthetic constructions; they introduce no new legal claim or measured effect on readers.

M6 §§6.52–6.55 and M9 §9.86 distinguish standards for a causal assertion, a protective decision, and opening an investigation. The Mixtape crosswalk attributes methodological teachings to their edition and treats the additional rules for institutional action as separate premises. Original synthetic comparisons identify a conditional precision cost, sparse-control power loss, and a necessary case in which flexible comparisons recover harm concealed by pooling. The household exercise uses the source and negative-case procedures in M5 §5.27; it makes no new finding about the historical panel or legal authority to compel records. [Sources](../01_Resources/55_Identification_and_Consumer_Protection/README.md) | [Code](../03_Data_and_Code/Identification_and_Protection/README.md)

## Grubhub Fee Disclosure and Cancellation

The [December 31, 2024 stipulated order](https://www.ftc.gov/system/files/ftc_gov/pdf/013_2024-12-31_grubhub_stipulated_order.pdf), N.D. Illinois case 1:24-cv-12923, imposes additional-fee disclosure and cancellation obligations in sections I and VI. Finding 4 records neither admission nor denial of the allegations apart from jurisdictional facts. The [April 16, 2026 food-delivery fees notice](https://www.federalregister.gov/documents/2026/04/16/2026-07473/rule-on-unfair-or-deceptive-fees-in-online-food-delivery-services), 91 FR 20381, is an advance notice of proposed rulemaking; that notice itself creates no final rule. The [worked case](cases/Grubhub.md) distinguishes those legal records from its current snapshot and synthetic illustrations.

## Virtual Twins and Customer Authorization

M9 §9.18.5 distinguishes a model's prediction, its representation of customer reasons, authority to act for a person, and possible artificial moral standing. The [experiment](../03_Data_and_Code/Virtual_Twins/README.md) supports scrutiny of edited commitments without treating generated approval as consent. The argument uses the contractualist framework in M9 §§9.28–9.32 and the functional-self proposal (Yoshizawa and Kanai, 2026). It introduces no new legal proposition or course AI-use rule.

## Methodological Authority and the Costs of Ignorance

M9 §9.90 examines whether a method's technical merits justify authority over questions, forms of understanding, and rules for acting on documented burdens. The Scanlonian application compares personal objections to requiring a preferred causal design before investigation with objections to a feasible inquiry or safeguard. An institution must justify who bears the costs of unresolved evidence. This is a philosophical argument about an evidentiary principle; it does not attribute that principle verbatim to a textbook or establish legal powers. M1, M2, M5, and M6 introduce the conceptual and empirical premises, with an [optional argument exercise](../07_Labs/Philosophical_Arguments/CAUSAL_AUTHORITY.md).

## Personalized-Pricing Policy Comparison

Checked December 7, 2026. Colorado's [HB26-1210 record](https://leg.colorado.gov/bills/HB26-1210) records a June 2, 2026 gubernatorial veto. Jurisdiction: Colorado, United States. Status: unenacted proposal; no effective date. Its summary identifies exceptions for cost differences, public eligibility, qualifying loyalty arrangements, and specified needs-based discounts. The generic summary wording does not supersede the veto history. The [source record](../01_Resources/50_Chicago_Price_Theory_and_Moral_Justification/pricing_reassurance_sources.json) and M9 §9.92.6 use the proposal to compare actual regulatory alternatives, without asserting a current prohibition. The FTC January 2025 material is an initial research publication, with hypothetical public examples, rather than an adjudication or population prevalence estimate.
