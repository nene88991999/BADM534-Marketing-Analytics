# Data-Center Power and Interpretation

Regulators need a bound on consequential electricity-price exposure before treating an imprecise estimate as reassurance. This example reconstructs published coefficients and examines detection, positive harm margins, equivalence, subgroup contrasts, donor concentration, and the variation used by a post-entry fixed-effects regression.

The [complete assessment](../../01_Resources/41_Statistical_Claims_and_Decisions/DEEPER_POWER_ASSESSMENT.md) and its [PDF](../../01_Resources/41_Statistical_Claims_and_Decisions/DEEPER_POWER_ASSESSMENT.pdf) provide the interpretation, formulas, source locations, and empirical reanalysis requirements. The original [paper](../../01_Resources/41_Statistical_Claims_and_Decisions/RanaKapsNetessine_WorkingPaper2026.pdf) is retained unchanged.

The [internal-consistency assessment](../../01_Resources/41_Statistical_Claims_and_Decisions/INTERNAL_CONSISTENCY_ASSESSMENT.md) and [PDF](../../01_Resources/41_Statistical_Claims_and_Decisions/INTERNAL_CONSISTENCY_ASSESSMENT.pdf) identify an impossible relationship between full-inventory and large-facility capacities in Table A.3, reconcile significance stars and donor summaries, and distinguish reporting discrepancies from empirical reanalysis requirements.

## Inputs and Scope

- `reported_estimates.csv`: 50 coefficient–SE pairs from Tables 1–7 and two Table 5 prose combinations. Outcomes are average residential or industrial electricity prices, utility cost per MWh, and quarterly electricity sales. Treatment units are MW or percentage points of capacity relative to pre-anchor peak demand. These are rounded published estimates with utility-clustered SEs.
- `donor_diagnostics.csv`: 42 industrial and 41 residential utility rows from Tables B.6–B.7. Each row reports pre-treatment RMSPE, the source's normalized RMSPE, number of positive-weight donors, and largest weight. The full donor vectors and donor identities are unavailable.
- Scenario choices are explicit in `analyze.py`: fixed positive monetary margins, hypothesized effects, alternative coefficient correlations, precision multipliers, bounded bias, hypothetical utilization, and candidate multiplicity families. They are original course scenarios, not estimates of underlying utility conditions.
- The fixed-effects illustration is a separate synthetic four-utility, twelve-quarter design. It verifies absorption of initial capacity in utility fixed effects without reconstructing the empirical sample.

This is a reported-table assessment, not a re-estimation of the utility panel. Power conditions on the published SE. The analysis does not add a generic clustering inflation factor or estimate the actual magnitude of bias, donor overlap, or effective regression-cluster count.

## Reproduction

Use Python with NumPy, SciPy, and Matplotlib. The verified environment used Python 3.13; exact package versions appear in `manifest.json`. No downloaded author code, model endpoint, or utility microdata is used. `pypdf` is also required for `consistency.py` and PDF verification.

```bash
python analyze.py
python consistency.py
python -m unittest discover -s . -p 'test_*.py' -v
```

Run from this directory, or invoke the script by path from the repository root. If the environment does not allow a home-directory Matplotlib cache, set `MPLCONFIGDIR` to a writable temporary directory. Analytical outputs use no random seed; the simulation-based test uses seed 20261203 and the random-simplex test uses seed 56. Tests complete without an internet connection.

`analyze.py` writes 13 CSV tables, `summary.json`, and four original figures in PDF and PNG form. `precision.csv` is the complete table-level assessment, including normal intervals, a separate $t_{G-1}$ reference sensitivity, and 80% and 90% normal MDEs. Every plotted number has a numerical companion. Figures use consistent axes where comparisons share units, and line styles or markers supplement color.

`consistency.py` uses `capacity_summaries.csv`, `reported_stars.csv`, the original coefficient and donor inputs, and the retained source PDF. It requires pypdf in addition to NumPy and SciPy. It writes seven CSV tables and a JSON summary to `results/consistency/`. Printed decimal precision is retained for rounding envelopes; counts are exact integers. Image checks compare decoded payload hashes, with no numerical recovery of plotted curves. The source hash is checked before execution so a new paper version requires a deliberate transcription review. No random simulations are used in this program.

The report can be rebuilt with `build_report.py`, Pandoc, and a TeX engine supporting XeLaTeX-style Unicode fonts. The verified build used Tectonic. Pass installed binary paths through the documented arguments. No dependencies are installed by the script.

```bash
python build_report.py --pandoc /path/to/pandoc --tectonic /path/to/tectonic
python build_report.py --assessment consistency --pandoc /path/to/pandoc --tectonic /path/to/tectonic
```

## Source, Rights, and Verification

Source: Vishrut Rana, Christian Kaps, and Serguei Netessine (2026), *The Cost of Intelligence: Impacts of AI Data Centers on US Electricity Prices*, September 30 manuscript, SSRN metadata revised October 12, 42 pages, [SSRN](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7580459). The source's retained rights record reports CC BY 4.0; this directory contains attributed numerical transcriptions and original calculations. The existing [source review](../../01_Resources/41_Statistical_Claims_and_Decisions/SOURCE_REVIEW.md) retains the document's access and rights details. Method references and their reading scopes appear in the assessment and the [modern-power catalog](../../01_Resources/51_Modern_Power_and_Harm_Bounds/catalog.json).

See [DATA_DICTIONARY.md](DATA_DICTIONARY.md) for units and [VERIFICATION.md](VERIFICATION.md) for executed checks and their limits. Optional discussion remains ungraded and establishes no new assessment policy.
