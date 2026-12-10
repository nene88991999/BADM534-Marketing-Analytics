# Intelligence, System Control, and Justified Objectives

A retailer deciding whether to automate cancellation needs to specify what the system may read, recommend, and change. The relevant outcome includes whether the customer's authorized request is completed, the burden of review, and the consequences of mistakes. A capable language model is one component of that service. Its tools, permissions, stored information, monitors, and governing institution determine what the deployed system can do.

## Source and Argument

The resource interpretation of intelligence treats AI capability as something organized through bounded services and institutions (Krier, 2026, [paper](https://github.com/sebkrier/intelligence-as-a-resource/blob/f2bb802c0ce4c3a813e6f4645cc96c1b99c7986f/Krier_2026_Intelligence_as_a_Resource.pdf)). The December 4 version develops a conceptual argument and synthesis of other work. It supplies no new controlled evaluation establishing the reliability of its proposed architectures. The main argument occupies pp. 1–24; references occupy pp. 25–33. Figure 1, p. 5, places the base model inside post-training, software scaffolds, multi-agent protocols, and human institutional governance. Its layers identify possible locations for intervention; the diagram contains no estimated control effectiveness.

The useful managerial consequence is to evaluate the complete service under specified permissions. A model that drafts an accurate message has demonstrated a different capability from a service that changes the correct account at the authorized time. Decomposition can make responsibilities and permissions inspectable. The resulting claim about safety still depends on how the components interact and whether the boundaries are enforced.

## Three Claims Requiring Different Support

| Claim | Supporting Evidence or Argument | Cancellation Application |
| --- | --- | --- |
| A bounded architecture can be constructed. | A specified implementation, authority boundaries, and functioning controls. | Drafting can use read access while account changes require a separate executor. |
| Its controls work in the intended setting. | Evaluation under relevant inputs, interference, shared failures, workload, and recovery conditions. | Check refused contact, stale account state, duplicate requests, and whether stopping execution prevents the change. |
| Its objective and delegation are justified. | Reasons addressed to affected persons, compared with feasible alternatives. | Explain why any delay or retention condition may be imposed on a customer who requested cancellation. |

Implementation establishes an available arrangement. Reliable performance requires evidence about that arrangement. Justification also requires a defensible objective and allocation of authority. Success at one question supplies only part of the argument for deployment.

## Architectural Possibility and Reliable Control

The claim that modular architecture prevents strong power-seeking behavior is stronger than the accompanying architectural description establishes (Krier, 2026, p. 16). Keeping tasks bounded can constrain available actions when boundaries are enforced. Reliability also depends on permission configuration, communication between components, the information available to monitors, and incentives to maintain the restrictions. The paper itself acknowledges rushed deployment and insufficient checks as sources of failure (p. 21). Treat its prescriptions as designs to evaluate under stated conditions; their existence supplies no estimated probability of retaining control at greater scale.

External control is already an empirical research question. A coding study evaluates protocols using an untrusted GPT-4 model, a trusted GPT-3.5 model, and limited trusted labor under deliberate attempts at subversion (Greenblatt et al., 2024, [official abstract](https://proceedings.mlr.press/v235/greenblatt24a.html)). This is evidence that control mechanisms can be subjected to adversarial comparison in a specified setting. Generalization to customer accounts requires an evaluation of the permissions, harms, and failure mechanisms in that setting. Taking dangerous behavior seriously is compatible with investigating architectural safeguards. The resource paper also explicitly treats system control and model alignment as complementary (p. 22).

## Modularity and Concentrated Authority

Several agents can share an owner, incentive, dataset, or model. Dividing a service among them therefore leaves the independence of their judgments and the distribution of authority unresolved. A reviewer whose input omits the same customer objection as the executor may reproduce the executor's error. More review messages can leave the relevant evidence unchanged.

Component sharing also raises a distributional question: whether the same people repeatedly receive adverse outcomes across deployments. Fairness-benchmark experiments report more outcome homogenization with increased data sharing; results for shared foundation models depend on adaptation methods (Bommasani et al., 2022, [official abstract](https://proceedings.neurips.cc/paper_files/paper/2022/hash/17a234c91f746d9625a75cf8a8731ee2-Abstract.html)). This motivates checking dependence and repeated individual burdens. It does not establish that every shared model produces the same failures.

The distinction between architectural modularity and concentrated power is acknowledged in the resource paper (Krier, 2026, p. 9 n. 3 and pp. 13–14). That concession limits the inference from software design to competitive or accountable institutions. Ownership, switching costs, access to infrastructure, and authority over objectives require their own economic analysis. The claim on p. 13 that rejecting the normative prescription would effectively deny human steering also goes too far: someone can favor deliberate institutional control while rejecting a particular decomposition or market prescription.

## Human Direction and Reasons Owed to Customers

High-level human guidance is described as a possible “extrinsic ground truth of value” for automated systems (Krier, 2026, p. 21). It can specify what an operator wants. Its authority over other people requires further justification. A retailer can retain complete technical control while deliberately making cancellation difficult. Better alignment with that objective can increase the customer's burden.

The contractualist question concerns the principle permitting that practice and the strongest individual reasons for rejecting it (Scanlon, 1998, ch. 5; course application in M9 §9.20.5). A customer has a reason against being charged while an unwanted retention procedure delays a valid cancellation. The firm's interest in retained revenue requires comparison with that reason and with feasible alternatives. Prompt bounded automation can be defensible when it completes authorized requests and avoids unnecessary manual delay. Human involvement, commercial success, and accurate execution each leave this comparison to be made.

Iterative improvement also needs a justified allocation of its costs. A later correction can leave disclosed information, lost time, or financial hardship unresolved. The availability of another engineering attempt does not establish permission to impose the consequences of the first. Specify testing conditions, intervention authority, and remedies before exposing customers to the process.

## Metaphors and Explanatory Commitments

Treating intelligence as a resource draws attention to design choices and institutional arrangements. It can also privilege the purchaser's perspective if the account leaves workers, data contributors, customers, and affected nonusers outside the objective. Calling a system a resource settles neither whose purposes deserve pursuit nor the metaphysics of intelligence. An account of a model's useful function needs to remain distinguishable from a claim about everything that the model is.

The connection to the unity discussion in M9 §9.60.4 concerns the explanatory work assigned to a collection of components. Listing a model, monitor, permissions, and governing institution leaves their actual relationships to be demonstrated. This is an analogy about explanation and composition. Betti's metaphysical argument supplies no theorem about the reliability of multi-agent systems, and engineering failures establish no conclusion about the existence of compositional facts.

## Course Application and Inspection Scope

M1 §1.25.1 introduces the deployed workflow. M8 §8.30.3 develops controls and evaluation. M9 §9.20.5 examines objectives, authority, and individual burdens. The [campaign worksheet](../../07_Labs/Agent_Workflows/DECISION_RIGHTS.md#architecture-evidence-and-justification) adds these questions to the existing discussion without adding meeting time or assessment requirements.

The main argument on pp. 1–24 and selected bibliography entries were inspected, together with the rendered architecture figure and p. 21. Specific incident accounts and claims about recent products were not independently verified and are not used as established course evidence. The two related studies above were inspected through their official abstracts and bibliographic records; their full methods and quantitative results were not independently reviewed or reproduced. The critical inferences and cancellation applications are original course analysis. Source records AW05–AW07 in [catalog.json](catalog.json) preserve version, inspection scope, and rights. The source PDF is linked only; no redistribution license was identified in its repository.
