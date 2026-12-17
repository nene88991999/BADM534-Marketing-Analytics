# Scanlonian Audit: 50 Marketing Science Papers, 2020–2025

## Teaching Materials

- [Scanlonian Audit](SCANLONIAN_AUDIT.md): 50 paper assessments with source evidence, competing principles, individual reasons, defenses, and revision conditions.
- [Student LLM Instructions](AUDIT_WITH_LLM.md) and [Report Template](AUDIT_TEMPLATE.md): a provider-neutral workflow, reusable prompts, evidence ledger, separate defense, and human verification.
- [Machine-Readable Case Index](AUDIT_INDEX.json): stable IDs, source versions, and provisional conclusions.
- [TikZ Workflow](../../06_Lecture_Notes/figures/M09_scanlonian_audit.md): editable source, PDF, and text explanation.
- [Reading Record](READING_RECORD.md): passages, versions, and access for each selected paper.
- [Review Protocol](REVIEW_PROTOCOL.md): coverage and the reasonable-rejection assessment.
- [Complete Metadata Inventory](INVENTORY.md) and [JSON](inventory.json): publication records and individual retrieval outcomes.
- [Mohist Companion](../59_Mohist_Dialectics/MARKETING_DIALECTICS.md): standards, analogy, constrained choice, and inclusive concern.

## Coverage and Remaining Gaps

The inventory covers final issue years 2020–2025, volumes 39–44 and 36 volume–issue pairs. This is six calendar years. Crossref supplied 458 records: 350 research articles, one database report, three practice-prize reports, 24 editorials/comments/corrections, one memorial, and 79 notices. DOI years and online-first dates can differ from issue years. OpenAlex supplied supplementary public access locations. An attempted DBLP cross-check returned access challenges, so independent completeness has not been established.

Public copies for **73 distinct papers are saved as PDFs**, and one additional paper is saved as author-hosted web text. The PDF directory contains 75 files because multiple versions of the retargeting and privacy-preference papers are retained. Public full text for two further selected papers was inspected through the web index but could not be downloaded as a complete local file. The complete journal corpus has **not** been downloaded. Recorded access locations and targeted author searches were attempted; additional public copies may exist. Every unresolved record remains in the inventory.

The 50 cases draw on selected passages from 47 downloaded PDF papers, one downloaded author web text, and two public texts viewed online. The public versions include dated working papers and a conference version; equivalence to final journal text is not assumed. The full corpus has not been substantively read. File identity checks and title screening do not establish a paper's methods, findings, or ethical implications. Case selection is purposive and affected by public access. It provides neither a ranking of unethical authors nor an estimate of the prevalence of objectionable research.

## Provenance and Verification

Original public copies, raw metadata, and extracted text stay in ignored local directories. Public GitHub files contain original teaching analysis, metadata, and source links. Author manuscripts can differ from published papers. Version dates for the selected cases are recorded explicitly; other repository copies retain a version-verification caveat. No institutional account, purchased access, or access-control bypass was used.

The retrieval process checks response status and PDF signatures, then records URL, file size, and SHA-256. The verification program checks PDF structure and title correspondence in the opening pages. Two downloaded files were rejected after visual inspection showed unrelated works; the food-labeling record was subsequently replaced with a matching public manuscript. The scanned rankings paper was checked visually. A successful download is therefore separate from a verified match. Public availability does not establish permission to republish.

Local PDFs preserve figures, tables, and appendices. Automated text extraction can lose columns, mathematical symbols, Chinese characters in the related philosophical collection, and scanned text. The author-hosted decoy transcription contains malformed tables and broken footnote links; it was used for the cited prose and sections, with this limitation retained. The source-specific reading record identifies the material actually examined. No downloaded research code was executed and no empirical result was independently replicated.

## Reproducing Access and File Checks

`download_public_copies.py` uses Python's standard library and `curl` to try recorded public locations. It stops using hosts that return access or rate-limit errors and retains access gaps. Newly retrieved PDFs receive a pending identity status. `verify_downloads.py` requires `pypdf` and checks their structure and title correspondence. Its automated match should be supplemented by visual inspection when extraction fails or a source version changes.

```bash
python3 01_Resources/60_Marketing_Science_Scanlon_2020_2025/download_public_copies.py
python3 01_Resources/60_Marketing_Science_Scanlon_2020_2025/verify_downloads.py
```

Review and reconcile any changed access counts and version records before revising this README. Downloading a new version does not extend the prior reading scope to that version.

The [verification record](VERIFICATION.md) identifies the checks completed for this release. Source verification, compilation, visual inspection, and empirical replication are distinct activities.

## Course Placement

M9 §9.94 develops the distinction between commercial effectiveness and justified use. Session 14 offers the cases within its existing 25-minute discussion. The collection also supports consumer choice in M4, social advertising in M5, interpretation of experiments in M6, and objective selection in M7. Activities remain optional teaching resources and establish no new assessment requirements.

## Claim Transitions and the Principle of Use

The [student workflow](AUDIT_WITH_LLM.md#31-trace-the-transitions-between-claims) and [report template](AUDIT_TEMPLATE.md#transitions-from-evidence-to-action) now include a table connecting the measured target, prediction, causal interpretation, welfare, individual burdens, and permission. Use [From Prediction to Permission](../../07_Labs/Evidence_Standards/PREDICTION_TO_PERMISSION.md) for a hypothetical practice case. The 50 selected papers and their completed case assessments remain the same; the addition strengthens the procedure for independent reading.
