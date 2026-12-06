# Causal Information and Individual Harm

A service manager can know the average effect of a policy while remaining uncertain about who benefits and who is harmed. Choosing an action requires specifying which of those questions matters. The distinction becomes especially clear when alternative models agree on every permitted experiment yet disagree about the same person's outcomes across policies.

The principal reading is *The Causal Description Gap: Information-Theoretic Separations Across Pearl's Hierarchy* [(Emadi, 2026, version 2)](https://arxiv.org/abs/2605.02177v2), dated October 17, 2026. The complete 26-page manuscript, including appendices A–E, was read. The [exact course calculation](../../03_Data_and_Code/Causal_Evidence_and_Unity/README.md#all-hard-interventions-and-individual-harm) adapts its fair-noise construction. The underlying distinction and construction also appear in earlier work [(Bareinboim et al., 2022)](https://ftp.cs.ucla.edu/pub/stat_ser/bareinboim-etal-ch27-acm-2021.pdf).

## The Most Useful Classroom Result

Consider two equally weighted binary latent variables. One assigns a binary policy; the other determines a customer's response. In Model A, the policy leaves the outcome unchanged for everyone. In Model B, the policy reverses everyone's binary outcome. Both models imply a success probability of one half under either policy and an average effect of zero. Their harmed shares are zero and one half, respectively.

The equivalence extends to the complete joint distribution of the policy and outcome under all nine hard-intervention settings, including no intervention. Each variable can remain governed by its equation or be fixed to zero or one. Fixing an outcome is a formal operation in the model; it need not describe an available managerial action. The calculation uses exact rational probabilities and contains no sampling uncertainty. Additional independent customers drawn under these interventions cannot reveal the pairing of potential outcomes within a customer. A stable repeated-person design could supply different information, subject to its own assumptions about time and carryover.

The course retains the earlier positive-average example in M6 §6.58 and adds the stronger intervention equivalence in §§6.58.2–6.58.3. The [25-minute practice](../../07_Labs/Evidence_Standards/COUNTERFACTUAL_HARM.md) connects the calculation to M9 §9.91. The models are compatible alternatives, without an assigned prior probability. Their construction establishes no frequency of harm in a real population.

## What the General Results Establish

The manuscript measures the additional algorithmic description needed to specify a collection of higher-level causal answers given lower-level answers. Conditional Kolmogorov complexity is uncomputable. Its bits measure description length; they are not sample sizes, statistical power, model tokens, or computing time. A large gap for a whole collection of answers does not imply that every scalar average treatment effect is difficult to identify.

The model class consists of computable acyclic structural causal models with finite independent exogenous variables and rational probabilities. The intervention results concern hard interventions on endogenous variables. Counterfactual queries retain the same exogenous realization across alternative interventions. Soft interventions, interventions on latent variables, and measurements that reveal those variables can change the available information.

Several constructions yield large worst-case or distribution-specific description gaps. Their prevalence in applied marketing remains unestablished. Some observation-to-intervention examples exploit restricted support or lack of faithfulness. The elementary intervention-to-counterfactual example has full observational support, yet its reversing model is unfaithful: a causal dependence leaves no observed association. An independently known minimal causal graph or a justified faithfulness restriction can exclude that particular model. The example assumes neither.

The positive identification results deserve equal attention. With a known causal graph, independent local disturbances, and positive probability on all configurations, observational probabilities identify hard-intervention distributions through the truncated factorization. Graph knowledge supplies substantive information. The finite-library upper bounds also restrict allowable mechanisms and noise specifications; unrestricted probability precision can invalidate a bound based on variable count alone. Approximate-oracle results use total-variation tolerances, whose interpretation differs from a significance threshold.

## Related Readings and Their Uses

| Reading and Inspected Scope | Contribution to the Course |
| --- | --- |
| [Bareinboim et al. (2022)](https://ftp.cs.ucla.edu/pub/stat_ser/bareinboim-etal-ch27-acm-2021.pdf), hierarchy definitions, Theorem 27.1, and Example 27.6 | Distinguish questions answerable from observation, intervention, and shared-unit counterfactual information. The almost-everywhere result uses a specified mathematical measure over models; it supplies no empirical prevalence estimate. |
| [Heckman, Smith, and Clements (1997)](https://hceconomics.uchicago.edu/sites/default/files/pdf/events/Heckman-Clements-Smith_REStud_v64-4_1997.pdf), journal pp. 487–492 | Connect unidentified joint outcomes to heterogeneous impacts and welfare criteria. The importance of an average depends on distributional concerns and the feasibility of compensation. |
| [Tian and Pearl (2000)](https://escholarship.org/content/qt44s6x4c7/qt44s6x4c7.pdf), §3 | Derive bounds on probabilities of causation and distinguish experimental information, exogeneity, and monotonicity. Reverse the success contrast to obtain the harmed-share bounds used here. |
| [Ibeling and Icard (2023)](https://proceedings.neurips.cc/paper_files/paper/2023/file/fd83f4e0dcaf1c64ea15bbb1695bb40f-Paper-Conference.pdf), introduction, §1.3, and Theorem 1 | Examine how variable abstraction and treatment versions affect compatibility between causal frameworks. M2 §2.1.1 applies this to different recommendation policies recorded under one label. |
| [Jin et al. (2023)](https://proceedings.neurips.cc/paper_files/paper/2023/file/631bb9434d718ea309af82566347d607-Paper-Conference.pdf), benchmark construction and supplied inputs | CLadder supplies generated causal questions, graphs, and probability information. Performance concerns reasoning within those supplied representations. |
| [Clarke et al. (2026, version 1)](https://arxiv.org/abs/2610.38100v1), §§2–4 | Report shortcut predictors and information-ablation results for causal benchmarks. M7 §7.52 separates availability of shortcuts from evidence that a particular model actually used them. |

The benchmark critique also needs scrutiny. Removing part of a prompt need not make chance accuracy the correct benchmark if retained features still predict the answer. A defensible evaluation checks label balance conditional on those features or constructs matched questions that break their association with the target. Ablations must preserve a well-defined question and valid reference answer. No benchmark code or empirical replication package was executed for this reading review.

## Philosophical Use and Limits

A hierarchy of information requirements supplies no ranking of the intellectual worth of descriptive, interpretive, or causal inquiry. A causal claim may answer its stated question exactly while leaving the managerial objective and personal burdens unsettled. Treating its causal status as a general warrant for action therefore claims authority beyond the established result.

The connection to *Against Facts* is an application concerning how separate claims support a joint conclusion (Betti, 2015, chs. 2–3). Statistical non-identification proves no metaphysical nonexistence. The Scanlonian application asks which principle governing action can be justified to affected people, with attention to feasible alternatives and their burdens (Scanlon, 1998, ch. 5). Neither a positive average nor a logically possible harm supplies that complete justification. The mathematical results expose an unresolved premise; the moral argument must address it.

## Provenance

Collection entries I17–I23 record the versions and inspection scopes. Links and original annotations are public. Retrieved source files and extraction intermediates remain in ignored local storage. The standalone calculation, output tables, lecture listing, and independent verification record are maintained together. This extension contains no new analysis of electricity prices, textbook adoption, or consumer populations.
