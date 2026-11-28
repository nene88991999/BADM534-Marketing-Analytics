# Scrutinizing a Public Assurance from Its Source Tables

A town is considering whether to require stronger cost-allocation guarantees before supporting a data-center project. Residents have a paper's tables and an institutional news article. Assess which conclusions these sources support and which statements ought to be corrected.

## Source and Calculation

Read the [case assessment](../../01_Resources/54_Statistical_Forensics/CASE_ASSESSMENT.md), M2 §2.37, M6 §6.52, and M9 §9.86. The [program](../../03_Data_and_Code/Statistical_Forensics/README.md) includes every nonblank slope/SE pair in Tables 1–7, with original precision and source anchors. These are reported summaries; the household and integer-sample examples are synthetic.

```bash
cd 03_Data_and_Code/Statistical_Forensics
python3 table_checks.py
python3 -m unittest discover -s . -p 'test_*.py' -v
```

## Numerical Assessment

1. Select one compatible star category, the ambiguous reference-distribution case, and the 0.101 Wald p-value. Explain why their evidentiary consequences differ.
2. Calculate the rounding envelopes for 0.261 and 0.28. State the correction required if they are intended to describe the same coefficient, and the documentation needed if they refer to different specifications.
3. Reconstruct the 4.04% reference share of observed price growth. Identify the extra evidence needed to allocate its complement among named causes.
4. Derive the feasible SE range for the difference between developer slopes. Explain why a direct contrast needs covariance and why the reported Wald p-value takes precedence over an assumed correlation.
5. Check the fully interacted Table 5 coefficient sums. Retain this compatible case in the report. Identify which further calculation requires the covariance matrix.

## Measurement and Mechanism

Explain why the cost and sales regressions do not jointly identify an infrastructure share. State their observation units, sample differences, and outcome denominators. For the synthetic household example, hold total revenue and use fixed while changing the largest bill increase. Describe evidence that would distinguish the two incidence patterns in an actual utility.

Choose one forensic method that is inapplicable to the reported tables, such as GRIM on a regression coefficient or a randomization-balance test on optimized synthetic controls. Explain the violated condition. A justified decision not to run a diagnostic is part of a complete assessment.

## Publicity, Reasons, and Correction

Reconstruct the HBS subgroup assurance as an argument: empirical premise, additional premise, conclusion. Identify exactly which premise fails. Then construct a separate argument about whether the institution ought to correct it. Include the resident's strongest objection, the communicator's strongest reply, and a feasible alternative preserving the study's supported findings.

Distinguish the established table-to-claim gap from possible consequences for public attention, guarantees, and household losses. Specify records that would establish each downstream link, such as dated hearing citations, contract provisions, and documented decisions. General evidence about exaggeration in health publicity does not demonstrate an effect of this particular article.

Write a short replacement statement retaining the positive overall residential finding, subgroup uncertainty, and measured outcome. The assessment is strongest when every criticism survives the same checks applied to the original claim.

## AI-Assisted Workflow

An agent may propose a transcription or calculation. Verify its entries against the PDF page, preserve decimal strings and footnotes, and ask it to name the test's conditions before executing it. Reject requests to label a paper fraudulent from a numerical mismatch alone. Record every checked entry, including compatible results, and distinguish a source claim from the analyst's inference.

This is optional, ungraded practice. No submission deadline, grading weight, or course-wide AI rule is established here.
