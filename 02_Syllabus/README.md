# Syllabus and Course Policies

The **Spring 2027 syllabus** is available as [PDF](Marketing_Analytics_Syllabus.pdf) and [Markdown](Marketing_Analytics_Syllabus.md). Both contain the same course details and topic schedule.

Nathan Yang teaches Wednesdays, 15:30-18:20, in Wohlers Hall, Room 243. Email: [ncyang@illinois.edu](mailto:ncyang@illinois.edu). Office hours are by appointment.

The course has 15 meetings from January 20 through May 5, with no class March 17 during spring break. The [calendar source record](CALENDAR_SOURCES.md) documents the official term, section, holidays, and date checks. The [session plan](../05_Slides/SESSION_PLAN.md) maps dates to the existing lectures and activities. There are no guest speakers.

## Calendar Import

Download [all 15 class meetings](Marketing_Analytics_Spring_2027.ics) and import the `.ics` file into Apple Calendar, Outlook, or Google Calendar. Each entry includes the meeting topic, room, instructor details, and a link to the session materials. Meetings remain at 15:30-18:20 Chicago time through the daylight-saving transition; March 17 is excluded.

Regenerate the file with `python build_calendar.py` after changing meeting dates or topics. The builder uses the course manifest and structured session plan, with a stable identifier for each dated meeting. Importing the file creates calendar entries; subsequent repository edits do not automatically update an imported calendar.

## Assessment Status

The syllabus supplies confirmed logistics, learning objectives, course coverage, dates, and a 200-point grading breakdown. Four project progress checkpoints receive 40 points, the midterm presentation receives 15, and class engagement receives 35. The final project report and presentation receive 40 and 30 points. The [project description](../04_Assignments/Final_Project/README.md) includes suggested analytical and dialectical topics, including retailer conference calls and public lobbying data.

Students are expected to have LLM access and to distill the public GitHub materials into reusable course context, following the [Student and LLM Guide](../LLM_GUIDE.md). Assignment deadlines, collaboration arrangements, submission specifications, detailed rubrics, attendance scoring, late-work rules, and assessment-specific AI permissions remain pending. The historical syllabus is a reference; current requirements are stated in the released syllabus.

## Editing and Reproduction

Edit `Marketing_Analytics_Syllabus.md`, then run `python build_syllabus.py` with ReportLab installed. The PDF uses the same Markdown prose and tables, embedded fonts, and Illinois colors. Relative links in the PDF resolve to the public GitHub repository. Visually inspect every page after rebuilding.

Update the meeting fields and release pointers in [course.json](../course.json), the [structured session plan](../05_Slides/session_plan.json), and the [teaching plan](TEACHING_PLAN.md) when logistics or dates change. Regenerate the portable LLM context from reviewed sources. The original sample syllabus and templates remain in the instructor's Dropbox folder.

## Topic and Case Selection

Marketing Dialectics begins in Session 1 on January 20 and receives substantial foundational coverage in Session 2 on January 27. Students examine claims, factual and normative premises, customer agency, role responsibilities, and reasonable rejection before applying later analytical methods. Session 14 develops advanced applications to AI, public claims, and regulation.

The [teaching plan](TEACHING_PLAN.md) allocates cases within the confirmed meetings. The [course map](../COURSE_MAP.md) links all worked examples, readings, and optional practice, including subscription-fee salience, household electricity costs, pricing, and AI-assisted analysis.

The syllabus also identifies critical examination of methodological authority as a learning objective. The [causal-methods exercise](../07_Labs/Philosophical_Arguments/CAUSAL_AUTHORITY.md) connects this objective to source-based argument and reasonable disagreement.
