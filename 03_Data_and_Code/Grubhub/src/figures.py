"""Write editable Illinois-color TikZ from checked aggregates and conceptual diagrams."""
import pandas as pd
from common import read_json


def main(out):
    target = out/'figures'
    target.mkdir(parents=True, exist_ok=True)

    def save(name, text):
        (target/('M09_grubhub_'+name+'.tex')).write_text(text.strip()+'\n')

    save('evidence', r'''
\begin{tikzpicture}
\node[box,text width=3.1cm] (a) at (0,0) {\textbf{2024 Complaint}\\Historical allegations\\and selected records};
\node[box,text width=3.1cm] (b) at (4.5,0) {\textbf{2024 Court Order}\\Disclosure and\\cancellation obligations};
\node[box,text width=3.1cm] (c) at (9,0) {\textbf{2026 Snapshot}\\Current menu and\\bag observations};
\node[orangebox,text width=3.1cm] (d) at (0,-2.7) {What conduct\\was alleged?};
\node[orangebox,text width=3.1cm] (e) at (4.5,-2.7) {What conduct\\was required?};
\node[orangebox,text width=3.1cm] (f) at (9,-2.7) {What was visible\\at one place and time?};
\draw[edge] (a)--(d);\draw[edge] (b)--(e);\draw[edge] (c)--(f);
\node[align=center,text width=12cm] at (4.5,-4.5) {A temporal sequence alone does not identify the effect of the order.\\Synthetic experiments answer questions under specified assumptions.};
\end{tikzpicture}''')
    save('fees', r'''
\begin{tikzpicture}
\node[box,text width=3cm] (a) at (0,0) {\textbf{Advertised Fee}\\USD 2.49};
\node[orangebox,text width=3cm] (b) at (4.4,0) {\textbf{Additional Fees}\\USD 5.00};
\node[box,text width=3cm] (c) at (8.8,0) {\textbf{Mandatory Fees}\\USD 7.49};
\node at (2.2,0) {$+$};\node at (6.6,0) {$=$};
\node[box,text width=11.6cm] at (4.4,-2.2) {Food 7.00 + mandatory fees 7.49 + tax 1.29 + tip 0.79 = USD 16.57};
\node[text width=11.6cm,align=center] at (4.4,-3.9) {One historical example in the complaint, Figure 5 and paragraph 47.\\The full payment is not a measure of welfare loss.};
\end{tikzpicture}''')
    bag = pd.read_csv(out/'bag_decomposition.csv')
    coords = ' '.join(f'({r.quantity},{r.computed_pretax_pretip_amount:.2f})' for r in bag.itertuples())
    food = ' '.join(f'({r.quantity},{r.subtotal:.2f})' for r in bag.itertuples())
    save('bags', r'''
\begin{tikzpicture}\begin{axis}[width=12cm,height=7cm,xlabel={Quantity of Vegetable Egg Roll},
ylabel={USD, before tax and tip},xmin=.5,xmax=5.5,ymin=0,ymax=62,xtick={1,4,5},legend pos=north west]
\addplot[only marks,mark=*,mark size=3pt,IlliniBlue] coordinates {'''+coords+r'''};
\addlegendentry{Food + charged fees}
\addplot[only marks,mark=square*,mark size=2.5pt,IlliniOrange] coordinates {'''+food+r'''};
\addlegendentry{Food subtotal}
\node[align=center,font=\footnotesize] at (axis cs:3.9,31) {Four to five units:\\USD 1.79 extra\\before tax and tip};
\end{axis}\end{tikzpicture}''')
    clusters = pd.read_csv(out/'menu_clusters.csv')
    plots = []
    for k, color, marker in [(1,'IlliniOrange','triangle*'),(2,'IlliniBlue','*'),(3,'Patina','square*')]:
        z = clusters[clusters.cluster.eq(k)]
        points = ' '.join(f'({r.service_rate_percent},{r.delivery_fee})' for r in z.itertuples())
        plots.append(r'\addplot[only marks,mark='+marker+',mark size=3pt,'+color+r'] coordinates {'+points+r'};\addlegendentry{Cluster '+str(k)+'}')
    save('clusters', r'''
\begin{tikzpicture}\begin{axis}[width=12cm,height=7cm,xlabel={Posted service fee (\%)},ylabel={Posted delivery fee (USD)},
xmin=9,xmax=17,ymin=0,ymax=4.6,xtick={10,12.5,16},legend pos=north west]
'''+ '\n'.join(plots)+r'''
\node[font=\footnotesize,align=center] at (axis cs:13,3.8) {29 menus; overlapping points\\represent identical fee profiles};
\end{axis}\end{tikzpicture}''')
    save('selection', r'''
\begin{tikzpicture}
\node[box,text width=3.1cm] (a) at (0,0) {Randomized\\disclosure timing};
\node[orangebox,text width=3.1cm] (c) at (4.5,0) {Completed\\purchase};
\node[box,text width=3.1cm] (u) at (9,0) {Prior budget\\and urgency};
\node[box,text width=3.1cm] (y) at (4.5,-2.8) {Understanding\\of total cost};
\draw[edge] (a)--(c);\draw[edge] (u)--(c);
\draw[edge] (a)--(y);\draw[edge] (u)--(y);
\node[text width=12cm,align=center] at (4.5,-4.7) {Conditioning on completion can associate assignment with prior needs.\\Assess every assigned participant, including people who decline to buy.};
\end{tikzpicture}''')
    effects = pd.read_csv(out/'synthetic/experiment_effects.csv')
    points = ' '.join(f'({i+1},{r.effect_pp:.4f}) +- (0,{1.96*r.se_pp:.4f})'
        for i,r in enumerate(effects.itertuples()))
    save('experiment', r'''
\begin{tikzpicture}\begin{axis}[width=12cm,height=7cm,ylabel={Delayed minus early disclosure (pp)},
xmin=.5,xmax=2.5,xtick={1,2},xticklabels={Completion,Cost understanding},ymin=-30,ymax=20]
\addplot[IlliniBlue,dashed] coordinates {(.5,0)(2.5,0)};
\addplot[only marks,mark=*,mark size=3pt,IlliniOrange,error bars/.cd,y dir=both,y explicit] coordinates {'''+points+r'''};
\node[font=\footnotesize,align=center] at (axis cs:1.5,15) {Synthetic experiment: 1,600 participants\\95\% normal intervals; all assigned participants};
\end{axis}\end{tikzpicture}''')
    clv = pd.read_csv(out/'synthetic/retention.csv')
    lines = []
    for column, color, marker, name in [('firm_margin_pv_usd','IlliniBlue','*','Firm margin'),
        ('unwanted_charges_pv_usd','IlliniOrange','square*','Unwanted charges')]:
        coords = ' '.join(f'({100*r.failed_exit_probability},{getattr(r,column):.4f})' for r in clv.itertuples())
        lines.append(r'\addplot['+color+',mark='+marker+r'] coordinates {'+coords+r'};\addlegendentry{'+name+'}')
    save('retention', r'''
\begin{tikzpicture}\begin{axis}[width=12cm,height=7cm,xlabel={Initial exit failure among cancellation requests (\%)},
ylabel={12-month present value (USD)},xmin=0,xmax=20,ymin=0,ymax=25,legend pos=north west]
'''+ '\n'.join(lines)+r'''
\node[font=\footnotesize,align=center] at (axis cs:11,12) {Synthetic cohort per initial subscriber\\1\% monthly discount rate};
\end{axis}\end{tikzpicture}''')
    save('reasons', r'''
\begin{tikzpicture}
\node[box,text width=5cm] (a) at (0,0) {\textbf{Empirical Premise}\\A mandatory cost is disclosed after the customer has invested in searching.};
\node[box,text width=5cm] (b) at (6.4,0) {\textbf{Normative Premise}\\Customers have reasons to compare costs and to leave without avoidable obstruction.};
\node[orangebox,text width=5cm] (c) at (0,-2.8) {\textbf{Individual Objection}\\Lost time or unwanted payment burdens a person with limited resources.};
\node[box,text width=5cm] (d) at (6.4,-2.8) {\textbf{Feasible Reply}\\Explain delivery costs; disclose mandatory fees early; preserve easy exit.};
\node[orangebox,text width=11.4cm] (e) at (3.2,-5.4) {\textbf{Conditional Judgment}\\A conversion gain alone does not justify a principle of obstructing informed choice.};
\draw[edge] (a)--(c);\draw[edge] (b)--(d);\draw[accent] (c)--(e);\draw[edge] (d)--(e);
\end{tikzpicture}''')
