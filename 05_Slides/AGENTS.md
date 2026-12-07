# Agent Guide for Slides

Read the root `AGENTS.md`, `course.json`, the session plan, and the relevant module notes. Use Marketing Analytics as the title and By Nathan Yang as the author. Keep the course code out of decks and notes.

## Content and Course Authority

Follow the course [writing guide](../WRITING_STYLE.md) in projected text, captions, and presenter notes. State the comparison directly on the slide and develop the explanatory reasoning in the notes. Preserve consequential conditions without repeating generic qualifications.

The released Spring 2027 plan has 15 meetings of 170 minutes. Each deck contains 40–50 slides; the current collection has 45 per meeting. Sessions 8 and 15 support evidence and presentation workshops. There are no guest speakers. The syllabus establishes grading weights and LLM access and course-context preparation expectations. Detailed presentation specifications, assessment deadlines and rubrics, and assessment-specific AI permissions remain pending.

Introduce Marketing Dialectics in Session 1 and develop its foundations in Session 2. Session 14 applies those foundations to advanced cases. Keep M9 as its stable reference-module identifier.

Use projected slides for concepts, mechanisms, comparisons, and interpretation. Link complete calculations and runnable Python in the notes and example folders. Every meeting needs a substantive midpoint discussion or activity. The current activities occupy slides 22–26 and minutes 75–100, followed by a ten-minute break. Preserve the 170-minute total and synchronize the source, worksheet, companion, and session plan when changing the sequence.

Begin with the managerial decision, then the information, comparison, method, and consequence. Keep claims consistent across projected text, presenter notes, Markdown companions, code, and the full module notes. Define populations, denominators, units, horizons, and synthetic inputs. Keep consequential assumptions beside the result.

At a change of case or setting, supply enough context to identify the actors, record, or historical episode. Use the optional `context` field for a brief subtitle when the title and projected content leave that setup unclear. Keep the analytical takeaway in the caption and the extended account in presenter notes. Include a short author–year locator for a philosophical or historical example when it helps identify the source. Preserve the same setup when a figure returns in another meeting.

Integrate new ethics and regulation material wherever it affects the methods and cases, as well as in the dedicated consumer-choice session. Verify legal propositions against primary sources and record jurisdiction, scope, status, and effective date. Use `../06_Lecture_Notes/ETHICS_AND_REGULATION.md` for the checked source record. Incorporate the instructor's own ideas without citing, naming, linking, or uploading the underlying papers.

## Format and Artwork

Use the November 2026 reference deck's 16:9 Beamer layout with 14-point base text, sans-serif typography, parchment RGB 234/220/201, Illinois Blue text, Illini Orange bullets and rules, and generous space. The reference's content does not establish course requirements. The earlier white-background guide is superseded.

Keep `theme.tex` as the common style. Preserve editable TikZ for analytical diagrams and exact Illinois palette values. Follow `ART_DIRECTION.md` for Chinese ink-and-color illustrations. Use textured brushwork, restrained washes, open space, and atmospheric distance. Keep quantitative information in analytical figures and text.

Choose each artistic subject for a specific relationship in the slide's argument. Vary objects, scenery, interiors, and abstract patterns; people are useful when their action carries that relationship. Every `art` slide needs a concise projected `caption`, an accurate `description`, and substantive `notes`. The common renderer preserves the complete painting above editable text. Use case-specific imagery for case decks and keep illustrations distinct from historical or empirical evidence.

Use title case. Omit draft labels, preparation remarks, cover footers, and narration about what a slide or module will do. Substantive presenter notes follow the same prose conventions. Avoid em dashes and stock contrast constructions.

## Editing and Verification

Edit `source/sessions.json` as the primary slide content. The builder generates same-stem `.tex` and `.md` companions and compiles each PDF. Edit `theme.tex` for shared layout, `figures/` for slide-specific conceptual diagrams, and `../06_Lecture_Notes/figures/` for shared analytical figures. The Markdown companions must include projected text, equations, tables, code, substantive notes, and figure descriptions.

Edit `source/tobacco_case.json` for the alternative 45-slide historical case and use `build_tobacco_case.py`. Its 170-minute sequence does not add a scheduled meeting.

Keep runnable examples in `../03_Data_and_Code`, with inputs, outputs, and commands. Short projected snippets supplement the full programs. Run affected code, check figures against aggregate tables, compile all affected decks, and inspect every changed page. Check presenter mode when modifying notes layout. Keep build files and preview images in ignored directories.

Update README, `SESSION_PLAN.md`, `session_plan.json`, and `course.json` together when changing coverage. Regenerate `llms-full.txt` from the reviewed publication snapshot. Preserve concurrent resource-library edits and instructor-only folders.

Keep historical reference templates in Dropbox only. They do not establish course dates, requirements, or content.

Use “assessment” for data-quality and evidence checks, and “evaluation” for model, policy, and customer-outcome comparisons. Use “assess” and “evaluate” as the corresponding verbs. Apply this terminology consistently in headings, prose, code examples, and output names; preserve original third-party titles and quotations.

## Grubhub Alternative Sequence

Edit `source/grubhub_case.json` and run `build_grubhub_case.py` for the 45-slide, 170-minute Grubhub case. Preserve the midpoint activity on slides 22–26, historical procedural status, current observations favorable to the platform, and explicit synthetic labels.

## Utility-Call Alternative Sequence

Edit `source/utility_case.json` and run `build_utility_case.py`. Preserve 45 slides, 170 minutes, the activity on slides 22–26, and the ten-minute break. Query coverage is evaluated on three known positive excerpts within the selected corpus; precision and population recall remain unestimated. The C03 sequence adds no meeting.
