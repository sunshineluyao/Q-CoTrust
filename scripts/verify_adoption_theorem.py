"""Verify the one-claim adoption rule by enumeration and independent simulated cases."""
from itertools import product
from pathlib import Path
import argparse
import csv
import json
import numpy as np

PRICES=(0., .01, .025, .055, .10, .20, .45)
FEES=(0., .30, .50, .95, 1.40)
EXPERT=(.50,.70,.85,.96,1.)
VISIBILITY=(.70,.85,1.)
V,L=2.,2.10
B=V+L
TRIALS=4096
SEEDS=30

def classical_plans():
    maps=list(product((0,1),repeat=2))
    types=list(product((0,1),repeat=2))
    joint=[(f,k) for f,k in product(maps,repeat=2)]
    correct=np.array([[(f[x]^k[y])==(x|y) for x,y in types] for f,k in joint])
    return joint,correct

def simulate():
    joint,correct=classical_plans()
    balanced=[joint[next(i for i,row in enumerate(correct) if sum(row)==3 and not row[t])]
              for t in range(4)]
    f,k=np.array([m[0] for m in balanced]),np.array([m[1] for m in balanced])
    cosine=np.cos(np.deg2rad(np.array([0.,90.])[:,None]-np.array([-45.,-135.])[None,:]))
    samples=[]
    for seed in range(SEEDS):
        rng=np.random.default_rng(20261211+seed)
        x,y=rng.integers(0,2,(2,TRIALS)); truth=x|y
        chosen=rng.integers(0,4,TRIALS);flip=rng.integers(0,2,TRIALS)
        classical=((f[chosen,x]^flip)^(k[chosen,y]^flip))==truth
        first=rng.integers(0,2,TRIALS);measurement=rng.random(TRIALS);review=rng.random(TRIALS)
        for visibility in VISIBILITY:
            agree=measurement < (1+visibility*cosine[x,y])/2
            second=np.where(agree,first,1-first)
            pair=(first^second)==truth
            for h in EXPERT:
                samples.append((seed,visibility,h,classical.mean(),pair.mean(),(review<h).mean()))
    return np.array(samples)

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--out',type=Path,default=Path('results/adoption_validation'))
    args=parser.parse_args();args.out.mkdir(parents=True,exist_ok=True)
    _,classical=classical_plans();p_c=classical.mean(axis=1).max()
    assert p_c==.75
    sample=simulate();rows=[];worst=0
    for p,r,h,v in product(PRICES,FEES,EXPERT,VISIBILITY):
        p_q=(1+v/np.sqrt(2))/2
        local_values=B*classical.mean(axis=1)-L
        expected=np.array([max(local_values),B*p_q-L-p,B*h-L-r])
        base=max(expected[0],expected[2]); forced=expected[1]-base
        tau=min(B*(p_q-p_c),r+B*(p_q-h))
        through_formula=max(0.,tau-p)
        assert np.isclose(forced,tau-p) and np.isclose(through_formula,max(expected)-base)
        # Evaluate the analytically chosen policies on unseen sampled flags, measurements and reviews.
        selects=int(np.argmax(expected));cmp=[0,2][int(expected[2]>expected[0])]
        draws=sample[(sample[:,1]==v)&(sample[:,2]==h),3:]*B-L-np.array([0.,p,r])
        holdout=draws[:,selects]-draws[:,cmp]
        worst=max(worst,abs(holdout.mean()-through_formula))
        opts='|'.join(name for name,n in zip(('classical','pair','review'),expected)
                      if np.isclose(n,max(expected),atol=1e-10,rtol=0))
        rows.append(dict(pair_price=p,review_price=r,review_success=h,pair_visibility=v,
             local_classical_success=p_c,local_pair_success=p_q,pair_break_even=tau,
             pair_minus_best_alternative=forced,optional_pair_gain=through_formula,
             net_classical=expected[0],net_pair=expected[1],net_review=expected[2],
             best_route=opts,mc_gain=float(holdout.mean()),mc_se=float(holdout.std(ddof=1)/np.sqrt(SEEDS))))
    with (args.out/'theory_grid.csv').open('w',newline='') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    # Two feasible pair-using policies with different referral workloads, plus the conventional policy.
    curve={}
    for fee in (.50,.95,1.40):
        classical_score=1.-.40*fee
        with_access=max(classical_score,1.21-.60*fee,.735-.10*fee)
        curve[f'{fee:.2f}']=round(with_access-classical_score,6)
    assert np.allclose(list(curve.values()),[.110,.020,.155])
    info=dict(cells=len(rows),shared_cases_per_setting=TRIALS*SEEDS,independent_seed_blocks=SEEDS,
              cases_per_seed=TRIALS,max_absolute_mc_gain_error=worst,
              dip_example=curve,prng_seed_start=20261211)
    (args.out/'theory_checks.json').write_text(json.dumps(info,indent=2)+'\n')
    print(json.dumps(info))
if __name__=='__main__':
    main()
