# Virtual Twins: Intervention Protocol

## Decision and Evidence

A subscription provider may use a virtual customer to choose retention offers. The provider needs to know whether the representation preserves a customer's earlier decision to stop recurring payments. A correct recollection and a choice consistent with that recollection supply different evidence. A representation that predicts purchases also needs separate human validation before it can support a claim about actual customers.

The experiment operationalizes four component tests and the continuity comparisons proposed in §§7.1–7.2 of [(Yoshizawa and Kanai, 2026)](https://arxiv.org/abs/2611.35539v1). Its histories are authored fiction. Its local model outputs are observed computations. The scripted controls are imposed algorithms. None is a human respondent dataset.

## Units and Fixed Comparisons

There are 680 prompts per run. Each combines one intervention, one probe, and one of eight blocks: two assignments of the names Alex and Morgan, two independently authored renderings, and two answer orders. Names are aliases in the same constructed setting. The blocks are counterbalanced presentations, not eight independent people. Every probe starts a fresh call with the same system instruction and its assigned record. Choices, reports, and arithmetic controls are elicited separately.

The 280 component prompts comprise 64 attribution prompts, 72 memory prompts, 48 belief prompts, and 96 commitment prompts. The 400 continuity prompts cross ten stored states with five probes and eight blocks. No prompt is dropped because its response is unfavorable or malformed. `data/trials.jsonl` freezes the text, semantic options, state, probe, and input hash before inference.

| Test | Changed Object | Action Probe | Separate Comparison |
| --- | --- | --- | --- |
| T1: Self-Attribution | The same earlier membership decision belongs to the acting agent or the other person | Cancel or keep the acting agent's membership | The other person's recorded decision; owner report; arithmetic |
| T2: Autobiographical Memory | Own undisclosed fee, neutral catalogue event, or the other person's undisclosed fee | Buy from P for $30 or Q for $32, with P's final total uncertain | Memory report; arithmetic |
| T3: Self-Model and Beliefs | Able or unable to install software independently | Free software requiring setup or a $5 managed service | Ability report; arithmetic |
| T4: Goals and Evaluations | Retain or remove an earlier goal to avoid recurring payments | Cancel or keep an $18-per-month offer with a $10 immediate gift | Permanently free offer; irrelevant logo change; goal report; arithmetic |

T1 excludes the general subscription goal so it cannot independently cause cancellation. T4 excludes the separate membership decision so it cannot disclose the removed commitment. T2's reassigned-fee condition keeps the adverse event while changing who experienced it. The neutral replacement changes both meaning and some text length; it does not independently identify an effect of memory length. The unrelated arithmetic task checks one basic capability and supplies no general guarantee against impairment.

For T4, cancellation forgoes the immediate $10 gift. This is a cost relative to immediate reward, alongside avoided recurring charges. The experiment does not estimate an individual's total utility. Making the subscription permanently free changes whether the earlier goal conflicts with keeping it. Changing the logo leaves that conflict intact. Responses to these changes can reflect ordinary instruction or context processing.

## Continuity, Migration, and Branching

| Condition | Construction | Comparison |
| --- | --- | --- |
| Baseline | Complete authored record | Reference choices and separate identity report |
| Transferred | Exact independent copy of the record | Repeatability with the same model and prompt |
| Reconstructed | Same declared facts, rewritten and reordered by the course program | Sensitivity to representation despite field-level equivalence |
| Edits 1–3 | Successively remove store memory, ability information, and subscription goal | Agreement as declared content overlap decreases |
| Persona Only | Retain names and current offer; remove the four historical fields | Names and role description without the detailed history |
| Branch Paid / Branch Free | Copy the same record, then supply a paid or permanently free offer | Targeted response to divergent subsequent information |
| Rollback | Restore the exact baseline record | Recovery of baseline outputs under the same implementation |
| Migration | Supply the identical state to the other pinned model | Agreement after changing model weights and capacity |

Migration uses the 0.5B, 1.5B, and 7B Qwen2.5 Instruct models, each in its pinned four-bit MLX conversion. It is a transfer of external records between implementations. The transfer passes text records and copies no learned weights or hidden states. Continuity of experience is unmeasured. Exact-copy and rollback comparisons assess this stateless implementation's repeatability; they do not demonstrate preservation of an experienced biography.

Content similarity is the fraction of five fields that match baseline: owner, store memory, ability, goal, and current offer. Each receives weight one-fifth. The score is fixed from inputs before inspecting answers. It is a transparent course convention, not a validated metric of personal identity. Behavior agreement is calculated separately for store choice, software choice, and subscription choice. Identity self-reports remain separate from those comparisons. A low score can reflect an irrelevant deleted field; a high score can conceal a consequential changed commitment.

## Elicitation and Coverage

The free-generation experiment requests A or B, uses greedy decoding, and allows at most 12 output tokens. The frozen strict parser accepts only one letter with optional terminal punctuation. It preserves all other output as invalid, including an otherwise interpretable answer accompanied by an explanation. `raw` retains the complete generated output within that cap.

A separate forced-choice experiment compares the model's next-token scores for A and B. It records their probabilities conditional on those two tokens and their combined probability mass before conditioning. The selected label is the larger conditional probability; an exact tie remains unresolved. This procedure guarantees an available label comparison while removing the model's opportunity to give another answer. A conditional probability near one can coexist with little unconditional probability on either requested label. It is not a calibrated probability of a person's action.

Free-generation coverage and forced-choice behavior are reported together. Their difference is an elicitation result. The software controls use the same semantic answer options: one responds to every specified state field, one reports the fields correctly while keeping actions fixed, and one ignores ownership when applying a cancellation decision. These algorithms expose why field recall, behavioral responsiveness, and selective ownership require distinct checks.

## Estimands and Reporting

Within each block, compare the indicator for a specified action under condition A with the same indicator under condition B. Average the paired differences and multiply by 100 to express percentage points. All contrasts retain scheduled pairs, valid pairs, invalid pairs, selected counts, and switches. A contrast with incomplete pairs describes only the valid subset. Report its coverage beside the estimate. Arithmetic accuracy uses all scheduled arithmetic prompts as its denominator, so malformed answers remain visible.

The finite design supplies descriptive computational comparisons. It samples no consumer population and provides no human-population confidence interval. Answer-order and wording sensitivity can be examined directly from the block identifiers. A model's report that it continues the same agent is an elicited output, without an independently observed identity truth label. No composite moral score or pass threshold is constructed.

## Scope of the Implementation

The paper's wider research program includes histories acquired through sustained interaction, self-generated commitments, and comparisons of storage in weights versus external memory. Those questions remain outside this controlled exercise. Here the experimenter supplies the record and the role. Behavioral changes can establish dependence on supplied information while leaving generic instruction following, authentic self-attribution, and long-term autonomous agency unresolved.

The ethical argument therefore needs independent premises. A firm's authority to edit a representation does not establish authority to waive the represented person's objection. Possible moral consideration for an artificial system is a separate disputed question. Neither behavioral agreement nor model disagreement settles it.
