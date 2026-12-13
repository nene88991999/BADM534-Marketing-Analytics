# Student and LLM Guide

## Get the Right Context

Students are expected to have access to an LLM and to ask it to distill the [public course repository](https://github.com/nene88991999/BADM534-Marketing-Analytics) into a reusable course-context summary. No particular vendor or paid subscription is required. Contact the instructor about access difficulties.

Start with [the course map](COURSE_MAP.md). For a particular task, provide your assistant the root [agent guide](AGENTS.md), [course manifest](course.json), the current syllabus, your assignment brief, and the relevant notes or data dictionary. Supply the actual data only when permitted and needed.

For a broad overview, use [llms-full.txt](llms-full.txt). It contains navigation and resource summaries. Read the linked source for details, equations, examples, and qualifications. The full file is generated from repository sources; do not edit it directly.

The public repository supplies the common source basis for everyone's course context. Ask the assistant to identify the files it actually read, list omissions, and cite paths and headings. Verify its summary against the current sources, save it, and reuse it with the task-specific materials in later conversations. Refresh it when the syllabus or relevant materials change, retaining the repository revision or retrieval date. Different models may produce different summaries and have different context limits.

If the assistant cannot open GitHub or accept the complete portable context, download and supply the current syllabus, course.json, COURSE_MAP.md, this guide, and the relevant module or assignment files. The portable context contains navigation and annotations; linked readings and complete lecture notes may need to be supplied separately. Ask the assistant to flag anything it did not read. Choose an approved service before uploading nonpublic materials. Each assessment's instructions govern AI use in submitted work.

Marketing Dialectics belongs in the initial course summary. Sessions 1–2 introduce M9 §§9.1–9.4, §9.11, and §9.30 alongside M1 and M2; Session 14 develops advanced applications. Preserve this teaching order when planning study or project work.

### Build a Shared Course Context

> Use the public Marketing Analytics repository at https://github.com/nene88991999/BADM534-Marketing-Analytics. Read the current syllabus, course.json, COURSE_MAP.md, AGENTS.md, and LLM_GUIDE.md; use llms.txt and llms-full.txt to locate relevant materials. Distill the course into a reusable context summary covering its objectives, module map, core definitions, evidence and ethical-reasoning standards, grading breakdown, project expectations, and unresolved policies. Cite file paths and headings. State the revision or retrieval date and list unread or omitted files. Distinguish requirements from optional activities. Before each new task, identify the additional source files needed and ask me to provide any you cannot access. Preserve this summary for reuse with those sources in later conversations.

## Useful Prompts

When writing an explanation or revising course prose, follow [WRITING_STYLE.md](WRITING_STYLE.md): begin with the decision, develop the reasoning, define the comparison, and state the implication with its consequential conditions.

### Understand a Module

> Read AGENTS.md, course.json, and COURSE_MAP.md. Help me learn M3. Identify the relevant files, explain the managerial question and key concepts, and give one small numerical example. Cite file paths and source sections. Tell me which materials you could not access.

### Plan an Analysis

> Read this assignment and data dictionary. First restate the decision, outcome, unit of observation, available information, and constraints. Propose a short analysis plan and identify choices I need to make before you write code. Follow the assignment's AI rules and distinguish requirements from suggestions.

### Debug Code

> Explain why this code produces this error. Propose the smallest correction and a simple check. State what you inspected and what you actually ran. Help me understand the changed lines.

### Review a Result

> Assess my analysis for incorrect joins, missing-data decisions, units, leakage, and unsupported causal claims. Compare each concern with the assignment and data dictionary. Prioritize issues that could change the managerial conclusion, and give a check I can run.

### Compare AI Workflows

> Read the AI_Workflows README and the relevant M6–M8 note sections. Identify what changes across conditions, which outcomes guided development, and what evidence remains independent. Reproduce the relevant synthetic calculation, then explain which additional observations would be needed for a claim about actual model performance or business value.

### Work Through a Class Activity

> Read the session companion and its midpoint worksheet in 05_Slides/activities. Ask me to identify the decision, evidence, comparison, and strongest objection. Let me answer before offering feedback. Use the linked notes and code to check the comparison, and distinguish a supported conclusion from a remaining assumption.

### Prepare for Class

> Use only the materials I provide to make a study outline for this module. Cite the supporting file and heading for each topic. Separate course requirements from optional background. Ask me five questions and wait for my answers before giving explanations.

## Check the Assistant's Work

A program can run successfully and still answer the wrong question. Inspect a few rows, check totals and units, compare with a simple baseline, and explain the results in your own words. Keep a record of consequential AI assistance when your assessment requires it. Ask for clarification when current course documents leave a requirement unresolved.

## Definitions and Representation Quality

For questions about cancellation records, begin with [the dictionary and executed example](03_Data_and_Code/Ontology_and_Evidence/README.md), then M1 §1.16 and M2 §2.25. Keep raw rows, events, requests, subscriptions, and unknown states distinct. A missing confirmation creates a review condition within the available records.

For feature-quality questions, begin with [the representation example](03_Data_and_Code/Representation_Evaluation/README.md), then M7 §§7.39–7.40. Preserve coordinate scales and denominators, and distinguish reconstruction, task usefulness, matching stability, and causal meaning. No learned model or empirical customer outcome was produced by these synthetic calculations. Optional labs do not establish assignment requirements.

## Context and Evidence for Coding Tasks

Supply the task definition, relevant data dictionary, input versions, and required output before expanding the context. Record durable progress with links to actual files and checks. Ask the assistant to separate a proposed operation, an executed operation, and its verified result. [The workflow exercise](03_Data_and_Code/Agent_Workflows/README.md) distinguishes output correctness, permitted actions, and checker validity. During a measured comparison, keep final evaluation answers outside the model workspace and preserve every assigned attempt, including failures.

## Examine an Analytical Argument

Use M1 §1.20 and M9 §9.40 to define the claim, expose its premises, construct a counterexample that preserves them, assess the missing premise, and revise the conclusion. Distinguish a hypothetical possibility from evidence that it occurs. Ask for the strongest supported reply to the criticism and a meaningful condition for revision. [The argument record](07_Labs/Philosophical_Arguments/ARGUMENT_RECORD.md) and [exact examples](03_Data_and_Code/Analytical_Arguments/README.md) supply concrete checks. Apply the relevant assessment's AI-use rules.

When discussing M9 §§9.41–9.43, distinguish unmeasured empirical objects, conditional identification limits, the negative concept of noumenon (Kant, 1781/1787), and normative reasons. Unknown unknowns are unrecognized issues; an acknowledged limit needs a scope and argument. Apply the ontological spectrum to a source's particular inference, preserving its welfare findings and safeguards. The spectrum supplies no numerical author ranking. Philosophical criticism of reduction does not excuse unsupported factual accusations. Read the linked primary-source guide for passage-level scope.

## Alternative Explanations and Independent Reasoning

Use the [electricity lesson companion](08_Wiki/pilot/LESSON.md) when explaining prices, bills, and household-cost claims. Preserve the same definitions, units, assumptions, and conclusion when changing representations. Ask for a prediction and justification before supplying the calculation, and invite a supported objection. The [learning-design examples](03_Data_and_Code/Learning_Design/README.md) distinguish rounded published summaries from original synthetic values. Do not describe a correct calculation or a usable page as evidence of a learning benefit. The [HTML agent guide](08_Wiki/AGENTS.md) records implementation and verification requirements.

## Conflicts of Interest and Engagement

Use M9 §§9.45–9.49 and the [worked example](03_Data_and_Code/Conflicts_of_Interest/README.md). Identify the duty that an interest threatens before calling a situation a professional conflict. Preserve the synthetic data labels and distinguish behavioral reward learning from dopamine measurements and clinical diagnoses. A score weight is not a Scanlonian criterion. Require factual premises, a defended normative principle, objections to feasible alternatives, and reasons for revision. Treat the optional lab as ungraded practice.

## Evidence Standards and Moral Reasons

For questions about statistical rigor, read M6 §§6.44–6.45 and M9 §§9.55–9.59. State the null, alternative, action, affected people, and consequences before comparing errors. Keep p-values distinct from posterior probabilities. Explain why flexible heterogeneity has no inherent direction of markup bias, and why model fit leaves conduct and justification to be assessed. Support an ought conclusion with explicit factual and normative premises, a feasible alternative, the strongest objection, and conditions for revision. The [optional lab](07_Labs/Evidence_Standards/README.md) permits differing recommendations supported by reasons.

## Sources, Claims, and Decisions

For AI-assisted recommendations, identify the exact source passage or table, its version, the calculation, the proposed claim, and the reasons for the action. Treat source references and validation results as evidence of the checks actually performed. Human approval does not establish the truth of an empirical premise. Preserve a superseded decision and the reason for correction. The [evidence example](03_Data_and_Code/Evidence_Governance/README.md) includes a claim with valid metadata and misleading prose, and the [exercise](07_Labs/Evidence_Governance/README.md) develops reasonable objections and alternatives.

## Interactive Article Assessment

Use the [Scanlonian Scrutiny app](https://nene88991999.github.io/BADM534-Marketing-Analytics/scanlon/) and its [reading guide](08_Wiki/scanlon/GUIDE.md) for optional M9 practice. Separate exact excerpts, descriptive and causal claims, moral premises, and the conclusion about what ought to follow. Compare reasonable objections to a principle and a feasible alternative. Local keyword cues select passages for consideration; they establish no moral verdict. Imported LLM suggestions require contextual review even when quotations match. The app's optional prompt establishes no permission for AI use in a graded assignment.

## Critique the Authority of a Method

Use M9 §9.90, the [Mixtape source review](01_Resources/55_Identification_and_Consumer_Protection/MIXTAPE_REVIEW.md), and the [argument exercise](07_Labs/Philosophical_Arguments/CAUSAL_AUTHORITY.md). Ask whether the method's technical merits justify the particular authority claimed over research priorities, interpretation, explanation, or action. Preserve the passage's scope and strongest defense; distinguish its actual claim from an extension being criticized. Test the course argument as critically as the source. Betti's critique of fact entities supplies no theorem against causal inference, and a hypothetical mechanism supplies no finding about a textbook's societal effects. Identify what evidence or argument would require revision.

## Scanlonian Audit and Student Workflow

The [50-paper Scanlonian Audit](01_Resources/60_Marketing_Science_Scanlon_2020_2025/SCANLONIAN_AUDIT.md) records source evidence, personal objections, strongest defenses, and revision conditions. The [student LLM instructions](01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_WITH_LLM.md) and [report template](01_Resources/60_Marketing_Science_Scanlon_2020_2025/AUDIT_TEMPLATE.md) support independent assessments. The [editable TikZ workflow](06_Lecture_Notes/figures/M09_scanlonian_audit.md) maps the process. These resources add no graded requirements or assessment-specific AI permissions.
