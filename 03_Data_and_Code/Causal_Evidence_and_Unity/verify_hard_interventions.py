"""Independently verify saved laws and sharp binary harm bounds."""
import csv
from fractions import Fraction as F
from collections import defaultdict
from pathlib import Path
p = Path(__file__).resolve().parent / 'outputs'
rows=list(csv.DictReader((p/'hard_intervention_laws.csv').open()))
assert len(rows)==72
seen=set(); group=defaultdict(F)
for r in rows:
 key=tuple(r[k] for k in ['world','fixed_x','fixed_y','x','y'])
 assert key not in seen; seen.add(key)
 expected=F(1)
 for variable in ['x','y']:
  setting=r['fixed_'+variable]
  expected*=F(1,2) if setting=='natural' else int(setting==r[variable])
 assert F(r['probability'])==expected, r
 group[key[:3]]+=F(r['probability'])
assert len(group)==18 and all(x==1 for x in group.values())
# Independently enumerate every joint count table on 100 equally weighted units
# with both success margins fixed at 50. No structural-response code is imported.
feasible=[]
for n11 in range(101):
 n10=50-n11; n01=50-n11; n00=100-n11-n10-n01
 if min(n00,n01,n10,n11)<0: continue
 cells={(0,0):n00,(0,1):n01,(1,0):n10,(1,1):n11}
 assert sum(cells.values())==100
 assert sum((b-a)*count for (a,b),count in cells.items())==0
 feasible.append(F(n10,100))
 if n10==0: assert n01==0 and n00==n11==50
assert len(feasible)==51 and min(feasible)==0 and max(feasible)==F(1,2)
cf=list(csv.DictReader((p/'hard_intervention_counterfactuals.csv').open()))
assert len(cf)==8
for r in cf:
 same=r['y0']==r['y1']; expected=F(1,2) if same==(r['world']=='A') else F(0)
 assert F(r['probability'])==expected
summary=list(csv.DictReader((p/'hard_intervention_summaries.csv').open()))
assert len(summary)==2
for r in summary:
 assert F(r['success_without'])==F(r['success_with'])==F(1,2)
 assert F(r['average_effect'])==0
 assert F(r['harmed'])==F(r['helped'])==(0 if r['world']=='A' else F(1,2))
print('Passed: 72 intervention cells, 18 normalized distributions, 8 counterfactual cells, 2 summaries, and 51 feasible joint tables including the monotone endpoint.')
