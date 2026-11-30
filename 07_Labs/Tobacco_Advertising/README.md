# Independence, Exposure, and Justification

A cigarette brand links consumption to women's progress. The company can measure audiences and sales; the customer bears the consequences of using the product. Assess the evidence and propose a principle governing the appeal.

[Notes](../../06_Lecture_Notes/cases/Tobacco_Advertising.md) | [Slides](../../05_Slides/C01_Tobacco_Advertising.md) | [Images and Code](../../03_Data_and_Code/Tobacco_Advertising/README.md)

## Midpoint Activity: 25 Minutes

Use slides 22–26, at minutes 75–100. A ten-minute break follows. Form groups representing a prospective customer, a family member, a marketing analyst, and a public-health decision maker. This is public practice; a released assignment brief determines any graded use.

| Minutes | Task | Written Output |
| --- | --- | --- |
| 0–5 | Inspect ads img10494 and img0906 at full size. | One visible feature, one interpretation, and an alternative interpretation. |
| 5–10 | Construct an argument about the campaign. | An empirical premise, a normative premise, and an inference to what the seller ought to do. |
| 10–15 | Propose a campaign-effect design. | Exposure, population, outcome, horizon, comparison, and the main threat to that comparison. |
| 15–20 | Exchange arguments with another group. | The strongest reasonable objection and the strongest reply. |
| 20–25 | Revise the recommendation. | A feasible principle, the persons bearing its burdens, and a condition that would change the judgment. |

The [1974 ad](../../03_Data_and_Code/Tobacco_Advertising/data/ads/img10494/ad.jpg) contrasts workplace exclusion with a modern woman. The [1982 ad](../../03_Data_and_Code/Tobacco_Advertising/data/ads/img0906/ad.jpg) contrasts suppressed ambition with a contemporary woman. The relevant [company report](../../03_Data_and_Code/Tobacco_Advertising/data/raw/virginia_slims_market_analysis.pdf) presents Table 16 on PDF page 29 and discusses endogenous media allocation on PDF page 22.

## Replication Exercises

1. Run the offline pipeline and verification commands in the case README. Locate one transcribed value in each of Tables 11, 14, and 16. Explain the 16-page reconciliation gap without inventing placements.
2. Reproduce the correlation and regression slope. Explain why successful numerical replication leaves the advertising assignment problem unresolved.
3. Inspect every image assigned an autonomy code. Code a second pass independently before comparing with the initial annotations. Preserve disagreements and identify the visible evidence supporting each interpretation.
4. Remove the recurring progress slogan and inspect changed text clusters. Explain why an empty excerpt does not mean an image contains no persuasive content.
5. Trace the female mortality peak to Table 15.9. Report the unit, age standard, population, and year. Explain why the rate cannot be multiplied by a raw population to recover deaths.
6. Compare the held-out model with its baseline. Identify which observations contributed to each fit. Explain why better brand-share prediction does not answer the moral question.
7. Recalculate the synthetic retention values with a shorter horizon. Identify an additional observation needed to distinguish satisfaction from dependence as a source of continuation.
8. Compare the two synthetic outreach allocations. Defend or reject the access constraint through the reasons of affected people rather than through the total alone.

## Optional LLM Prompt

> Read the linked case notes, codebook, provenance, and one selected ad record. Separate visible content, historical evidence, empirical inference, and normative premise. Construct a Kantian maxim and a Scanlonian comparison of feasible principles. Present the strongest reply to your own judgment. Do not infer exposure from archive frequency, initiation from brand share, or campaign-attributable deaths from a national mortality curve. Identify missing evidence by name. Cite file paths and source records for every numerical claim.

Check the response against the image and original table. An LLM's agreement supplies no independent confirmation of a premise.
