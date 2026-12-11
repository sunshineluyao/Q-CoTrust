"""Reproduce the complete price-by-review-quality grid for role-matched teams.

Run from the repository root with PYTHONPATH=src. Archived fits are reused once.
All other cells retrain with the original configuration and the same 30 seeds.
Outputs distinguish a fixed policy's performance from an optimized menu value.
"""
from __future__ import annotations

import argparse
from concurrent.futures import ProcessPoolExecutor
from dataclasses import replace
from itertools import product
from pathlib import Path
import csv
import json
import numpy as np
import pandas as pd

from qcotrust.benchmark import train_and_evaluate
from qcotrust.config import load_config
from qcotrust.stats import bootstrap_ci

ROOT = Path(__file__).resolve().parents[1]
PAIR = (0., .01, .025, .055, .10, .20)
REVIEW = (.50, .95, 1.40)
QUALITY = (.50, .70, .85, .96, 1.)
METHODS = ('qcot_ait', 'qcot_t')
KEY = ['pair_cost', 'review_cost', 'review_quality', 'method', 'adapter', 'seed']
METRICS = ['net_utility','gross_utility','resource_cost','success_rate',
           'entanglement_rate','escalation_rate']
FIELDS = KEY + METRICS + ['source']
CONFIG = None

def init_worker(config_file):
    global CONFIG
    CONFIG = load_config(config_file)

def train(key):
    p, r, h, method, adapter, seed = key
    config = replace(CONFIG, quantum_pair_cost=p, escalation_cost=r,
                     escalation_success_high_risk=h)
    metrics, _ = train_and_evaluate(seed, adapter, 'local', 'high_order', 'restricted', method,
                                    config, config.default_unreliable_fraction,
                                    config.default_visibility_center)
    return {**dict(zip(KEY, key)), **{m: metrics[m] for m in METRICS}, 'source':'new_fit'}

def summarize(frame, out):
    summaries, seeds_out = [], []
    for p,r,h in product(PAIR, REVIEW, QUALITY):
        q=frame.query("method=='qcot_ait' and pair_cost==@p and review_cost==@r and review_quality==@h")
        c=frame.query("method=='qcot_t' and review_cost==@r and review_quality==@h")
        assert len(q)==len(c)==90 and not q.duplicated(['adapter','seed']).any()
        q=q.set_index(['seed','adapter']).sort_index()
        c=c.set_index(['seed','adapter']).sort_index()
        assert q.index.equals(c.index)
        differences=(q[METRICS]-c[METRICS]).groupby('seed').mean()
        assert len(differences)==30
        seed_rows=differences.reset_index().assign(pair_cost=p,review_cost=r,review_quality=h)
        seeds_out.append(seed_rows)
        net=differences.net_utility.to_numpy()
        lo,hi=bootstrap_ci(net, f"adoption_grid_v1|{p}|{r}|{h}|net")
        summaries.append(dict(pair_cost=p, review_cost=r, review_quality=h, n_seeds=len(net),
             net_gain=net.mean(), ci95_low=lo, ci95_high=hi,
             gross_gain=differences.gross_utility.mean(), cost_difference=differences.resource_cost.mean(),
             accuracy_gain=differences.success_rate.mean(), pair_use=q.entanglement_rate.mean(),
             review_full=q.escalation_rate.mean(), review_classical=c.escalation_rate.mean(),
             full_fit_source=','.join(sorted(q.source.unique())),
             classical_fit_source=','.join(sorted(c.source.unique()))))
    pd.DataFrame(summaries).to_csv(out/'trained_grid.csv',index=False,float_format='%.10f')
    pd.concat(seeds_out,ignore_index=True).to_csv(out/'paired_seeds.csv.gz',index=False,
            float_format='%.10f',compression={'method':'gzip','mtime':0})

def main():
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config',type=Path,default=ROOT/'configs/paper_v2.json')
    parser.add_argument('--archive',type=Path,default=ROOT/'results/camera_ready_sensitivity/seed_metrics.csv')
    parser.add_argument('--out',type=Path,default=ROOT/'results/adoption_validation')
    parser.add_argument('--workers',type=int,default=4)
    args=parser.parse_args(); args.out.mkdir(parents=True,exist_ok=True)
    config=load_config(args.config)
    source=pd.read_csv(args.archive)
    archive=source[source.method.isin(METHODS)].copy()
    archive.loc[archive.method=='qcot_t','pair_cost']=0.
    # Classical policies consume no pair. Their outcomes must agree across copied prices/suites.
    grouped=archive.groupby(KEY,sort=False)
    if (grouped[METRICS].max()-grouped[METRICS].min()).abs().max().max()>1e-8:
        raise ValueError('Duplicated archived policies disagree')
    archive=archive.drop_duplicates(KEY).assign(source='archived_fit')[FIELDS]
    all_keys={(p if m=='qcot_ait' else 0.,r,h,m,a,s)
              for p,r,h,m,a,s in product(PAIR,REVIEW,QUALITY,METHODS,config.adapters,config.seeds)}
    archived=set(archive[KEY].itertuples(index=False,name=None))
    checkpoint=args.out/'new_fits.csv'
    done=set(pd.read_csv(checkpoint)[KEY].itertuples(index=False,name=None)) if checkpoint.exists() else set()
    if done- (all_keys-archived): raise ValueError('Unexpected checkpoint keys')
    todo=sorted(all_keys-archived-done,key=lambda k:(k[5],k[4],k[1],k[2],k[0],k[3]))
    print(f'{len(all_keys)} unique fits, {len(archived)} archived, {len(done)} resumed, {len(todo)} to run.',flush=True)
    if todo:
        with checkpoint.open('a',newline='') as f, ProcessPoolExecutor(args.workers,initializer=init_worker,initargs=(args.config,)) as pool:
            writer=csv.DictWriter(f,fieldnames=FIELDS)
            if f.tell()==0: writer.writeheader()
            for n,row in enumerate(pool.map(train,todo,chunksize=8),1):
                writer.writerow(row)
                if n%50==0:
                    f.flush()
                if n%500==0: print(f'Completed {n}/{len(todo)} new fits.',flush=True)
    fresh=pd.read_csv(checkpoint)
    data=pd.concat([archive,fresh],ignore_index=True).sort_values(KEY)
    assert set(data[KEY].itertuples(index=False,name=None))==all_keys and len(data)==len(all_keys)
    data.to_csv(args.out/'unique_fits.csv.gz',index=False,float_format='%.10f',compression={'method':'gzip','mtime':0})
    summarize(data,args.out)
    manifest=dict(pair_prices=PAIR,review_prices=REVIEW,expert_accuracy=QUALITY,
                  n_cells=90,unique_fits=len(data),archived_fits=len(archive),new_fits=len(fresh),
                  paired_seeds=len(config.seeds),adapters=config.adapters,train_episodes=config.train_episodes,
                  eval_episodes=config.eval_episodes,horizon=config.horizon,pointwise_bootstrap_draws=5000)
    (args.out/'manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print('Validated and wrote all 90 settings.',flush=True)

if __name__=='__main__':
    main()
