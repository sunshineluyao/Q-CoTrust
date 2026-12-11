"""Joint paired-seed uncertainty for the 90 trained cells and the review-fee dip."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd

def simultaneous(data, seed):
    """Maximum standardized centered bootstrap deviation over this family of contrasts."""
    values=data.to_numpy(); n=len(values);mean=values.mean(axis=0)
    se=values.std(axis=0,ddof=1)/np.sqrt(n)
    draws=np.random.default_rng(seed).integers(0,n,size=(10000,n))
    means=np.concatenate([values[ix].mean(axis=1) for ix in np.array_split(draws,20)])
    positive=se>1e-15
    critical=float(np.quantile(np.abs((means[:,positive]-mean[positive])/se[positive]).max(axis=1),.95)) if positive.any() else 0.
    return mean,se,mean-critical*se,mean+critical*se,np.quantile(means,[.025,.975],axis=0)

def main():
    ap=argparse.ArgumentParser(description=__doc__);ap.add_argument('--out',type=Path,default=Path('results/adoption_validation'));folder=ap.parse_args().out
    raw=pd.read_csv(folder/'paired_seeds.csv.gz')
    wide=raw.pivot(index='seed',columns=['pair_cost','review_cost','review_quality'],values='net_utility')
    assert wide.shape==(30,90)
    _,_,lo,hi,_=simultaneous(wide,20261212)
    grid=pd.read_csv(folder/'trained_grid.csv').set_index(list(wide.columns.names))
    grid['sim95_low']=pd.Series(lo,index=wide.columns);grid['sim95_high']=pd.Series(hi,index=wide.columns)
    grid.to_csv(folder/'trained_grid.csv',float_format='%.10f')
    subset={}; select=lambda r:wide.xs(r,level='review_cost',axis=1)
    low,mid,high=select(.50),select(.95),select(1.40)
    for k in mid.columns:
        subset[(*k,'average_endpoints_minus_middle')]=(low[k]+high[k])/2-mid[k]
        subset[(*k,'low_minus_middle')]=low[k]-mid[k]
        subset[(*k,'high_minus_middle')]=high[k]-mid[k]
    d=pd.DataFrame(subset);mean,se,lo,hi,ci=simultaneous(d,20261213)
    report=pd.DataFrame(dict(mean=mean,seed_se=se,point95_low=ci[0],point95_high=ci[1],
                             sim95_low=lo,sim95_high=hi),index=d.columns)
    report.index.names=['pair_cost','review_quality','contrast']
    report.to_csv(folder/'review_shape.csv',float_format='%.10f')

if __name__=='__main__':
    main()
