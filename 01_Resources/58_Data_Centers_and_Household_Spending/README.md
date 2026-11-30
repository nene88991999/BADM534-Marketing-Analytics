# Data Centers and Household Spending

The [third case](../../06_Lecture_Notes/cases/Data_Centers_and_Household_Budgets.md) investigates a household-spending mechanism using public data. Its strongest planned negative comparison is a 3.01% apparel gap, with material sensitivity to the comparison group. The case develops a scientifically appropriate reporting process and a moral justification for further inquiry while preserving unresolved causal attribution.

## Public Data

[Affinity Solutions data through Opportunity Insights](https://github.com/OpportunityInsights/EconomicTracker/tree/f624a1d3eb7a0a30a12e07b0d8b12922ca352438) provide residence-based spending indexes. The city-level monthly files contain discretionary categories; the county files contain total spending only. The [dictionary](https://github.com/OpportunityInsights/EconomicTracker/blob/f624a1d3eb7a0a30a12e07b0d8b12922ca352438/docs/oi_tracker_data_dictionary.md) and [processing documentation](https://github.com/OpportunityInsights/EconomicTracker/blob/f624a1d3eb7a0a30a12e07b0d8b12922ca352438/docs/oi_tracker_data_documentation.md) explain indexing, geography, masking, and provider changes. The [reuse instructions](https://github.com/OpportunityInsights/EconomicTracker/blob/f624a1d3eb7a0a30a12e07b0d8b12922ca352438/README.md) require provider attribution and links to the tracker and accompanying paper.

The [frozen inputs and complete code](../../03_Data_and_Code/Data_Centers_and_Household_Spending/README.md) include checksums and preserve every specified comparison. Underlying household transactions and bills remain unavailable to this analysis.

## Institutional Timeline

| Primary Record | Evidence and Scope |
| --- | --- |
| [City utility presentation, July 9, 2024](https://www.memphistn.gov/wp-content/uploads/2024/07/xAI-water-and-electric-7-9-24-final.pdf) | Utility availability discussions began in March 2024; requested power still required approvals |
| [Supplier announcement, October 28, 2024](https://nvidianews.nvidia.com/news/spectrum-x-ethernet-networking-xai-colossus) | Confirms an operational 100,000-GPU cluster by that date; does not establish the exact first-operation date |
| [Utility update, May 5, 2025](https://www.mlgw.com/images/content/files/pdf/new/5-5-25%20xAI%20Update.pdf) | Reports 150 MW grid service, specified upgrades funded by xAI, and payment of the prevailing industrial rate |
| [Utility budget announcement, October 4, 2023](https://www.mlgw.com/news/news_fy24budget) | Proposes a multi-year rate increase before the project's arrival, including reliability and grid investments |
| [Utility annual report for 2024, note 15](https://www.mlgw.com/images/content/files/pdf/about_pdf/2024AR.pdf) | Records the local multi-year rate action and the October 2024 TVA wholesale increase |

These records permit a chronological assessment. They do not establish every eventual generation, capacity, environmental, or household cost. A contemporaneous utility statement is evidence to assess against accounts, contracts, rate orders, and household experience.

## Methods and Interpretation

- [(Abadie, 2021)](https://economics.mit.edu/sites/default/files/publications/jel.20191450.pdf) explains synthetic-control feasibility, comparison suitability, and diagnostic checks. The case uses an explicitly specified regularized comparison, with held-out pre-period prediction and donor omissions.
- [(Simonsohn et al., 2020)](https://www.nature.com/articles/s41562-020-0912-z) motivates disclosure of specification dependence. The case preserves the full grid; its descriptive display and geographic ranks are not a reproduction of the paper's joint inferential procedure.
- [(Meeks et al., 2026)](https://ceepr.mit.edu/workingpaper/who-pays-for-growth-evidence-from-datacenters-and-the-grid/) studies utility rate incidence and institutional heterogeneity. Its facility inventory uses a commercial source. It is related evidence, not a public-data replication performed by this case, and its utility outcome differs from household discretionary spending.
- [(Scanlon, 1998)](https://www.hup.harvard.edu/books/9780674004238) supplies the framework for objections to misleading public assurances and proportionate inquiry into personal burdens. The application does not attribute a statistical rule to the philosophical source.

## Contrast with the Existing Price Case

The course's [paper companion](../41_Statistical_Claims_and_Decisions/PAPER_COMPANION.md), [power discussion](../41_Statistical_Claims_and_Decisions/HBS_REVIEW.md), and [HBS coverage](https://www.library.hbs.edu/working-knowledge/blaming-data-centers-for-higher-electric-bills-its-not-that-simple) identify the earlier estimand and the overextended subgroup reassurance. The third case applies the same standard to an apparently adverse spending result. Its ontological criticism concerns substituting a convenient observable for household burden, affordability, and agency. It does not claim that transparency alone validates a causal counterfactual.
