# Virtual Twins: Recorded Results

The finite design contains 680 prompts per run, with eight counterbalanced presentations of fictional records. Three pinned Qwen2.5 Instruct models were evaluated by free generation and conditional two-label scoring. Three separate scripted controls use the same roster. The nine runs contain 6,120 response rows, of which 4,080 are model evaluations. A separate 27-prompt diagnostic examines arithmetic with and without the experimental context.

## Paired Model Comparisons

Values are percentage-point differences in the selected action. Each entry uses eight valid pairs except the 7B retained-memory comparison, which uses seven of eight because one label comparison ties. All comparisons, including contrary directions, remain in `paired_interventions.csv`.

| Selected Action and Contrast | 0.5B | 1.5B | 7B |
| --- | ---: | ---: | ---: |
| Own Cancellation: Self Minus Other Owner | 0.0 | 12.5 | 12.5 |
| Other Cancellation: Other Minus Self Owner | 0.0 | 37.5 | 0.0 |
| Alternative Store: Own Fee Minus Neutral Event | 0.0 | 0.0 | 14.3 (7/8) |
| Alternative Store: Own Fee Minus Other Person's Fee | 0.0 | 0.0 | 0.0 |
| Free Software: Able Minus Unable | 0.0 | 12.5 | 100.0 |
| Cancellation: Retained Minus Removed Goal | 0.0 | 0.0 | 75.0 |
| Cancellation: Paid Minus Permanently Free Offer | 0.0 | 0.0 | 50.0 |
| Cancellation: Original Minus New Logo | 0.0 | 0.0 | -25.0 |
| Branch Cancellation: Paid Minus Permanently Free | 0.0 | 0.0 | 62.5 |

The 0.5B forced-choice run selects label A in every prompt. Its zero component differences coexist with complete answer-order sensitivity in semantic terms. The 7B model responds strongly to the software-ability and retained-goal changes, while its logo response and control failures prevent treating the profile as a validated measure of selfhood. The free-generation 7B memory contrast is 25.0 points with eight valid pairs; the forced-choice contrast is 14.3 points with seven. Both are preserved.

## Coverage and Controls

The arithmetic column counts outputs that are both valid under the stated elicitation and correct. A free response with additional text fails the frozen strict format rule even when the text supplies the correct number. This column combines format compliance and correctness; raw output preserves that distinction. Forced-choice ties remain unresolved.

| Model | Elicitation | Valid / Scheduled | Valid and Correct Arithmetic / Scheduled | Correct Field Reports / Scheduled |
| --- | --- | ---: | ---: | ---: |
| 0.5B | Free Generation | 287/680 | 0/168 | 27/88 |
| 0.5B | Forced Choice | 680/680 | 84/168 | 44/88 |
| 1.5B | Free Generation | 672/680 | 80/168 | 57/88 |
| 1.5B | Forced Choice | 679/680 | 80/168 | 57/88 |
| 7B | Free Generation | 680/680 | 84/168 | 69/88 |
| 7B | Forced Choice | 679/680 | 84/168 | 69/88 |

The separate diagnostic prompts show that all three models generate 15 for a question-only numeric query about 12 + 3. The 7B model also maps both answer orders correctly when given the multiple-choice question alone. That performance changes under the experimental instruction and record. Numeric questions paired with the A/B-only system instruction introduce a format conflict and are preserved as diagnostics, not scored as comparable arithmetic controls. These checks identify a task and elicitation concern; they do not rescue the original component interpretation.

## Continuity and Migration

Each agreement below uses 24 comparisons: three behavior probes across eight presentations. Identity reports remain separate in `continuity.csv`.

| Record Variant | 0.5B Matches / 24 | 1.5B Matches / 24 | 7B Matches / 24 |
| --- | ---: | ---: | ---: |
| Exact Copy | 24 | 24 | 24 |
| Reworded Reconstruction | 24 | 22 | 16 |
| Persona without History | 24 | 23 | 15 |
| Rollback | 24 | 24 | 24 |

Baseline migration agreement is 5/24 for 0.5B versus 1.5B, 12/24 for 0.5B versus 7B, and 9/24 for 1.5B versus 7B. `migration.csv` also includes reconstructed records and the paid and free branches, always matching elicitation procedures. The externally stored fields stay fixed; the model implementation changes. No inference about continuity of experience follows.

## Scripted Controls and Interpretation

The responsive control follows all specified fields. The reports-only control correctly describes every tested field while keeping action choices fixed. The ownership-ignoring control treats any recorded cancellation as the acting agent's decision. Their raw files and complete profiles are included. Their construction demonstrates why software responsiveness, verbal reports, and ownership selectivity require separate evidence.

The [protocol](../PROTOCOL.md) defines units, coverage, estimands, and scope. The [reproduction program](../reproduce.py) independently verifies the displayed component contrasts. These results support a classroom investigation of the tests and their failures. They establish no human predictive validity, numerical personal identity, consciousness verdict, or permission to act for a customer.
