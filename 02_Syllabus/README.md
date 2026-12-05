# Syllabus and Course Policies

The **Spring 2027 syllabus** is available as [PDF](Marketing_Analytics_Syllabus.pdf) and [Markdown](Marketing_Analytics_Syllabus.md). Both contain the same course details and topic schedule.

Nathan Yang teaches Wednesdays, 15:30-18:20, in Wohlers Hall, Room 243. Email: [ncyang@illinois.edu](mailto:ncyang@illinois.edu). Office hours are by appointment.

The course has 15 meetings from January 20 through May 5, with no class March 17 during spring break. The [calendar source record](CALENDAR_SOURCES.md) documents the official term, section, holidays, and date checks. The [session plan](../05_Slides/SESSION_PLAN.md) maps dates to the existing lectures and activities. There are no guest speakers.

## Calendar Import

Download [all 15 class meetings](Marketing_Analytics_Spring_2027.ics) and import the `.ics` file into Apple Calendar, Outlook, or Google Calendar. Each entry includes the meeting topic, room, instructor details, and a link to the session materials. Meetings remain at 15:30-18:20 Chicago time through the daylight-saving transition; March 17 is excluded.

Regenerate the file with `python build_calendar.py` after changing meeting dates or topics. The builder uses the course manifest and structured session plan, with a stable identifier for each dated meeting. Importing the file creates calendar entries; subsequent repository edits do not automatically update an imported calendar.

## Assessment Status

The syllabus supplies confirmed logistics, learning objectives, course coverage, materials, and dates. Grading components and weights, assignment deadlines, graded presentation requirements, attendance and late-work rules, and assessment-specific AI permissions have not been established. The historical syllabus does not establish those requirements for this offering.

## Editing and Reproduction

Edit `Marketing_Analytics_Syllabus.md`, then run `python build_syllabus.py` with ReportLab installed. The PDF uses the same Markdown prose and tables, embedded fonts, and Illinois colors. Relative links in the PDF resolve to the public GitHub repository. Visually inspect both pages after rebuilding.

Update the meeting fields and release pointers in [course.json](../course.json), the [structured session plan](../05_Slides/session_plan.json), and the [teaching plan](TEACHING_PLAN.md) when logistics or dates change. Regenerate the portable LLM context from reviewed sources. The original sample syllabus and templates remain in the instructor's Dropbox folder.

## Topic and Case Selection

The [teaching plan](TEACHING_PLAN.md) allocates cases within the confirmed meetings. The [course map](../COURSE_MAP.md) links all worked examples, readings, and optional practice, including subscription-fee salience, household electricity costs, pricing, and AI-assisted analysis.

The syllabus also identifies critical examination of methodological authority as a learning objective. The [causal-methods exercise](../07_Labs/Philosophical_Arguments/CAUSAL_AUTHORITY.md) connects this objective to source-based argument and reasonable disagreement.
