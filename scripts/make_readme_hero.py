"""Build the responsive README figure and the three small benchmark diagrams."""
from collections import Counter
import csv
from html import escape
import json
import math
from pathlib import Path

root = Path(__file__).resolve().parents[1]
out = root/'docs/media'
source = 'results/adoption_validation/trained_grid.csv'
with (root/source).open() as stream:
    counts = Counter('full' if float(r['sim95_low'])>0 else 'classical' if float(r['sim95_high'])<0 else 'unclear'
                     for r in csv.DictReader(stream))
assert counts == {'full':9, 'classical':24, 'unclear':57}
p = 4.1*(.5+math.sqrt(2)/4)-2.1-.055
expert = 4.1*.96-2.1
assert expert-.50 < p < expert-.30
ink='#FAF9FF'
dim='#CECBE3'
mint='#6AE6CE'
lav='#CEB2FF'
gold='#FFD28D'
night='#19172E'
def start(w,h,desc):
    return [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" role="img"><title>{escape(desc)}</title>',
            '<defs><linearGradient id="bg" x2="1" y2=".6"><stop stop-color="#251B40"/><stop offset="1" stop-color="#112437"/></linearGradient></defs>',
            f'<rect width="{w}" height="{h}" rx="16" fill="url(#bg)"/><g font-family="DejaVu Sans, sans-serif">']
def txt(x,y,s,size=21,c=ink,weight=700,anchor='start'):
    lines.append(f'<text x="{x}" y="{y}" text-anchor="{anchor}" font-weight="{weight}" font-size="{size}" fill="{c}">{escape(str(s))}</text>')
def rect(x,y,w,h,c,r=5):
    lines.append(f'<rect x="{x}" y="{y}" width="{w}" height="{h}" rx="{r}" fill="{c}"/>')
def circle(x,y,r,c):
    lines.append(f'<circle cx="{x}" cy="{y}" r="{r}" fill="{c}"/>')
def save(file):
    (out/file).write_text('\n'.join(lines+['</g></svg>'])+'\n')
desc='AI determines how agents act, economics values the outcome and quantum physics describes their shared resource. One adoption decision connects proof, counterexample and simulation.'
for small in [False,True]:
    w,h=(510,778) if small else (1080,483)
    lines=start(w,h,desc)
    lines.append('<g transform="translate(3 11) scale(.9)">' if small else '<g transform="translate(2 13) scale(.94)">')
    for x,y,c in [(280,158,lav),(174,324,mint),(386,324,gold)]:
        lines.append(f'<circle cx="{x}" cy="{y}" r="154" fill="{c}" fill-opacity=".105" stroke="{c}" stroke-width="2.5"/>')
    for x,y,c,title,detail in [(280,94,lav,'AI','Local decisions'),(116,337,mint,'Economics','Team payoff'),(442,323,gold,'Quantum','physics')]:
        txt(x,y,title,23,c,700,'middle')
        txt(x,y+29,detail,21 if c==gold else 18,gold if c==gold else ink,700 if c==gold else 400,'middle')
    txt(442,381,'Bell pair',18,ink,400,'middle')
    for x,y,l1,l2,c in [(191,213,'Who','acts?',ink),(369,213,'Local','readout',ink),(280,350,'Pair','price',ink),(280,261,'Buy a','pair?',mint)]:
        txt(x,y,l1,18,c,700,'middle')
        txt(x,y+22,l2,18,c,700,'middle')
    lines.append('</g>')
    x,y=(28,488) if small else (561,70)
    txt(x,y,'Q-CoTrust',33 if small else 39,ink)
    txt(x,y+37,'One decision under equal oversight',21 if small else 23,dim,400)
    for i,(method,finding,c) in enumerate([('RQ1    Proof','Beat every feasible alternative after costs.',lav),('RQ2    Counterexample','More meetings can still cost the team points.',gold),('RQ3    Matched simulations','9 full wins, 24 classical wins, 57 inconclusive.',mint)]):
        yy=y+(82 if small else 112)+i*(78 if small else 101)
        txt(x,yy,method,21 if small else 24,c)
        txt(x,yy+31,finding,18 if small else 20,ink,400)
    save('q-cotrust-hero'+('-mobile' if small else '')+'.svg')
lines=start(348,156,'A meeting earns both travelers one. They earn zero if they choose different locations.')
for i,name in enumerate(['Clock','Gate']):
    txt(151+119*i,30,name,22,dim,700,'middle')
    txt(49,77+53*i,name,22,ink,700,'middle')
    for j in range(2):
        hit=i==j
        rect(96+118*j,45+52*i,111,46,mint if hit else '#393756',8)
        txt(151+118*j,76+52*i,'1, 1' if hit else '0, 0',24,night if hit else dim,700,'middle')
save('coordination-matrix.svg')
lines=start(348,156,'Both teams have T. Only the full team has A and I.')
for i,s in enumerate('AIT'):
    txt(168+i*71,30,s,22,dim,700,'middle')
for i,name in enumerate(['Full','Classical']):
    txt(13,77+i*53,name,20,ink)
    for j in range(3):
        on=i==0 or j==2
        rect(138+j*71,45+i*52,60,46,(mint if j==2 else lav) if on else '#373657',8)
        txt(168+j*71,77+i*52,int(on),24,night if on else dim,700,'middle')
save('matched-roles.svg')
lines=start(348,156,'A sets the rule, I supplies a pair and T chooses a route.')
rect(42,59,260,3,dim)
for i,(l,s,c) in enumerate(zip('AIT',['Policy','Supply','Review'],[lav,gold,mint])):
    x=56+i*118
    circle(x,60,36,c)
    txt(x,72,l,34,night,700,'middle')
    txt(x,132,s,22,ink,700,'middle')
save('role-order.svg')
(out/'hero.json').write_text(json.dumps({'alt':desc,'generator':'scripts/make_readme_hero.py',
 'desktop':'docs/media/q-cotrust-hero.svg','phone':'docs/media/q-cotrust-hero-mobile.svg',
 'source':source,'unit':'one price and expert-accuracy setting','counts':counts,
 'example':{'pair':p,'review at .50':expert-.50,'review at .30':expert-.30}},indent=2)+'\n')
