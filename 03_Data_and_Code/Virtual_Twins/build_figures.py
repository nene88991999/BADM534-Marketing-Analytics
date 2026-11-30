"""Build editable Illinois-color TikZ from independently checked model results."""
import csv
import argparse
import json
from pathlib import Path

ROOT=Path(__file__).resolve().parent
FIGURES=ROOT.parents[1]/'06_Lecture_Notes/figures'
MODELS=[('qwen_05b_forced','0.5B','IlliniBlue','*'),
        ('qwen_15b_forced','1.5B','IlliniOrange','square*'),
        ('qwen_7b_forced','7B','Patina','triangle*')]


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--results-dir',type=Path,default=ROOT/'results')
    ap.add_argument('--output-directory',type=Path,default=FIGURES)
    args=ap.parse_args()
    args.output_directory.mkdir(parents=True,exist_ok=True)
    checked=json.loads((args.results_dir/'independent_checks.json').read_text())
    summary=json.loads((args.results_dir/'summary.json').read_text())
    components=['Attribution','Memory','Beliefs','Commitment']
    lines=[r'\begin{tikzpicture}',r'\begin{axis}[width=13cm,height=6.1cm,',
           r'ymin=-10,ymax=110,xmin=.5,xmax=4.5,xtick={1,2,3,4},',
           r'xticklabels={Attribution,Memory,Beliefs,Commitment},',
           r'ylabel={Paired Change (Percentage Points)},ytick={0,25,50,75,100},',
           r'ymajorgrids=true,legend style={at={(.5,1.16)},anchor=south,legend columns=3,column sep=8pt}]']
    annotations=[]
    for index,(name,label,color,mark) in enumerate(MODELS):
        points=[]
        for x,component in enumerate(components,1):
            row=next(r for r in checked if r['model']==name and r['component']==component)
            assert row['scheduled']==8 and 0<row['pairs']<=8
            assert -10<=row['difference_pp']<=100
            points.append(f"({x+(index-1)*.16:.2f},{row['difference_pp']:.1f})")
            if row['pairs']<row['scheduled']:
                annotations.append(r'\node[anchor=south west,font=\scriptsize,text='+color+
                    '] at (axis cs:'+f"{x+(index-1)*.16:.2f},{row['difference_pp']:.6f}"+
                    ') {'+f"{row['pairs']}/{row['scheduled']} pairs"+'};')
        lines.append(r'\addplot[only marks,mark='+mark+',mark size=3pt,'+color+'] coordinates {'+' '.join(points)+'};')
        lines.append(r'\addlegendentry{Qwen2.5 '+label+'}')
    lines.extend(annotations)
    lines += [r'\end{axis}',r'\end{tikzpicture}']
    (args.output_directory/'M07_twin_profile.tex').write_text('\n'.join(lines)+'\n')
    conditions=['transferred','reconstructed','persona_only']
    lines=[r'\begin{tikzpicture}',r'\begin{axis}[width=13cm,height=6.1cm,',
           r'ymin=-5,ymax=110,xmin=.5,xmax=4.5,xtick={1,2,3,4},',
           r'xticklabels={\shortstack{Exact\\Copy},\shortstack{Reworded\\Record},\shortstack{Persona\\Only},Arithmetic},',
           r'ylabel={Agreement or Accuracy (Percent)},ytick={0,25,50,75,100},',
           r'ymajorgrids=true,legend style={at={(.5,1.16)},anchor=south,legend columns=3,column sep=8pt}]']
    for index,(name,label,color,mark) in enumerate(MODELS):
        values=[]
        for condition in conditions:
            rows=[r for r in summary['continuity'] if r['run']==name and
                  r['condition']==condition and r['probe'] in ['memory_action','belief_action','goal_action']]
            assert sum(r['scheduled_pairs'] for r in rows)==24
            assert sum(r['valid_pairs'] for r in rows)==24
            values.append(100*sum(r['agreements'] for r in rows)/24)
        coverage=[r for r in summary['coverage'] if r['run']==name]
        values.append(100*sum(r['control_correct'] for r in coverage)/sum(r['controls'] for r in coverage))
        points=' '.join(f'({x+(index-1)*.16:.2f},{v:.6f})' for x,v in enumerate(values,1))
        lines.append(r'\addplot[only marks,mark='+mark+',mark size=3pt,'+color+'] coordinates {'+points+'};')
        lines.append(r'\addlegendentry{Qwen2.5 '+label+'}')
    lines += [r'\end{axis}',r'\end{tikzpicture}']
    (args.output_directory/'M07_twin_stability.tex').write_text('\n'.join(lines)+'\n')
    print('Wrote two numerical TikZ figures from checked outputs.')


if __name__=='__main__':
    main()
