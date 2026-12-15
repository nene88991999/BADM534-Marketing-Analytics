# Text, Social Media, and Networks

By Nathan Yang

Session 07. M5. 170 minutes.

[PDF](S07_Text_Social_Media_and_Networks.pdf) | [LaTeX](S07_Text_Social_Media_and_Networks.tex) | [Session Plan](SESSION_PLAN.md)

## Learning Objectives

- Define text constructs and evaluate labels on the relevant population.
- Connect retrieved passages to claims through context and explicit interpretation.
- Distinguish influence, shared circumstances, and network selection.
- Assess engagement and utility disclosures through contrary evidence and affected people’s purposes.

## Related Materials

- [M5. Text, Social Media, and Customer Networks](../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md)
- [Utility Disclosures and Household Costs](../03_Data_and_Code/Utility_Cost_Recovery/README.md)
- [Utility Disclosures, Qualitative Evidence, and Affordability](../07_Labs/Qualitative_Evidence/README.md)
- [Retail Availability and Customer Access](../03_Data_and_Code/Retail_Accessibility/README.md)
- [Network Compression and Customer Decisions](../03_Data_and_Code/Graph_Coarsening/README.md)
- [Regret and Collective Exit](../01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md)

[Midpoint activity: What Does a Utility Statement Establish?](activities/S07.md)

## Meeting Rhythm

| Elapsed Minutes | Slides | Focus |
| --- | --- | --- |
| 0–20 | 1–7 | Decision and conceptual comparison |
| 20–55 | 8–16 | Mechanism and evidence |
| 55–75 | 17–21 | Interpretation and competing explanations |
| 75–100 | 22–26 | What Does a Utility Statement Establish? |
| 100–110 | 27–27 | Break |
| 110–140 | 28–36 | Application and substantive consequences |
| 140–170 | 37–45 | Justification, challenge, and decision |

## Slide 1: Text, Social Media, and Networks

Marketing Analytics. By Nathan Yang.

## Slide 2: Keep the Passage in Context

A fragment changes meaning when its source and setting disappear.

![A torn strip fits into a larger ink painting, completing strokes that are ambiguous in isolation.](assets/context_scrolls.png)

**Image description:** A torn strip fits into a larger ink painting, completing strokes that are ambiguous in isolation.

Interpret a passage with its speaker, surrounding exchange, date, and institutional setting. A keyword or isolated sentence may omit the qualification that governs its meaning.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 3: A Customer-Service Decision

- A retailer wants to detect delivery complaints quickly.
- The document may be a review, sentence, or service conversation.
- The action is a review queue with limited staff capacity.

The unit and label definition determine the evaluation. A negative review can concern price, quality, or delivery. A classifier needs a construct that identifies the service action the manager can take.

Source: M5, Section 5.1, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 4: Text Preparation

- Keep negation and domain-specific terms when they affect meaning.
- Document language, duplicates, and boilerplate.
- Fit the vocabulary on training documents.

Removing the word not can reverse a sentiment label. Duplicate descriptions across train and test can produce a favorable score for a task requiring generalization to new text.

Source: M5, Section 5.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 5: TF-IDF Representation

Weight a term by frequency in a document and rarity across documents.

$$
\operatorname{tfidf}_{td}=\operatorname{tf}_{td}\log\!\left(\frac{N}{\operatorname{df}_t}\right)
$$

Tokenization, smoothing, and normalization are implementation choices that need a record.

Different packages use different conventions. A rare word can be predictive without being substantively important. The vocabulary and IDF values must be learned from the training corpus.

Source: M5, Section 5.2, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 6: Embeddings and Similarity

- Embeddings place text in a numerical representation.
- Nearby descriptions may share meaning or usage.
- A useful similarity measure still requires domain validation.

A semantic model can confuse closely related foods that have distinct nutritional properties. A cosine score is a representation-based similarity, not a probability of label correctness.

Source: M5, Section 5.3, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 7: A Text-to-Rating Measurement Rule

For one response and one anchor set, subtract the least similar category and normalize.

$$
p_r=\frac{s_r-\min_j s_j}{\sum_{k=1}^{5}(s_k-\min_j s_j)}
$$

The similarities $s_r$ depend on the anchors and embedding. Equal similarities leave the denominator at zero.

This is the paper setting with epsilon zero and SSR temperature one. The normalized weights describe a mapping to rating categories. Calibration against human outcomes requires separate evidence. The course code explicitly abstains when the spread is at most 1e-12. That numerical threshold is not evidence of consumer indifference.

Source: (Maier et al., 2025, Table 1, Appendix A.3). https://arxiv.org/abs/2510.08338v3 M4 §4.23, M5 §5.23, and M7 §7.36. ../03_Data_and_Code/Synthetic_Consumers/README.md

## Slide 8: The Same Response Under Different Anchors

Product screening: convert one authored purchase-intent response into ratings using two differently worded anchor sets.

Fixed authored response and imposed similarities. The mean rating changes from 4.25 to 3.70.

**Figure description:** Paired bars show category weights 0, 5, 15, 30, and 50 percent for Set 1 and 0, 10, 30, 40, and 20 percent for Set 2. The probability assigned to categories 4 and 5 falls from 80 to 60 percent.

[Editable TikZ](../06_Lecture_Notes/figures/M05_anchor_ratings.tex)

The response is: I would consider it if the refill is convenient and the total price is acceptable. The two sets express increasing purchase intent with different wording. The similarities are deliberately imposed, so their difference does not estimate the effect of these words on an embedding model. Across the supplied three concepts and two personas, Set 1 favors refillable body wash while Set 2 favors fragrance-free. Averaging sets does not establish validity against consumers.

Source: M4 §4.23, M5 §5.23, and M7 §7.36. ../03_Data_and_Code/Synthetic_Consumers/README.md

## Slide 9: Labels, Sentiment, and Topics

- Sentiment measures an evaluative construct.
- Aspect labels distinguish the object of a complaint.
- Topics summarize recurring term patterns under a model.

A high-weight topic term does not establish a causal driver of satisfaction. Topic names are interpretations that should be checked against representative documents.

Source: M5, Section 5.4, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 10: Rare Complaints Lower Precision

Synthetic classifier. Sensitivity is 80% and specificity is 90%.

**Figure description:** At 1% prevalence, only about 7.5% of flagged reviews are true complaints. At 20% prevalence, precision rises to 66.7%.

[Editable TikZ](../06_Lecture_Notes/figures/M05_prevalence.tex)

The classifier has unchanged conditional error rates. The changing base rate alters the composition of the flagged group and therefore the workload of human reviewers.

Source: M5, Section 5.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 11: Precision Depends on Prevalence

Let $\pi$ be complaint prevalence, $s$ sensitivity, and $c$ specificity.

$$
\Pr(Y=1\mid\widehat Y=1)=\frac{s\pi}{s\pi+(1-c)(1-\pi)}
$$

False positives can dominate a queue when the target condition is rare.

The formula applies to the specified population and classifier. Use prevalence from the intended deployment population; an artificially balanced training set changes that share.

Source: M5, Section 5.5, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 12: Human and LLM Annotation

- Write a label definition with difficult boundary examples.
- Measure agreement and adjudicate disagreements.
- Assess a held-out sample with human labels.
- Record the model, prompt, and response format.

Agreement measures consistency, not necessarily construct validity. When a model labels the data used to evaluate itself, the resulting score can reproduce its own labeling choices. A sponsor-framing comparison can hold the same proposal fixed while varying whether the sponsor likes it. Evaluate factual criticism separately from approval. This is a proposed exercise motivated by Sharma et al.; no course model responses have been collected.

Source: M5, Section 5.6, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md (Sharma et al., 2024), https://arxiv.org/abs/2310.13548v4. M5 §5.18.

## Slide 13: Agency Labels Need Supporting Evidence

- Extract the outcome, mechanism, study design, and supporting passage.
- Separate reported choice concerns from inferred possible misuse.
- Retain uncertain cases and compare independent coding.

Consumer agency concerns understanding, choice, action, and revision or exit. Persuasion alone does not establish impairment. The current literature codes are preliminary AI-assisted annotations without independent human adjudication. Immersive Service supplies qualitative agency evidence; Nudging App Adoption supplies evidence about choice presentation whose misuse requires an additional inference. See M5 Section 5.16.

Source: ../03_Data_and_Code/Consumer_Agency_Literature/README.md

## Slide 14: mHealth Food Descriptions

- Descriptions can recur across many users and dates.
- A repeated-description split evaluates familiar language.
- A held-out-description split tests generalization to new language.

The source category is an imperfect label. The same normalized description can have multiple source labels. Retaining that ambiguity lets the evaluation distinguish inconsistent labeling from classifier mistakes.

Source: M5, Section 5.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 15: Familiar and New Text Are Different Tests

mHealth text classification uses the stated training and evaluation splits.

**Figure description:** The comparison separates repeated descriptions from new descriptions and identifies source-label ambiguity. Performance depends on the deployment question.

[Editable TikZ](../06_Lecture_Notes/figures/M05_mhealth_text.tex)

A random event split can place an identical description in both training and test. That may be useful for repeated lookup but overstate performance on new descriptions.

Source: M5, Section 5.10, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 16: A New Encoder Changes the Coordinates

- Compare word and character features on unseen descriptions.
- Fit vocabulary, weights, directions, and alignment using training data.
- Choose dimensions on validation; retain every test category.
- Recorded categories define the target, including ambiguous labels.

The mHealth comparison gives equal weight to 6,000 training descriptions, 1,500 validation descriptions, and 1,500 test descriptions. Normalized descriptions are disjoint across splits, although users and periods are shared, so the test concerns new descriptions within that setting. Seventy-four test descriptions have multiple recorded categories; the modal category with alphabetical tie breaking defines the reference. Retaining categories such as default and recipe makes agreement with the recorded system the measured outcome. Nutritional correctness requires a separately justified reference.

Source: M5 §5.26. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 17: Topic Shares Need a Denominator

mHealth topic summaries compare documents, entries, and users under defined weights.

**Figure description:** A topic common in repeated entries can look less prevalent when distinct descriptions or equally weighted users form the denominator.

[Editable TikZ](../06_Lecture_Notes/figures/M05_topic_denominators.tex)

Long documents and repeated records can dominate term-weighted summaries. A business question about the fraction of affected customers needs a customer denominator.

Source: M5, Section 5.12, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 18: Pricing Accounts and Their Audiences

- Compare research interviews with investor-facing pricing accounts.
- Policy relevance and confidentiality can affect disclosure in opposite directions.
- Define the product, cost, timing, question, and speaker before interpreting restraint.

The NY Fed report draws on contacts of the Atlanta, Cleveland, and New York Feds. Its protocol names monetary policymakers and promises anonymized transcripts. Test selective emphasis against confidentiality-induced candor and genuine economic differences. The existing call corpus begins after the qualitative interviews ended; the anonymous firms cannot be linked to issuers. A dictionary hit in the existing pricing-method exercise does not measure cost pass-through.

Source: M5 §§5.14.5–5.14.6; Dogra et al. (2026), §2 and Appendix B. ../03_Data_and_Code/Earnings_Calls/INTERVIEWS_AND_INVESTOR_CALLS.md

## Slide 19: Speaking Time Changes the Comparison

Pricing language in earnings calls: managers and analysts contribute different amounts of speech.

Observed calls; heuristic roles. Management includes prepared remarks and Q&A.

**Figure description:** Management has 127 core occurrences in 16,685,338 words, versus analysts' 23 in 2,761,999 words. Rates are 0.076 and 0.083 per 10,000 words.

[Editable TikZ](../06_Lecture_Notes/figures/M05_calls_exposure.tex)

Raw counts rank management higher, whereas exposure-adjusted intensity is slightly higher for analysts. This is a descriptive arithmetic comparison, with different formats and heuristic labels. Restricting both counts and words to detected-Q&A calls gives rates of 0.072 and 0.083.

Source: M5, Section 5.14, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 20: Retain Evidence Against the Hypothesis

- PepsiCo, October 2021: expected cost recovery and reported lower price sensitivity.
- Fed interviews also describe margin expansion and prices rising beyond costs.
- An account, a conditional plan, and an observed pricing outcome require different support.

Read the issuer-hosted Q&A, pp. 6–7, with the analyst questions, and the interview report, printed p. 39. PepsiCo is an additional contextual example outside the fixed course corpus; no identity match is claimed. Consumer inattention is management’s conjecture. The interview counterexamples undermine a blanket assertion that all Fed-facing accounts conceal pricing opportunities. Retain the seven existing pricing-method interpretation cases as a separate construct exercise.

Source: Dogra et al. (2026), printed pp. 22, 39; PepsiCo Q3 2021 Q&A, October 5, pp. 6–7. ../01_Resources/42_Qualitative_Evidence/PRICE_SETTING_INTERVIEWS.md

## Slide 21: How a Pricing Account Becomes Data

Audience, elicitation, selection, and coding shape the research artifact.

**Figure description:** A pricing decision reaches research interviews and investor calls through distinct audiences and questions. Transcripts, selected excerpts, and codes become research artifacts. Compare supported accounts before assessing outcomes and reasons for action. No same-firm linkage is asserted.

[Editable TikZ](../06_Lecture_Notes/figures/M05_pricing_accounts.tex)

The diagram is conceptual. Thomasson’s account of created, dependent artifacts motivates questions about the record’s production and preservation; applying it to data is a course extension. Constructed records can be accurate. Absence of a statement can reflect selection or elicitation, so nonmention alone does not rule out a mechanism. Require evidence connecting managerial accounts with prices, costs, and customer burdens.

Source: M2 §2.33.4; M5 §§5.14.5–5.14.6; M9 §9.61.3. ../03_Data_and_Code/Earnings_Calls/INTERVIEWS_AND_INVESTOR_CALLS.md

## Slide 22: What Does a Utility Statement Establish?

- A text-search system retrieves passages about infrastructure spending and cost recovery. A proposed conclusion states that the search proves residential bills have already increased.
- Which claim about residential cost recovery does the statement support?
- Discuss in a small group and give one reason for your initial judgment.

A text-search system retrieves passages about infrastructure spending and cost recovery. A proposed conclusion states that the search proves residential bills have already increased.

Source: [Midpoint activity](activities/S07.md). [M5 lecture notes](../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md)

## Slide 23: Evidence for the Comparison

- A plan to seek recovery differs from an approved tariff.
- Approval differs from a charge actually collected.
- Guarantees and offsets can change residential exposure.

Identify what each statement supports before using it as a premise. Keep an observed fact, an illustrative condition, and a proposed interpretation distinct.

Source: [Midpoint activity](activities/S07.md). [M5 lecture notes](../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md)

## Slide 24: A Defensible Group Response

- Define separate codes for intention, approval, and collection.
- Specify the source context needed for each passage.
- Write the strongest claim the retrieved evidence supports.

Develop one connected response: the decision, its supporting comparison, and the consequence of the chosen assumption. A diagram can expose the link that needs evidence.

Source: [Midpoint activity](activities/S07.md). [M5 lecture notes](../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md)

## Slide 25: The Strongest Challenge

- Which passage would challenge the proposed interpretation?
- Can a missing keyword establish absence of cost recovery?
- What document would connect recovery to a household bill?

Give the competing argument its strongest plausible form. Explain why it would change the recommendation, and identify the premise that must be examined.

Source: [Midpoint activity](activities/S07.md). [M5 lecture notes](../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md)

## Slide 26: Reasons for the Revised Decision

- Use retrieval to locate evidence and inspect the passage.
- Preserve contrary cases and unmatched calls.
- Trace the mechanism through contracts, orders, and billing records.

The earnings-call corpus supplies qualitative evidence about a process. Its prevalence depends on coverage, speaking opportunities, and disclosure incentives. A source trail lets another reader examine the step from an excerpt to a cost-allocation claim.

Source: [Midpoint activity](activities/S07.md). [M5 lecture notes](../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md)

## Slide 27: Distance and Connection

Geographic proximity does not guarantee network access.

![Island villages have unequal bridge connections despite their physical proximity.](assets/distant_islands.png)

**Image description:** Island villages have unequal bridge connections despite their physical proximity.

A network defines reachable relationships. Geographic proximity and graph access answer different questions.

Source: Original conceptual illustration. 05_Slides/assets/PROVENANCE.md.

## Slide 28: Retrieval and Interpretation

- A denial and a future intention can match the same phrase.
- Relevant paraphrases can escape the dictionary.
- Validate held-out firms or later calls with independently labeled hits and misses.

Run construct_checks.py for eight synthetic sentences. A purposeful case set cannot estimate corpus precision or recall. Probability sampling and appropriate weights are needed for population metrics. No external model or labeling API was run for the supplied course example. For the interview extension, separate respondent evidence from questions before assigning a code. The focal sentence-embedding method can include both within a chunk. Reader agreement evaluates consistency under a codebook, and it leaves the truth of the reported practice unresolved.

Source: M5, Section 5.14, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 29: What Does a Utility Disclosure Establish?

- Identify the speaker, customer class, charge component, and horizon.
- Separate a forecast, request, approval, and household outcome.
- Compare recovery claims with offsetting revenues and protections.

The source set has six purposeful documents, including three calls, and ten claim records. Public coding uses original paraphrases and locators; the notes retain three short verbatim excerpts. Five documents were downloaded. The accounting passage was checked separately through a web reader. Counts describe this selection and provide no prevalence estimate. Hsieh and Shannon (2005), https://doi.org/10.1177/1049732305276687; O'Brien et al. (2014), https://doi.org/10.1097/ACM.0000000000000388; Gale et al. (2013), https://doi.org/10.1186/1471-2288-13-117; O'Connor and Joffe (2020), https://doi.org/10.1177/1609406919899220; Braun and Clarke (2021), https://doi.org/10.1080/14780887.2020.1769238.

Source: M5 §5.27. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 30: Follow the Cost into the Bill

Utility disclosures: trace data-center infrastructure spending through cost recovery to residential charges.

Each transition requires evidence appropriate to its institutional stage.

**Figure description:** Investment plans lead to recovery requests, then authorized charges and household bills. New-load revenue and protections can reduce the requested amount. Dashed arrows identify transitions requiring additional records.

[Editable TikZ](../06_Lecture_Notes/figures/M05_utility_evidence_chain.tex)

A smaller requested increase can coexist with a higher bill than today. Electricity supply procurement differs from construction recovery. Check the legal entity and customer class before connecting passages across documents. A statement at one stage does not establish all subsequent outcomes.

Source: M5 §5.27. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 31: Cases That Challenge an Interpretation

- Evergy discusses investment-related rate pressure and benefits from growing sales.
- Its later request proposes a higher residential bill while claiming a revenue offset.
- A lower bill than otherwise can still be a higher bill than today.

The later announcement proposes a USD 17.25 monthly increase at 1005 kWh, conditional on approval, and a USD 61 million reduction in the annual revenue request from anticipated data-center revenue. The comparison does not identify a data-center-specific causal effect. Read both sides of the account before developing an explanatory theme.

Source: M5 §5.27. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md Evergy, November 3, 2026, https://newsroom.evergy.com/2026-11-03-Evergy-files-Missouri-West-rate-request-focused-on-reliability-and-new-generation-investments

## Slide 32: Interpretation Has Independent Intellectual Value

- Meaning, authority, and obligation are substantive questions.
- Judge an inquiry against its purpose and evidence.
- Explain why a causal comparison is needed for the claim.

This is directed content analysis with a codebook. Independent human coding has not yet been completed. Agreement would concern coding consistency, not the truth of a corporate statement. Reflexive thematic analysis makes different methodological commitments. Retain investigator interpretation and the limits of investor-facing documents. Hsieh and Shannon (2005), https://doi.org/10.1177/1049732305276687; O'Brien et al. (2014), https://doi.org/10.1097/ACM.0000000000000388; Gale et al. (2013), https://doi.org/10.1186/1471-2288-13-117; O'Connor and Joffe (2020), https://doi.org/10.1177/1609406919899220; Braun and Clarke (2021), https://doi.org/10.1080/14780887.2020.1769238. The original Mixtape synthetic-control introduction evaluates qualitative cases through causal counterfactual comparison. Its strongest defense is the chapter’s focus on causal evaluation. Generalizing that criterion to interpretive inquiry makes a category mistake: explaining how an institution defines an obligation need not estimate an intervention effect. Retain the existing requirements for source selection, within-case comparison, negative cases, and disclosed interpretation. M5 §5.28.1 and M9 §9.90.2; Cunningham, 2021, §10.1, https://mixtape-1ed.netlify.app/10-synthetic_control.

Source: M5 §5.27. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md (Hsieh and Shannon, 2005), https://doi.org/10.1177/1049732305276687; (O'Brien et al., 2014), https://doi.org/10.1097/ACM.0000000000000388; (Gale et al., 2013), https://doi.org/10.1186/1471-2288-13-117; (O'Connor and Joffe, 2020), https://doi.org/10.1177/1609406919899220; (Braun and Clarke, 2021), https://doi.org/10.1080/14780887.2020.1769238. M5 §5.28.1; Cunningham (2021), §10.1, https://mixtape-1ed.netlify.app/10-synthetic_control.

## Slide 33: Citations and Supporting Evidence

AI-assisted evidence review: four constructed pricing answers cite sources with different levels of support.

Four fictional pricing questions; authored answers and reference annotations.

**Figure description:** All four answers cite a source in every condition. Supported counts are four with curated sources, two after a misleading memo is added, and four after review. The contrast is stipulated.

[Editable TikZ](../06_Lecture_Notes/figures/M05_source_selection.tex)

The synthetic records support different kinds of statements: S1 reports a price increase and a before-after unit change without a causal design, S2 contains an unanswered question about discounts, and S3 defines a selected panel-member denominator. S4 incorrectly converts these records into claims of causality and a discount announcement. The comparison shows why citations must support the particular inference being made. Because no model responses were collected, the counts describe these constructed claims and establish no effect of context on model performance.

Source: M5 §5.19. ../03_Data_and_Code/AI_Evidence_and_Evaluation/README.md

## Slide 34: Generator and Judge Changes

Identical saved outputs are scored by both judges. All scores are stipulated.

**Figure description:** Old-judge scores are 60 and 62; new-judge scores are 75 and 77. The generator gain is two points within either judge, while the diagonal comparison is seventeen.

[Editable TikZ](../06_Lecture_Notes/figures/M05_judge_change.tex)

A stable judge supplies a common comparison but still requires validation. Position, verbosity, and self-preference can affect evaluation. For earnings-call summaries, independently check factual support, speaker role, and whether a statement concerns a plan or an implemented action. Preserve inconsistent judgments. The DeepInfer evaluation pipeline retains raw outputs and separates generation from scoring. Preserve question and repetition identifiers so repeated answers remain grouped. In the separate synthetic refund case, B has 11 correct eligibility answers to A’s 9, while A has 8 correct resolutions to B’s 7. The rubric change holds raw responses fixed and changes the measured outcome. It does not measure an improvement in the generator.

Source: M5 §5.18. (Zheng et al., 2023), https://arxiv.org/abs/2306.05685; (Panickssery et al., 2024), https://arxiv.org/abs/2404.13076 DeepSeek-AI (2026), scoring implementation. https://github.com/deepseek-ai/DeepInfer/blob/68f0edbe7f273b2465303b014a5b763b0d3643df/eval/score.py M7 §§7.32.3–7.32.5.

## Slide 35: Network Objects

- Nodes identify customers or accounts.
- Edges represent a defined relationship in a time window.
- Degree counts links, while brokerage concerns paths between groups.

An edge could mean following, messaging, purchasing together, or co-occurrence. Those meanings are not interchangeable. The network boundary determines which relationships are visible.

Source: M5, Section 5.7, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 36: Similar Behavior Has Competing Explanations

A network association combines influence, shared conditions, and selection.

**Figure description:** An arrow from A to B represents possible influence. Common circumstances and relationship selection each affect both customers.

[Editable TikZ](figures/S07_network.tex)

A graph records a chosen definition of connection. Similar behavior along an edge does not isolate social influence. The marketing decision may still benefit from a descriptive map, provided the claim remains matched to that evidence.

Source: Marketing Analytics Lecture Notes, corresponding module.

## Slide 37: Few Links Can Connect Separate Groups

Synthetic undirected network. R has only two links.

**Figure description:** R connects two otherwise separate four-person groups. Its low degree coexists with a central position on paths between the groups.

[Editable TikZ](../06_Lecture_Notes/figures/M05_network_bridge.tex)

Brokerage can matter for reach even when a node has few direct neighbors. Observed network structure does not by itself establish the effect of targeting that person.

Source: M5, Section 5.7, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 38: The Nearest Store Depends on the Route

Synthetic population: 800. Access threshold: five minutes. Schematic spacing is not a distance scale.

**Figure description:** A northern bridge joins the two riverbanks. The straight-line proxy from W0 to B is two minutes; the graph route is eighteen. The nearest known available store from W0 is C at eight minutes. Isolated X contains 150 people and an unknown-status store.

[Editable TikZ](../06_Lecture_Notes/figures/M05_access_network.tex)

W0, W1, W2, E0, E1, E2, and X receive weights 100, 300, 100, 50, 50, 50, and 150. Store B at E0 and C at W2 are available; A and D are unavailable. U at X is unknown. All weights, graph times, the proxy, and the threshold are imposed. Straight-line access includes 650 people; known network access includes 550.

Source: Marketing Analytics Lecture Notes. M5 §§5.21–5.22. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 39: The Route Changes the Nearest Alternative

Four observed restaurant origins; other available same-chain targets. October status, November network.

**Figure description:** Paired points give nearest straight-line and modeled-network distances for each selected restaurant. For North Neil, the selected destination changes from Mattis at 3.478 kilometers straight-line to South Neil at 4.757 kilometers on the network.

[Editable TikZ](../06_Lecture_Notes/figures/M05_restaurant_distances.tex)

The four records are observed on October 24, 2026; OpenStreetMap is dated November 18. Each origin is excluded from its own target set, including when available. Distances include straight connectors to the closest retained nodes. The network is undirected and uses stated access filters. North Neil is the only recorded unavailable origin. These are selected restaurant-origin comparisons, with no population weights. © OpenStreetMap contributors, ODbL 1.0.

Source: Marketing Analytics Lecture Notes. M5 §§5.21–5.22. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md https://www.openstreetmap.org/copyright

## Slide 40: Exact Revenue, Distorted Access

Synthetic inputs. Five-minute access is evaluated at the four original origins.

**Figure description:** The path A-B-C-D has edge travel times 4, 1, and 4 minutes, with the available store at D. Grouping A, B, and C preserves revenues and their energy but omits internal travel. The original routes to D take 9, 5, 4, and 0 minutes; naive reciprocal coarse-edge routes take 4, 4, 4, and 0. Access changes from 300 of 400 people to an apparent 400 of 400.

[Editable TikZ](../06_Lecture_Notes/figures/M05_graph_coarsening.tex)

Affinity is defined as one divided by travel minutes; coarse adjacency sums affinities between groups. Internal edges are removed. Revenue reconstruction error is zero and both combinatorial energies equal 225 dollars squared per minute. This preserves the chosen block-constant feature and quadratic form. It does not preserve every graph property or shortest paths. The incorrect coarse travel interpretation is an original constructed example, with no GraCo execution.

Source: Marketing Analytics Lecture Notes, M5 §5.24. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 41: Affiliation Groups Depend on the Representation

Marketing journal review, 2023–2026: connect papers through their authors’ university affiliations.

Fractional papers in the six largest of 19 communities. All 745 papers contribute one in total.

**Figure description:** Bars show C01 154.15, C02 84.54, C03 74.65, C04 67.16, C05 57.80, and C06 48.52 fractional papers. Group membership is based on shared university affiliations, independently of agency coding.

[Editable TikZ](../06_Lecture_Notes/figures/M05_affiliation_communities.tex)

The median adjusted Rand agreement across twenty seeds is 0.522; switching from fractional to full edge counting gives 0.193. These are exploratory communities. The selected mechanism overlay has uneven review coverage and cannot establish institutional intent or rank universities by harm. The full program and all memberships appear in M5 Section 5.17 and the affiliation outputs.

Source: ../03_Data_and_Code/Consumer_Agency_Literature/AFFILIATIONS.md

## Slide 42: Engagement and Commercial Value

- Likes and comments measure platform responses.
- Sales and contribution require separate outcome records.
- Network similarity can reflect common interests or common exposure.

Homophily and shared shocks can generate correlated behavior among connected users. A causal influence claim requires an assignment or identification design beyond a network correlation.

Source: M5, Section 5.8, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md

## Slide 43: Continued Use Leaves the Purpose Open

- A sequence can change the preference the system predicts.
- A displayed streak can become a goal in itself.
- Identify purpose, control, and consequences before claiming benefit.

Content-sequence and logged-streak experiments concern specified behavioral outcomes (Woolley and Sharif, 2022; Silverman and Barasch, 2023). Continued activity can reflect enjoyment, a chosen commitment, an induced goal, or difficulty stopping. A retention measure does not distinguish these explanations. M5 §5.29 and M9 §§9.70–9.71.

Source: ../01_Resources/49_Online_Engagement_and_Agency/README.md

## Slide 44: Code Regret with Its Timing and Denominator

- Separate intended use, experience, and later endorsement.
- Record deliberate goal revisions and attempts to stop.
- Follow people who leave; report missing responses.

The company method report explicitly cites streak research (Freeman et al., 2023); its earlier experiment predates the paper (Duolingo, 2020). A citation documents a connection without establishing that the paper originated a feature. Qualitative coding should distinguish a stated purpose, exposure, reported consequence, and stopping attempt. Public complaints are selected accounts, and copied statements are not independent cases. M5 §5.29. Regret rates across activities can compare different user populations. Linked within-person reports describe discrepancies but do not identify the effect of an interface by themselves. Distinguish regret about a result from regret about a procedure. M5 §5.29.1.

Source: ../01_Resources/49_Online_Engagement_and_Agency/REGRET_AND_COLLECTIVE_EXIT.md

## Slide 45: Text-Analysis Discussion

- Which label disagreement would change the service decision?
- How does the expected queue change when prevalence falls?
- What comparison would distinguish exposure from influence?

A practical assessment prioritizes errors that alter the action. False positives determine review burden, while false negatives determine missed cases. Both should be evaluated in the deployment population.

Source: M5, Section 5.9, Marketing Analytics Lecture Notes. ../06_Lecture_Notes/modules/M05_Text_Social_and_Network_Analysis.md
