# Who Pays, and What Record Comes Next?

A household advocate must decide whether a utility's affordability statement warrants further inquiry. Use the [case notes](../../06_Lecture_Notes/cases/Utility_Calls_and_Household_Costs.md), [three excerpts](../../03_Data_and_Code/Utility_Cost_Recovery/data/excerpts.json), [ten claim records](../../03_Data_and_Code/Utility_Cost_Recovery/data/claims.json), and [source register](../../03_Data_and_Code/Utility_Cost_Recovery/sources.json). This is an ungraded 25-minute activity, placed at minutes 75–100 of the [45-slide case](../../05_Slides/C03_Utility_Calls_and_Household_Costs.md).

## Individual Judgment: Five Minutes

Choose generation recovery, capital trackers, or procurement. Record the speaker, date, service territory, customer class, mechanism, and evidence stage. Write the strongest supported claim in one sentence. Name one source that would change your judgment about the household consequence.

## Group Comparison: Ten Minutes

Compare the initial codes before agreeing on a common interpretation. Preserve each original judgment and explain disagreements. Inspect the strongest offset or alternative explanation. For generation, examine developer payments and projected revenues; for trackers, distinguish investments from customer shares and delivery charges from total bills; for procurement, distinguish the announced fixed-use comparison from the data-center causal share. Use the source locators to read the surrounding context.

| Question | Group Response |
| --- | --- |
| Which people and period does the claim concern? | |
| What stage does the document establish? | |
| Which institutional link remains unresolved? | |
| What evidence most challenges the initial interpretation? | |
| Which next record would resolve a consequential premise? | |

## Recommendation: Five Minutes

Write six sentences that identify the household concern, state the strongest evidence, preserve the strongest counterevidence, name the missing record, propose the next action, and justify that action to the affected people. Compare the burden of a targeted inquiry with the consequences of dismissing a credible concern about an essential service. Distinguish grounds for inquiry from grounds for a finding of unlawful conduct.

## Comparison: Five Minutes

Exchange recommendations with a group investigating a different mechanism. Identify one inference that follows from the record and one transition that requires another record. Explain whether the recommended inquiry changes after considering a guarantee, an offset, or a different effective date.

## Extended Python Exercise

Run the three offline commands in the [example README](../../03_Data_and_Code/Utility_Cost_Recovery/README.md). Explain why the narrow query returns 66 windows yet misses all three known excerpts, while the expanded query returns 227 windows and finds two. Identify the missing tracker excerpt in its full speaker turn. Propose a further query, retain its extra candidates, and independently code their relevance before claiming precision. The known excerpts are a partial positive benchmark, not an exhaustive reference set.
