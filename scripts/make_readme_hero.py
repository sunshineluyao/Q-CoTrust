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
desc='In one solved case the team chooses a pair at a review fee of 0.50 and review at 0.30. In 90 matched settings the full system leads in 9 settings, the classical team in 24, and 57 are inconclusive.'
for small in [False,True]:
    w,h=(420,503) if small else (960,338)
    lines=start(w,h,desc)
    x=22 if small else 32
    txt(x,37,'Q-CoTrust   /   ADOPTION TEST',15 if small else 17,lav)
    txt(x,80,'One decision, two tests',22 if small else 36)
    txt(x,126,'One eligible case',20,mint)
    txt(x,157,'Pair price 0.055   ·   Expert accuracy 96%',16 if small else 18,dim,400)
    for i,(fee,win,c) in enumerate([(.50,'Use pair',lav),(.30,'Review',mint)]):
        y=193+i*49
        txt(x,y+6,f'Review fee {fee:.2f}',18,ink,400)
        txt(x+181,y+6,'→',24,dim)
        rect(x+226,y-19,135,37,c,9)
        txt(x+293,y+6,win,17,night,700,'middle')
    dx,dy=(22,298) if small else (510,126)
    if small:rect(22,271,375,1,'#59516F')
    else:rect(466,110,1,181,'#59516F')
    txt(dx,dy,'90 matched settings',20,mint)
    count=[counts['full'],counts['classical'],counts['unclear']]
    colors=[mint,lav,'#667290']
    for i in range(90):
        col=0 if i<count[0] else 1 if i<sum(count[:2]) else 2
        circle(dx+5+(i%15)*12,dy+33+(i//15)*13,4.6,colors[col])
    for i,(num,label) in enumerate(zip(count,['Full leads','Classical leads','Inconclusive'])):
        txt(dx+228,dy+42+i*30,num,19,colors[i] if i<2 else dim,700,'end')
        txt(dx+238,dy+42+i*30,label,16,ink,400)
    txt(dx,dy+142,'Equal safeguards  ·  Simultaneous 95% intervals',14 if small else 16,dim,400)
    if small:
        txt(22,479,'Each dot represents one price and accuracy setting.',13,dim,400)
    else:
        txt(32,312,'One decision uses expected scores. The simulations compare trained teams across settings.',17,dim,400)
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
