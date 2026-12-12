# Pricing Research and Course Verification

Revision: `pricing-rules-and-public-justification`.

## Sources and Reading Scope

The [11-record catalog](pricing_sources.json) covers the requested paper and related philosophical, economic, behavioral, and research-ethics sources. The 90-page *Unjust Prices* working draft was read in full. Other entries specify selected passages, abstract-only inspection, or reuse of previously inspected course readings. The review does not claim an exhaustive reading of the entire bibliography or all related scholarship.

Six newly retained PDFs are local reference copies in the ignored `readings/04_Pricing_Rules/` folder. File sizes, SHA-256 hashes, page counts, and Git exclusions were checked. The requested file has 90 pages and printed pagination 101–190; the catalog distinguishes its forthcoming journal header and SSRN revision metadata from publication status. The Yale download for the historical public-utility essay returned verification HTML, so only its inspected abstract is used. The market-knowledge article was read in an online transcription after its PDF endpoint failed certificate validation.

The review preserves counterarguments and consequential limits. Historical fairness responses are descriptive. Economic welfare criteria need explicit premises. Corporate-experimentation defenses include qualifications concerning consent and risk. The disaster-pricing draft postpones model estimation and welfare counterfactuals. No confidential data were reestimated, no study-specific power calculation was performed, and no current legal finding is asserted.

## Teaching Changes

M2 §2.39 defines price observations and comparison conditions. M6 §6.60 compares experimental alternatives. M8 §8.37 separates policy objectives. M9 §9.92 develops public comparability, historical arguments, fairness judgments, individual reasons, and the relationship between records and explanation. The hypothetical pricing exercise is optional and ungraded.

Sessions 3, 9, and 14 retain their existing slide and time allocations. The revision changes slide 34, slide 40, and slide 38 respectively. The shared figure in Session 14 continues to identify its household-cost example and adds a retail application in the explanatory text. Artwork and analytical figure sources remain unchanged.

## Verification Scope

The lecture-note builder and the three affected slide builds completed. Generated Markdown and LaTeX companions carry the same substantive content. The combined lecture PDF was regenerated with session bookmarks. The slide checker verified 15 sessions, 45 slides per session, 675 scheduled slides, 170 minutes per meeting, and all 15 midpoint activities. It checked 1,072 local links. The lecture-code checker verified 165 matching, syntactically valid source blocks; this update adds no numerical calculation or claim of newly executing every existing example.

Rendered review covered each revised slide and the added prose with its page continuations in both note volumes. A short continuation at the end of M2 was tightened before the final build. The build logs contain underfull-box and existing package-encoding warnings; no overfull-box or unresolved-reference warning was found in the checked outputs. Review concerns the changed material, rather than a fresh visual inspection of every preexisting page.

Release checks also cover the explicit LLM-context paths, relative links in changed Markdown, JSON syntax, source-file exclusions, and the absence of tracked private collaboration folders. The final PDF counts are recorded in `course.json`. Downloaded originals and temporary extraction or rendering files are excluded from publication.
