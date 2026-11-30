# Results

`observed_summary.json` and `bag_decomposition.csv` contain the historical fee reconciliation and current bag comparison. Food plus charged fees equals USD 14.97, 50.66, and 52.45 for one, four, and five pilot items, before tax and tip. Moving from four to five items increases food spending by USD 10.49 and reduces fees by USD 8.70, leaving USD 1.79 additional pretax spending.

`service_rates.csv`, `cluster_summary.csv`, and `cluster_sensitivity.csv` describe 29 available fee schedules within the 30-menu convenience sample. `evidence_paragraphs.csv`, `text_cluster_terms.csv`, and `text_retrieval.csv` support close reading of the selected complaint paragraphs.

Every table under `synthetic/` uses generated data or specified model parameters. The simulated experiment estimates a 2.90-percentage-point completion difference, with a 95% interval from −1.86 to 7.66, and a −15.31-point understanding difference, with an interval from −19.48 to −11.15. These are teaching outcomes, not Grubhub treatment effects. Both outcomes and the full synthetic records are retained.

The eight files in `figures/` are editable TikZ. `verification.json` records executed numerical checks. Source hashes and the command in the main README allow an independent offline run.
