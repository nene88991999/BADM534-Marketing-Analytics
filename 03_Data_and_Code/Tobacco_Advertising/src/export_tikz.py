from pathlib import Path
import pandas as pd
from common import output_path

def main(r):
    f=r/'figures'; f.mkdir(exist_ok=True)
    def save(n,s):(f/('M09_tobacco_'+n+'.tex')).write_text(s.strip()+'\n')
    save('evidence',r'''
    \begin{tikzpicture}
    \node[box,text width=3.2cm] (a) at (0,0) {Advertisement\\\textbf{What appeal?}\\Image and text};
    \node[box,text width=3.2cm] (b) at (4.6,0) {Company records\\\textbf{What objective?}\\Allocation and sales};
    \node[orangebox,text width=3.2cm] (c) at (9.2,0) {Mortality records\\\textbf{Who bears harm?}\\Deaths per 100,000};
    \draw[edge] (a) -- (b);
    \draw[edge] (b) -- (c);
    \node[box,text width=11.8cm] (d) at (4.6,-2.6) {Campaign attribution requires a separate link:\\exposure variation, counterfactual outcomes, and an appropriate horizon.};
    \draw[edge,dashed] (a.south) -- (d.north west);
    \draw[edge,dashed] (c.south) -- (d.north east);
    \end{tikzpicture}
    ''')
    save('history',r'''
    \begin{tikzpicture}
    \draw[accent] (-.6,0)--(12.2,0);
    \foreach \x/\year in {0/1920,3.6/1929,7.2/1968,10.8/1981} {
     \fill[IlliniOrange] (\x,0) circle (3pt);
     \node[above=5pt,font=\bfseries] at (\x,0) {\year};
    }
    \node[box,text width=2.3cm,anchor=north] at (0,-.7) {Nineteenth Amendment\\ratified};
    \node[box,text width=2.3cm,anchor=north] at (3.6,-.7) {Emancipation\\publicity};
    \node[box,text width=2.3cm,anchor=north] at (7.2,-.7) {Virginia Slims\\brand launched};
    \node[box,text width=2.3cm,anchor=north] at (10.8,-.7) {Audience profiles\\and allocation\\analysis};
    \node[text width=12cm,align=center] at (5.4,-3.3) {Dates are ordered events; spacing is not proportional to elapsed time.};
    \end{tikzpicture}
    ''')
    save('denominators',r'''
    \begin{tikzpicture}
    \node[box,text width=10.8cm] (a) at (0,0) {Brand Market Share\\$100\times\dfrac{\text{Virginia Slims cigarette sales}}{\text{all cigarette sales}}$};
    \node[box,text width=10.8cm] (b) at (0,-2.2) {Advertising Exposure\\People who encountered a campaign, with frequency and timing};
    \node[orangebox,text width=10.8cm] (c) at (0,-4.4) {Age-Adjusted Mortality\\$100{,}000\times\sum_a w_a\,\dfrac{D_a}{P_a}$};
    \node[text width=11cm,align=center] at (0,-6.0) {$D_a$: lung-cancer deaths; $P_a$: population; $w_a$: standard age weight.\\Sales can change through switching; health risks accumulate across years.};
    \end{tikzpicture}
    ''')
    save('dag',r'''
    \begin{tikzpicture}
    \node[box,text width=2.8cm] (u) at (4.2,2.0) {Prior demand, norms,\\prices, and policy};
    \node[box,text width=2.5cm] (a) at (0,0) {Advertising\\allocation};
    \node[box,text width=2.5cm] (b) at (4.2,0) {Exposure and\\identity appeal};
    \node[box,text width=2.5cm] (c) at (8.4,0) {Initiation and\\continued use};
    \node[orangebox,text width=2.9cm] (d) at (8.4,-2.4) {Lung-cancer mortality\\after accumulated risk};
    \node[box,text width=2.9cm] (m) at (0,-2.4) {Brand market share\\switching + use};
    \draw[edge] (a)--(b);\draw[edge] (b)--(c);\draw[accent] (c)--(d);
    \draw[edge] (u)--(a);\draw[edge] (u)--(c);
    \draw[edge] (a)--(m);\draw[edge] (c.south west)--(m.north east);
    \draw[edge,dashed] (m.west) to[bend left=35] node[left,text width=2cm,align=center] {next-period\\allocation} (a.west);
    \end{tikzpicture}
    ''')
    save('latency',r'''
    \begin{tikzpicture}
    \node[box,text width=3cm] (a) at (0,0) {Campaign contact\\at age 20};
    \node[box,text width=3cm] (b) at (4.5,0) {Accumulated exposure\\and changes in use};
    \node[orangebox,text width=3cm] (c) at (9,0) {Later disease\\and death};
    \draw[edge] (a)--(b);\draw[accent] (b)--(c);
    \draw[edge] (-1.5,-1.7)--(10.7,-1.7);
    \node[below,align=center] at (0,-1.7) {Calendar year $t$};
    \node[below,align=center] at (9,-1.7) {Calendar year $t+L$};
    \node[box,text width=11.5cm] at (4.5,-3.4) {A death-year rate combines many ages and exposure histories.\\A 20-year-old in 1968 and a 20-year-old in 1981 belong to different birth cohorts.};
    \node[text width=11.5cm,align=center] at (4.5,-5) {Conceptual timing. No common latency $L$ or campaign effect is estimated here.};
    \end{tikzpicture}
    ''')
    save('reasons',r'''
    \begin{tikzpicture}
    \node[box,text width=4.6cm] (a) at (0,0) {\textbf{Empirical Premise}\\An appeal associates independence with an addictive, harmful product.};
    \node[box,text width=4.6cm] (b) at (6.1,0) {\textbf{Normative Premise}\\Each affected person is owed a justification that takes her agency seriously.};
    \node[orangebox,text width=4.6cm] (c) at (0,-2.6) {\textbf{Strongest Objection}\\Dependence and health burdens cannot be answered solely by the seller's gain.};
    \node[box,text width=4.6cm] (d) at (6.1,-2.6) {\textbf{Strongest Reply}\\Adults value choice. Assess disclosure, comprehension, and feasible alternatives.};
    \node[orangebox,text width=10.8cm] (e) at (3.05,-5.0) {\textbf{Judgment}\\Compare principles and personal burdens; state what evidence would change the conclusion.};
    \draw[edge] (a)--(c);\draw[edge] (b)--(d);
    \draw[edge] (c)--(e);\draw[edge] (d)--(e);
    \end{tikzpicture}
    ''')
    save('artifacts',r'''
    \begin{tikzpicture}
    \node[box,text width=3.2cm] (a) at (0,0) {\textbf{Firm}\\Record audiences\\and brand sales};
    \node[box,text width=3.2cm] (b) at (4.5,0) {\textbf{Archive}\\Preserve and classify\\surviving ads};
    \node[box,text width=3.2cm] (c) at (9,0) {\textbf{Health Institution}\\Record deaths\\and classify causes};
    \node[orangebox,text width=3.2cm] (d) at (0,-2.5) {Commercial decision\\defines variables};
    \node[orangebox,text width=3.2cm] (e) at (4.5,-2.5) {Survival and curation\\define visibility};
    \node[orangebox,text width=3.2cm] (f) at (9,-2.5) {Diagnosis and standards\\define recorded rates};
    \draw[edge] (a)--(d);\draw[edge] (b)--(e);\draw[edge] (c)--(f);
    \node[text width=12cm,align=center] at (4.5,-4.3) {Reliable computation begins after these institutional choices.\\People's reasons and unrecorded experiences still require consideration.};
    \end{tikzpicture}
    ''')
    x=pd.read_csv(r/'data/trading_areas.csv')
    coords=' '.join(f'({a.media_index},{a.market_share_pct})' for a in x.itertuples())
    save('market',r'''\begin{tikzpicture}
    \begin{axis}[width=12.5cm,height=7cm,xlabel={Media index (national benchmark = 100)},ylabel={Brand share (\%)},xmin=40,xmax=210,ymin=0,ymax=4,legend pos=north west]
    \addplot[only marks,mark=*,mark size=1.8pt,IlliniBlue] coordinates {'''+coords+r'''};
    \addlegendentry{50 trading areas}
    \addplot[IlliniOrange,very thick,domain=54:196] {1.4012780176+0.00800918923*x};
    \addlegendentry{Descriptive linear fit}
    \end{axis}\end{tikzpicture}''')
    x=pd.read_csv(r/'data/mortality.csv');x=x[x.race.eq('All')]
    plots=[]
    for sex,color,marker in [('Female','IlliniOrange','*'),('Male','IlliniBlue','square*')]:
     z=x[x.sex.eq(sex)]
     coords=' '.join(f'({a.year},{a.deaths_per_100000})' for a in z.itertuples())
     plots.append('\\addplot['+color+',very thick,mark='+marker+',mark repeat=5,mark size=1.5pt] coordinates {'+coords+'};\n\\addlegendentry{'+sex+'}')
    save('mortality',r'''\begin{tikzpicture}
    \begin{axis}[width=12.5cm,height=7.2cm,xlabel={Year of death},ylabel={Deaths per 100,000},xmin=1980,xmax=2017,ymin=0,ymax=100,xtick={1980,1990,2000,2010,2017},scaled x ticks=false,xticklabel style={/pgf/number format/1000 sep={}},legend pos=north east]
    '''+ '\n'.join(plots)+r'''
    \node[font=\footnotesize,align=center] at (axis cs:2002,52) {Female peak\\41.60 in 2002};
    \draw[->,IlliniOrange] (axis cs:2002,47)--(axis cs:2002,41.6);
    \end{axis}\end{tikzpicture}''')
    print('Wrote nine editable TikZ figures')

if __name__ == "__main__":
    main(output_path())
