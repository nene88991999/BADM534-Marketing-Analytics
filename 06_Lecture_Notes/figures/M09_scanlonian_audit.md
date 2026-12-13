# Scanlonian Audit Workflow

By Nathan Yang

![Seven stages connect the decision, verified evidence, competing principles, personal reasons, objection, defense, and provisional judgment. Dashed return paths lead back to factual investigation and revision of the principles.](M09_scanlonian_audit.png)

[PDF](M09_scanlonian_audit.pdf) · [Editable TikZ](M09_scanlonian_audit.tex) · [Standalone Wrapper](M09_scanlonian_audit_standalone.tex) · [Student Instructions](../../01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_WITH_LLM.md)

## Interpretation

Define the marketing decision and the proposed use of an analytical result. Establish the source version and the comparison its evidence supports. State a charitable principle P and a feasible alternative Q, including costs and review rights. Compare the reasons affected people have against each rule. Test the initial objection against evidence and a counterexample, and reconstruct the strongest defense. Record a provisional judgment with its unresolved premises and revision condition.

The solid arrows show dependencies in the assessment. The two branches require both a criticism and a defense before judgment. The dashed arrows show revision: factual gaps require renewed source assessment; a successful objection can require changes to the rule or alternative. An unresolved judgment is an appropriate outcome when a pivotal premise remains unknown. LLM assistance can organize each step, while the student verifies source claims and supplies the final assessment. The diagram describes an assessment procedure, with no numerical observations or estimated effects.

## Compile and Edit

Edit `M09_scanlonian_audit.tex` for the shared diagram. From this directory, compile the wrapper with a LaTeX installation supporting TikZ:

```bash
tectonic M09_scanlonian_audit_standalone.tex
```

The wrapper produces `M09_scanlonian_audit_standalone.pdf`; the published export is named `M09_scanlonian_audit.pdf`. The course build renders the PNG preview and incorporates the shared source into notes and slides. From the repository root:

```bash
python3 06_Lecture_Notes/build_notes.py --figures --figure-name M09_scanlonian_audit
python3 05_Slides/build_slides.py --only 14
```

Inspect the PDF and preview after editing. Preserve labels and dashed return paths so the procedure remains legible without color.
