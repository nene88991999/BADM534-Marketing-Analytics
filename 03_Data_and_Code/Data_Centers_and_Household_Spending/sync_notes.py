"""Generate editable figures and synchronize complete Python with the case notes."""
from pathlib import Path
import numpy as np
import pandas as pd

HERE = Path(__file__).resolve().parent
COURSE = HERE.parents[1]
FIGURES = COURSE / "06_Lecture_Notes" / "figures"
RESULTS = HERE / "results"


def write_figure(name, content):
    (FIGURES / f"M09_household_{name}.tex").write_text(content.rstrip() + "\n")


def coordinates(x, y):
    return " ".join(f"({a:.6f},{b:.6f})" for a, b in zip(x, y))


def main():
    write_figure("ontology", r"""
\begin{tikzpicture}
\node[box,text width=2.5cm] (price) at (0,0) {\textbf{Utility Price}\\Revenue / MWh};
\node[box,text width=2.5cm] (bill) at (3.7,0) {\textbf{Household Bill}\\Actual Payments};
\node[orangebox,text width=2.5cm] (burden) at (7.4,0) {\textbf{Affordability}\\Needs and Resources};
\node[orangebox,text width=2.5cm] (agency) at (11.1,0) {\textbf{Agency}\\Reasons and Choices};
\draw[edge] (price)--(bill);\draw[edge] (bill)--(burden);\draw[edge] (burden)--(agency);
\node[align=center,text width=3cm] at (1.85,-1.8) {Usage, Fixed Fees,\\Customer Incidence};
\node[align=center,text width=3cm] at (5.55,-1.8) {Income, Debt,\\Essential Spending};
\node[align=center,text width=3cm] at (9.25,-1.8) {Feasible Alternatives,\\Voice, and Authority};
\node[align=center,text width=13.5cm] at (5.55,-3.5) {Each arrow requires additional evidence or a justified premise.\\Measurement accuracy at the first stage cannot establish harmlessness at the last.};
\end{tikzpicture}
""")
    write_figure("budget_paths", r"""
\begin{tikzpicture}
\node[box,text width=2.6cm] (entry) at (0,0) {Data-Center\\Entry};
\node[orangebox,text width=2.8cm] (bill) at (4.4,1.5) {Procurement and\\Household Bills};
\node[box,text width=2.8cm] (income) at (4.4,-1.5) {Employment and\\Household Income};
\node[box,text width=2.8cm] (spend) at (9,0) {Spending, Saving,\\Borrowing, and Use};
\node[box,text width=3.2cm] (local) at (4.4,3.8) {Local Economic Conditions};
\draw[edge] (entry)--(bill);\draw[edge] (bill)--(spend);
\draw[edge] (entry)--(income);\draw[edge] (income)--(spend);
\draw[edge,dashed] (local.west)-| (entry.north);
\draw[edge,dashed] (local.east)-| (spend.north);
\node[align=center,text width=12.5cm] at (4.4,-3.3) {A higher bill can be absorbed through several margins.\\Aggregate spending combines the cost and income channels.};
\end{tikzpicture}
""")
    write_figure("project_timeline", r"""
\begin{tikzpicture}
\node[box,text width=3.2cm] (a) at (0,0) {\textbf{October 2023}\\Multi-Year Rate\\Increase Proposed};
\node[box,text width=3.2cm] (b) at (4.8,0) {\textbf{March 2024}\\Utility Discussions\\with xAI};
\node[box,text width=3.2cm] (c) at (9.6,0) {\textbf{June 2024}\\Public Project\\Announcement};
\node[orangebox,text width=3.2cm] (d) at (0,-3) {\textbf{October 2024}\\Operational Cluster\\Confirmed by Supplier};
\node[orangebox,text width=3.2cm] (e) at (4.8,-3) {\textbf{May 2025}\\150 MW Grid Service\\Confirmed by Utility};
\node[box,text width=3.2cm] (f) at (9.6,-3) {\textbf{Household Exposure}\\Rate-Effective Dates\\and Actual Bills Needed};
\draw[edge] (a)--(b);\draw[edge] (b)--(c);
\draw[edge] (d)--(e);\draw[edge] (e)--(f);
\node[align=center,text width=13cm] at (4.8,-5) {The pre-period ends in February 2024.\\A public confirmation date bounds timing; it is not an exact activation date.};
\end{tikzpicture}
""")
    write_figure("reasons_and_action", r"""
\begin{tikzpicture}
\node[box,text width=3.4cm] (fact) at (0,0) {\textbf{Empirical Premise}\\An Apparel Decline with\\Unresolved Attribution};
\node[box,text width=3.4cm] (norm) at (5,0) {\textbf{Normative Premise}\\Avoidable Serious Burdens\\Require Justification};
\node[orangebox,text width=3.4cm] (action) at (2.5,-2.8) {\textbf{Proportionate Action}\\Examine Bills, Contracts,\\and Household Experience};
\node[box,text width=3.4cm] (claim) at (9.7,-2.8) {\textbf{Public Claim}\\A Fragile Spending Signal;\\Causal Harm Unresolved};
\draw[edge] (fact)--(action);\draw[edge] (norm)--(action);
\draw[edge] (action)--node[above,align=center,font=\footnotesize]{State the\\supporting reasons}(claim);
\node[align=center,text width=13cm] at (4.8,-4.7) {Reasons to investigate can be stronger than the evidence for a causal accusation.\\Positive aggregate spending also leaves particular household burdens unresolved.};
\end{tikzpicture}
""")

    paths = pd.read_csv(RESULTS / "monthly_paths.csv", parse_dates=["date"])
    p = paths.loc[paths.method.eq("synthetic") & paths.outcome.eq("spend_aap")]
    x = (p.date.dt.year - 2022) * 12 + p.date.dt.month - 1
    low, high = min(p.observed.min(), p.comparison.min()) - 3, max(p.observed.max(), p.comparison.max()) + 3
    tex = r"\begin{tikzpicture}\begin{axis}[width=13.5cm,height=7cm,xlabel={Calendar Year},ylabel={Log Spending Index $\times 100$},xtick={0,12,24,36,48},xticklabels={2022,2023,2024,2025,2026},legend style={at={(.5,-.29)},anchor=north,legend columns=2},grid=major]" + "\n"
    tex += r"\addplot[IlliniOrange,thick] coordinates {" + coordinates(x, p.observed) + "};\n\\addlegendentry{Shelby County}\n"
    tex += r"\addplot[IlliniBlue,dashed,thick] coordinates {" + coordinates(x, p.comparison) + "};\n\\addlegendentry{Synthetic Comparison}\n"
    tex += f"\\addplot[Storm,dotted,forget plot] coordinates {{(25,{low}) (25,{high})}};\n"
    tex += f"\\addplot[Storm,dashed,forget plot] coordinates {{(34,{low}) (34,{high})}};\n"
    tex += r"\end{axis}\end{tikzpicture}"
    write_figure("apparel_path", tex)

    labels = ["Arts and Recreation", "Apparel", "Accommodation and Food", "Retail Excluding Grocery", "Total Card Spending", "Grocery"]
    keys = ["spend_aer", "spend_aap", "spend_acf", "spend_retail_no_grocery", "spend_all", "spend_grf"]
    spec = pd.read_csv(RESULTS / "specifications.csv")
    tex = r"\begin{tikzpicture}\begin{axis}[width=12.8cm,height=8cm,xlabel={Difference in Changes (Log Points)},ytick={0,1,2,3,4,5},yticklabels={" + ",".join(labels) + r"},y dir=reverse,yticklabel style={font=\footnotesize,text width=3.3cm,align=right},ymin=-.5,ymax=5.5,grid=major]" + "\n"
    tex += r"\addplot[Storm,dashed,forget plot] coordinates {(0,-.5) (0,5.5)};" + "\n"
    for i, key in enumerate(keys):
        chosen = spec.loc[spec.outcome.eq(key)].sort_values("gap_log_points")
        tex += r"\addplot[only marks,mark=*,mark size=1.6pt,IlliniOrange] coordinates {" + coordinates(chosen.gap_log_points, np.linspace(i-.2, i+.2, len(chosen))) + "};\n"
        primary = chosen.loc[chosen.method.eq("synthetic") & chosen.start.eq("2024-11-01") & chosen.months.eq(12)]
        tex += r"\addplot[only marks,mark=diamond*,mark size=3pt,IlliniBlue] coordinates {" + coordinates(primary.gap_log_points, [i]) + "};\n"
    tex += r"\end{axis}\end{tikzpicture}"
    write_figure("specifications", tex)

    leave = pd.read_csv(RESULTS / "leave_one_out.csv")
    leave = leave.loc[leave.outcome.eq("spend_aap")]
    tex = r"\begin{tikzpicture}\begin{axis}[width=12.8cm,height=6.3cm,xlabel={Apparel Gap (Log Points)},ytick={0,1,2,3,4},yticklabels={" + ",".join("Omit " + a for a in leave.omitted_city) + r"},y dir=reverse,ymin=-.5,ymax=4.5,grid=major]" + "\n"
    tex += r"\addplot[Storm,forget plot] coordinates {(0,-.5) (0,4.5)};" + "\n"
    original = spec.loc[spec.outcome.eq("spend_aap") & spec.method.eq("synthetic") & spec.start.eq("2024-11-01") & spec.months.eq(12), "gap_log_points"].item()
    tex += f"\\addplot[IlliniOrange,dashed,forget plot] coordinates {{({original},-.5) ({original},4.5)}};\n"
    tex += r"\addplot[only marks,mark=*,mark size=3pt,IlliniBlue] coordinates {" + coordinates(leave.gap_log_points, range(5)) + "};\n"
    tex += r"\end{axis}\end{tikzpicture}"
    write_figure("donor_sensitivity", tex)

    placebo = pd.read_csv(RESULTS / "placebo_statistics.csv")
    vals = placebo.loc[placebo.statistic.eq("minimum_discretionary"), "gap_log_points"]
    hist, bins = np.histogram(vals, bins=12)
    center = (bins[1:] + bins[:-1]) / 2
    minimum = spec.loc[spec.outcome.isin(keys[:3]), "gap_log_points"].min()
    tex = r"\begin{tikzpicture}\begin{axis}[width=13cm,height=6.5cm,xlabel={Smallest Discretionary Gap (Log Points)},ylabel={Comparison Areas},ymin=0,enlarge x limits=.04,grid=major]" + "\n"
    tex += r"\addplot[ybar,bar width=17pt,fill=IlliniBlue,draw=IlliniBlue] coordinates {" + coordinates(center, hist) + "};\n"
    tex += f"\\addplot[IlliniOrange,very thick] coordinates {{({minimum},0) ({minimum},{hist.max()+1})}};\n"
    tex += r"\node[anchor=north west,align=left,font=\small] at (rel axis cs:.03,.97) {Orange: Memphis Minimum\\44 of 50 Are Equally or More Negative};" + "\n"
    tex += r"\end{axis}\end{tikzpicture}"
    write_figure("search_placebos", tex)

    notes = COURSE / "06_Lecture_Notes/cases/Data_Centers_and_Household_Budgets.md"
    text = notes.read_text()
    blocks = []
    for filename, title in [("study.py", "Spending Comparisons and Sensitivity"), ("test_study.py", "Independent Numerical Checks")]:
        blocks.append(f"### {title}\n\nPython source: [{filename}](../../03_Data_and_Code/Data_Centers_and_Household_Spending/{filename})\n\n```python\n" + (HERE / filename).read_text().rstrip() + "\n```")
    begin, end = "<!-- PYTHON_PIPELINE_START -->", "<!-- PYTHON_PIPELINE_END -->"
    before, rest = text.split(begin)
    _, after = rest.split(end)
    notes.write_text(before + begin + "\n\n" + "\n\n".join(blocks) + "\n\n" + end + after)
    print("Synchronized eight editable figures and two complete Python programs.")


if __name__ == "__main__":
    main()
