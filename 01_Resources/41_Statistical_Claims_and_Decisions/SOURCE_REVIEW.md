# Sources, Rights, and Review Scope

Checked November 26, 2026. Original annotations, simulations, calculations, and analytical figures were written for the course. No third-party code was executed.

## Statistical Sources

Lakens's *Improving Your Statistical Inferences*, Chapters 1 and 9, were read for p-value interpretation, repeated-experiment distributions, equivalence, interval hypotheses, and threshold justification. The book identifies CC BY-NC-SA licensing in its [preface](https://lakens.github.io/statistical_inferences/). The course links the chapters and uses independently written Python and original examples. It does not mirror the book or its figures.

## Electricity Paper and Communication

Rana, Kaps, and Netessine's 42-page October 2026 working-paper version was read, including the methods, results, discussion, and Appendix A/B tables. The reading copy was already available locally and is preserved unchanged. Its [SSRN record](https://papers.ssrn.com/sol3/papers.cfm?abstract_id=7580459) identifies Creative Commons Attribution 4.0 licensing. The file hash and author order are recorded in `manifest.json`. Public full-page retrieval of SSRN was restricted, while indexed metadata confirmed its license and date. The paper's original utility panel and analysis code were not available in this review.

The HBS article was read directly. Its statement about four large firms is academic public communication. Its future-price qualification is retained. A targeted indexed-web search for company posts and a direct X search did not establish company dissemination; the X browser required authentication. Course notes identify the verified speaker and do not attribute a post to a company without evidence.

[Apple's Environmental Progress Report 2026](https://www.apple.com/environment/pdf/Apple_Environmental_Progress_Report_2026.pdf) was checked at pp. 95 and 99, which distinguish owned data centers from colocation. This supports the conceptual warning about inferring a facility business model from an owner-list complement. It does not establish which specific Apple facilities enter the paper's estimation sample. The report is linked, not redistributed.

## Philosophical Sources

*Groundwork* (Kant, 1785, second section) supplies the universal-law and humanity formulations. The public-domain translation is already held in the course's Marketing Dialectics collection. *Norms and Necessity* (Thomasson, 2020b) distinguishes requirements, permissions, and reports about rules; the checked publisher record and existing passage notes support the focused course application. *Rethinking Metaphysics* (Thomasson, 2025, Chapter 9), supplies functional assessment of concepts; its publisher abstract and existing notes were consulted. No claim of a new full-book reading is made.

The agency application distinguishes observed conduct, endorsement, and authority; it also distinguishes aggregate fit from identification of a process. Instructor-supplied conceptual notes informed that application. Those notes, unpublished manuscripts, and private research data are not included or linked in the public course repository. Third-party philosophers retain attribution. Confucian concepts refer to the existing primary-text discussions in M9 §§9.10–9.11.

## Scope of Verification

Published coefficients were visually checked against Tables 2, 4, and 7. The program calculates normal-approximation intervals and sensitivity at fixed reported standard errors. It does not re-estimate synthetic controls, recover coefficient covariance, identify household incidence, or establish actual policy harm. The critique distinguishes demonstrated interpretation problems from design concerns that require replication. See the [verification record](../../03_Data_and_Code/Statistical_Inference/VERIFICATION.md).

## Logic and Inverse Power

The locally held Cowles version of *Power in Econometric Applications* (Andrews, 1986) was visually read at printed pp. 1–8 (PDF pp. 3–10), including motivation, nuisance parameters, directions, and inner/outer inverse-power functions. Its published 1989 Econometrica record, 57(5), 1059–1090, DOI 10.2307/1913623, was verified. The [Cowles copy](https://cowles.yale.edu/sites/default/files/2022-08/d0800.pdf) is linked; redistribution permission was not established. The original course implementation uses noncentral chi-squared inversion under explicitly stated fixed Gaussian/Wald conditions. The published record and read working-paper passages are distinguished from an unperformed full reading of the final journal version.

*Reasoning with Protocols Under Imperfect Information* (Pacuit and Simon, 2011) was read at printed pp. 412–415 from a locally held copy. These passages distinguish possibilities, abilities, information, and permissible action. The course links the [original publication](https://doi.org/10.1017/S1755020311000190) and supplies its own household application. The source does not assess the electricity paper. Instructor philosophical-logic notes informed the constructions and scope distinctions; private notes and manuscripts are neither copied nor linked in the public repository.

## Institutional Sources

Read the full syndicated Bloomberg report of January 6, 2026, the Ohio Power service-process and effective-date information, the complete February 17, 2026 Chang concurrence, and EIA measurement/table descriptions. Rechecked paper pp. 14–18 and 32. The [institutional record](INSTITUTIONAL_ASSESSMENT.md) preserves dates, jurisdictions, source status, and the distinction between possible exposure and demonstrated sample contamination. No actual project histories or household bills were recovered.

## Publication and Public Communication

*On Liberty* (Mill, 1859, chapter II, paragraphs 1–10) and the Center for Open Science's Registered Reports description were read for the distinction between preserving inquiry and reviewing a claim before publication. Wendy's February 27, 2024 digital-news statement was read as company communication about intended pricing. It establishes neither realized customer benefits nor a connection to the data-center paper. The [communication guide](PUBLIC_COMMUNICATION_AND_PUBLICATION.md) records the distinct speakers and evidence. The contractualist and stakeholder reading scopes are recorded in their [supplemental catalog](../15_Marketing_Dialectics/07_Stakeholders_and_Reasons/catalog.json).

The hypothetical Harvard/Wharton headline is a course construction. The verified HBS article is separate evidence. Actual use of the paper to dismiss residents in a specific proceeding remains unverified.

## Public Coverage Comparison: November 27, 2026

The linked HBS (Kost, 2026), TheEnergyMag (Zhao, 2026), and Washington Post (Osaka, 2026) pages were read directly, including their body text and qualifications. Bibliographic dates and authors are recorded in `catalog.json`. The HBS historical developer claim is assessed as overstatement against Table 4. TheEnergyMag explicitly preserves the distinction between nonrejection and absence. The third article is linked for student comparison. The pages are not mirrored in the course repository; new annotations and exercises are original course material.

Table 4, printed/PDF page 26 of the existing reading copy, was extracted and visually rechecked. The teaching calculation uses the preferred residential column: coefficient 0.158, clustered SE 0.160, 627 observations, 41 treated utilities, and direct equality-test p=0.101. Its interval is a normal approximation from reported summaries. The comparison does not re-estimate the utility panel or establish downstream policy effects. Prior company-dissemination searches remain inconclusive; the three news pages are evidence of public coverage.

## December 3, 2026 Additions

The [calibration record](PVALUE_CALIBRATION.md#source-and-reproduction-record) identifies the Miller post, the primary SBB derivation, and the limited Held–Ott reading scope. The [study comparison](STUDY_COMPARISON.md#reading-scope-and-rights) records the selected MIT working-paper passages, EPRI brief and working-paper pages, and the source-table interpretation. Additional source PDFs remain local and excluded from publication. Their URLs, versions, and hashes are in `manifest.json`; no upstream code or empirical panel was executed.

## Conditional Sign and Magnitude Errors

(Gelman and Carlin, 2014), *Beyond Power Calculations: Assessing Type S (Sign) and Type M (Magnitude) Errors*, *Perspectives on Psychological Science*, 9(6), 641–651. DOI: [10.1177/1745691614551642](https://doi.org/10.1177/1745691614551642). The [author manuscript](https://sites.stat.columbia.edu/gelman/research/published/retropower20.pdf) and publisher definitions were inspected on December 3, 2026. Reading scope: introductory design discussion and definitions of conditional sign and magnitude errors; no claim of a complete proof review. The source motivates original fixed-normal calculations in [the deeper assessment](DEEPER_POWER_ASSESSMENT.md). Its PDF has not been republished. Source availability does not establish redistribution rights.

## Internal Consistency Assessment

On December 3, 2026, Tables 1–7 and A.1–A.4 were checked against extracted text, with rendered inspection of the regression tables and the critical capacity entries. Tables B.5–B.7 were recomputed from the existing numerical transcription. The 42-page source hash remains unchanged. The [assessment](INTERNAL_CONSISTENCY_ASSESSMENT.md) distinguishes a within-table accounting contradiction, prose-table discrepancies, reference-distribution sensitivity, and passing numerical checks. Original programs and transcriptions are retained in the [analysis package](../../03_Data_and_Code/Data_Center_Power/README.md).

The [Giorcelli–Li discussion](https://blog.karthiktadepalli.com/p/giorcelli-li) (Tadepalli, 2026, December 2, *Uncovering research errors with AI audits*) motivated arithmetic feasibility, statistical reporting, duplicate screening, and replication-provenance checks. The post was read in the preceding source assessment; a later direct web-tool retrieval failed. No findings about a different paper are treated as evidence against the data-center paper. The post and third-party replication files are not mirrored here.

The [first author's listing](https://vishrutrana.com/), [second author's paper page](https://christiankaps.com/papers/cost-of-intelligence-ai-data-centers-electricity-prices.html), and indexed SSRN metadata were checked for replication links. Exact-title web searches did not locate a public archive. This is a bounded availability check, not a claim that no archive exists. No author correspondence or execution of downloaded author code occurred.
