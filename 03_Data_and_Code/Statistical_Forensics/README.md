# Statistical Forensics from Published Tables

Assess whether reported quantities are mutually compatible and whether they support a public conclusion. The input contains all 48 nonblank slope estimates, standard errors, and significance labels in Tables 1–7 of the data-center paper (Rana et al., 2026). The original panel is unavailable to this example. Observations are utility-quarters; utilities are the clustering units.

## Run

Use Python 3.10 or later and the SciPy dependency in `requirements.txt`:

```bash
python3 table_checks.py
python3 -m unittest discover -s . -p 'test_*.py' -v
```

The example ran with Python 3.13 and SciPy 1.15.3. Six tests cover exhaustive synthetic sample feasibility, independent Gaussian integration, rounding, reference distributions, covariance bounds, and equal-average counterexamples. Complete matching Python appears in M2 §2.37.5.

## Inputs and Outputs

- [Transcribed entries](data/reported_coefficients.csv) retain displayed precision as strings, source page, row, column, units, period, observation count, and utility count. [Provenance](data/provenance.json) identifies the exact source PDF and checksum.
- [Coefficient checks](results/coefficient_checks.csv) report every screened coefficient under normal and Student references. Compatibility means at least one unrounded pair within the rounding envelopes matches the displayed star category.
- [Intervals](results/reported_intervals.csv) contain four selected estimands and conservative outer limits allowing displayed rounding. These are scalar approximations using reported clustered SEs.
- [Summary](results/summary.json) contains the reported contrast, covariance bounds, descriptive arithmetic, and explicitly synthetic integer examples.
- [Household counterexample](results/synthetic_household_incidence.csv) holds total revenue and consumption fixed while changing who pays. It is a logical counterexample, with no estimate of actual household incidence.
- [Manifest](results/manifest.json) identifies input, program, and result bytes. CSV output uses LF line endings for portability through Git.

## Interpretation

All 48 star labels are compatible under a normal reference. Table 2, column 4 is incompatible with a Student reference having 40 degrees of freedom; the table note does not specify that reference, so this is a convention to resolve, not a demonstrated reporting error. The explicit reported Wald p-value 0.101 remains above 0.10 throughout its rounding interval. The p. 25 comparison value 0.28 and Table 2's 0.261 have disjoint rounding intervals.

The table checks support correction of specific statements. They do not establish fabrication. The [case assessment](../../01_Resources/54_Statistical_Forensics/CASE_ASSESSMENT.md) traces the numerical findings to failed inferential premises and the HBS coverage. The [method guide](../../01_Resources/54_Statistical_Forensics/README.md) explains where GRIM, GRIMMER, randomization tests, and digit checks apply.

## Data Dictionary

`coefficient` and `standard_error` preserve source decimals. `stars` counts displayed asterisks; `utilities` and `observations` are reported sample counts. `treatment=Ratio` means cumulative capacity divided by pre-treatment peak demand, expressed in percentage points. `normal_p_min/max` allow all values in the rounding envelopes; `student_p_min/max` additionally assume degrees of freedom equal to utilities minus one. No covariance is filled in. The contrast bounds range over correlations from −1 to 1, holding the printed marginal SEs fixed.

The sample-feasibility enumeration is limited to small synthetic integer samples, uses the sample SD with denominator n−1, and includes rounding ties conservatively. Regression coefficients and revenue-per-MWh outcomes have no integer lattice on which to apply GRIM. Passing a numerical screen establishes compatibility with that screen alone.
