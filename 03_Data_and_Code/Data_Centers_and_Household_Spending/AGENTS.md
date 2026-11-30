# Agent Guide for Data Centers and Household Budgets

Read `PROTOCOL.md`, `DATA_DICTIONARY.md`, and `results/README.md` before interpreting an estimate. This is the third teaching case, with actual public card-spending aggregates and original code.

- Keep the complete 108-estimate specification grid, 54 ranked discretionary estimates, and placebo grid. A selected negative estimate is exploratory.
- Describe the result as a spending comparison unless additional evidence establishes causal attribution. No empirical finding of misconduct, electricity-bill pass-through, or household welfare loss is established by this package.
- Preserve positive outcomes, the Cleveland omission that reverses the apparel sign, and institutional facts about rate timing and connection-cost payment.
- City ID 20 means Shelby County in this release. Do not relabel it as the City of Memphis or the full metropolitan statistical area.
- Do not sum category indexes or multiply an index gap by population to create a dollar harm estimate.
- The source files are pinned and checksum verified. Preserve exact CSV bytes. The source data's public-use terms require attribution to Affinity Solutions and Opportunity Insights.
- `study.py` is original course code. The weights use pre-period observations only. Keep the fit window, ridge penalty, and outcome roles documented when changing them.
- After changes, run the analysis, independent tests, and `sync_notes.py`; rebuild the notes and case deck. The standard course schedule remains unchanged.
- Use the existing paper's actual estimates and HBS's separately authored coverage when contrasting claims. Transparent reporting is not proof of superior causal identification.
