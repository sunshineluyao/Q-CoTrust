"""Plot the solved adoption condition and the distinct learned-policy comparison."""
from pathlib import Path
import argparse
import numpy as np
import pandas as pd
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from matplotlib.colors import ListedColormap
from matplotlib.patches import Patch
from matplotlib.ticker import MultipleLocator

def draw(data, figures):
    figures.mkdir(parents=True,exist_ok=True)
    colors=['#674582','#F0EDF3','#057668']; dark='#31233D'
    plt.rcParams.update({'font.size':10,'font.family':'DejaVu Sans','axes.spines.top':False,'axes.spines.right':False,'pdf.fonttype':42})
    learned=pd.read_csv(data/'trained_grid.csv')
    fig,axes=plt.subplots(2,3,figsize=(12.4,5.7),layout='constrained')
    for ax,h in zip(axes.flat,sorted(learned.review_quality.unique())):
        s=learned[learned.review_quality==h].sort_values(['review_cost','pair_cost'])
        labels=np.select([s.sim95_high<0,s.sim95_low>0],[0,2],1).reshape(3,6)
        means=s.net_gain.to_numpy().reshape(3,6)
        ax.imshow(labels,cmap=ListedColormap(colors),vmin=-.5,vmax=2.5,aspect='auto')
        ax.set(xticks=range(6),xticklabels=['0','.010','.025','.055','.100','.200'],
               yticks=range(3),yticklabels=['.50','.95','1.40'],xlabel='Pair price',ylabel='Review fee')
        ax.set_title(f'Expert accuracy {h:.0%}',loc='left',fontweight='bold',color=dark,fontsize=12)
        for i,j in np.ndindex(means.shape):
            ax.text(j,i,f'{1000*means[i,j]:+.0f}',ha='center',va='center',color='white' if labels[i,j]!=1 else dark,fontsize=10)
        ax.set_xticks(np.arange(-.5,6),minor=True);ax.set_yticks(np.arange(-.5,3),minor=True)
        ax.grid(which='minor',color='white',linewidth=1.8);ax.tick_params(which='both',length=0)
        for spine in ax.spines.values():spine.set_visible(False)
    leg=axes.flat[-1];leg.set_axis_off()
    leg.text(.02,.90,'How to read a cell',transform=leg.transAxes,color=dark,fontsize=13,fontweight='bold')
    leg.text(.02,.76,'Label = full minus classical net points\nper 1,000 simulated cases.',transform=leg.transAxes,color=dark,va='top',fontsize=10.5)
    leg.legend(handles=[Patch(facecolor=colors[2],label='Full system leads'),Patch(facecolor=colors[0],label='Classical system leads'),Patch(facecolor=colors[1],label='Interval includes zero')],loc='lower left',frameon=False,fontsize=10.2,borderaxespad=0,bbox_to_anchor=(.0,.12))
    leg.text(.02,.035,'Colors use 95% simultaneous intervals.',transform=leg.transAxes,fontsize=9.5,color=dark)
    for ext in ['pdf','png']:fig.savefig(figures/('trained-price-quality-grid.'+ext),dpi=180,bbox_inches='tight',pad_inches=.06)
    plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(10.7,4.6),sharex=True,sharey=True,layout='constrained')
    r=np.linspace(0,1.40,281);B=4.10
    for ax,vis in zip(axes,[.85,1.0]):
        p_q=(1+vis/np.sqrt(2))/2
        for h,color,style in [(.85,'#A64340',':'),(.96,'#006B5F','-'),(1.,'#635182','--')]:
            boundary=np.minimum(B*(p_q-.75),r+B*(p_q-h))
            within=boundary>=0
            ax.plot(r[within],boundary[within],style,color=color,lw=2.5,label=f'Expert {h:.0%}')
            if h==.96:ax.fill_between(r,0,boundary,where=within,color='#BCE1D9',alpha=.80)
        ax.set_title(f'Local pair succeeds {p_q:.2%}',loc='left',color=dark,fontweight='bold')
        ax.set(xlim=(0,1.4),ylim=(0,.48),xlabel='Expert fee per reviewed case')
        ax.xaxis.set_major_locator(MultipleLocator(.2));ax.yaxis.set_major_locator(MultipleLocator(.1));ax.grid(axis='y',alpha=.17)
    axes[0].set_ylabel('Price per pair consumed');axes[1].legend(loc='upper right',frameon=True,fontsize=9)
    fig.supxlabel('Below a curve, a ready pair strictly beats both local classical handling and expert review.\nShading shows this region for a 96%-accurate expert.',fontsize=10,color=dark)
    for ext in ['pdf','png']:fig.savefig(figures/('exact-adoption-region.'+ext),dpi=180,bbox_inches='tight',pad_inches=.06)
    plt.close(fig)
if __name__=='__main__':
    args=argparse.ArgumentParser(description=__doc__);args.add_argument('--data',type=Path,default=Path('results/adoption_validation'));args.add_argument('--figures',type=Path,default=Path('docs/tutorials/figures'));options=args.parse_args();draw(options.data,options.figures)
