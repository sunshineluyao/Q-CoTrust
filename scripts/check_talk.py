"""Reproduce the 23-slide talk using Python's standard library and repository data."""
import csv, math, sys
from pathlib import Path
from statistics import mean
from itertools import product
from collections import Counter
ROOT = Path(__file__).resolve().parents[1]
def rows(rel):
    with (ROOT / rel).open(newline='',encoding='utf-8-sig') as file:
        return list(csv.DictReader(file))
def check(a,b,tol=1e-8):
    if not math.isclose(a,b,abs_tol=tol,rel_tol=0):
        raise ValueError(f'{a} does not match {b}')
def decide(pair_price=.055, review_fee=.50, expert=.96, ready=True, eligible=True):
    scores={'Local':4.1*.75-2.1}
    if ready: scores['Pair']=4.1*(.5+math.sqrt(2)/4)-2.1-pair_price
    if eligible: scores['Review']=4.1*expert-2.1-review_fee
    best=max((k for k in scores if k!='Pair'),key=scores.get)
    return ('Pair' if ready and scores['Pair']>scores[best] else best), scores
for change,expect in [({},'Pair'),({'review_fee':.30},'Review'),({'expert':.97},'Review'),
                      ({'pair_price':.20},'Review'),({'ready':False,'eligible':False},'Local')]:
    route,values=decide(**change)
    if route!=expect: raise ValueError('Timeline decision changed')
    print(change or 'Reference',route,{k:round(v,5) for k,v in values.items()})
lab='docs/tutorials/robot-101/'
plans=rows(lab+'all-64-plans.csv')
check(sum(map(len,plans)),64)
check(max(int(n) for row in plans for n in row.values())/9,5/9)
q=rows(lab+'bell-actions.csv')
for a,b in product('123',repeat=2):
    sub=[r for r in q if r['start_A']==a and r['start_B']==b]
    check(len(sub),4)
    check(sum(float(r['conditional_probability']) for r in sub),1)
    check(sum(float(r['conditional_probability']) * int(r['meet']) for r in sub),1 if a==b else 3/8)
prob=sum(float(r['conditional_probability'])*int(r['meet']) for r in q)/9
check(prob,7/12)
print('Meeting probabilities 5/9 and 7/12. Ideal net increment',round(4.1*(prob-5/9)-.085,5))
theory=rows('results/adoption_validation/theory_grid.csv')
check(len(theory),525)
for r in theory:
    c,p,h=float(r['pair_price']),float(r['review_price']),float(r['review_success'])
    pq=.5+float(r['pair_visibility'])*math.sqrt(2)/4
    cap=min(4.1*(pq-.75),p+4.1*(pq-h))
    check(max(0,cap-c),float(r['optional_pair_gain']))
print('525 solved cases agree with the optional-use formula.')
grid=rows('results/adoption_validation/trained_grid.csv')
check(len(grid),90)
check(len(set((r['pair_cost'],r['review_cost'],r['review_quality']) for r in grid)),90)
tally=Counter('full' if float(r['sim95_low'])>0 else 'classical' if float(r['sim95_high'])<0 else 'uncertain' for r in grid)
if tally!={'full':9,'classical':24,'uncertain':57}:raise ValueError(tally)
print('Simultaneous 95% bands',dict(tally))
seed=rows('results/reference_v2/seed_metrics.csv')
for v,target,rate in [(.72,.032,0.),(.96,.036,.234)]:
    group=[r for r in seed if r['suite']=='fidelity_stress' and float(r['stress_value'])==v]
    def avg(m,k='net_utility'):return mean(float(r[k]) for r in group if r['method']==m)
    gain=avg('qcot_ait')-avg('trust_classical')
    use=avg('qcot_ait','entanglement_rate')
    check(gain,target,.0005);check(use,rate,.0005)
    print('Visibility',v,'vs 000',round(gain,3),'pair use',round(use,3))
sys.path.insert(0,str(ROOT / 'scripts'))
from check_first_result import main
main()
