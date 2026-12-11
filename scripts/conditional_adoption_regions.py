"""Check three conditional adoption theorems against independently scored routes and draw their ranges."""
import argparse
from fractions import Fraction
from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def cutoffs(value, classical_success, pair_success, pair_price, review_fee, expert_success):
    gross_premium = value * (pair_success - classical_success)
    pair_ceiling = min(gross_premium, review_fee + value * (pair_success - expert_success))
    review_floor = pair_price + value * (expert_success - pair_success)
    expert_ceiling = pair_success + (review_fee - pair_price) / value
    return gross_premium, pair_ceiling, review_floor, expert_ceiling


def slice_decisions(value, classical_success, pair_success, pair_price, review_fee, expert_success):
    premium, ceiling, floor, accuracy_limit = cutoffs(
        value, classical_success, pair_success, pair_price, review_fee, expert_success)
    return (0 <= pair_price < ceiling,
            pair_price < premium and review_fee >= 0 and review_fee > floor,
            pair_price < premium and 0 <= expert_success <= 1 and expert_success < accuracy_limit)


def check_slices(data_dir):
    frame = pd.read_csv(data_dir / 'theory_grid.csv')
    rows = []
    for case in frame.itertuples(index=False):
        actual = case.net_pair > max(case.net_classical, case.net_review)
        decisions = slice_decisions(4.10, case.local_classical_success, case.local_pair_success,
                                    case.pair_price, case.review_price, case.review_success)
        assert all(decision == actual for decision in decisions)
        premium, ceiling, floor, expert_limit = cutoffs(
            4.10, case.local_classical_success, case.local_pair_success,
            case.pair_price, case.review_price, case.review_success)
        rows.append((case.pair_price, case.review_price, case.review_success, case.pair_visibility,
                     case.local_classical_success, case.local_pair_success, premium, ceiling, floor,
                     expert_limit, case.pair_price < premium, actual, *decisions))
    assert len(rows) == 525
    columns = ['pair_price', 'review_fee', 'expert_success', 'visibility',
               'local_classical_success', 'local_pair_success', 'gross_local_premium',
               'pair_price_strict_upper', 'review_fee_strict_lower', 'expert_success_strict_upper',
               'local_gate_for_review_and_success', 'strict_from_direct_scores',
               'from_pair_price', 'from_review_fee', 'from_expert_success']
    pd.DataFrame(rows, columns=columns).to_csv(data_dir / 'conditional_slices.csv', index=False)
    # Exact rational arithmetic keeps equality distinct from a rounded displayed cutoff.
    value, classical, pair = Fraction(4), Fraction(3, 4), Fraction(7, 8)
    q = Fraction
    tests = [(q(1,4), q(1,2), q(15,16), False), # Binding review comparison, three equivalent faces.
             (q(1,2), q(2), q(1), False),       # Binding local-classical price.
             (q(3,4), q(2), q(0), False),       # Even a fallible expert cannot rescue an overpriced pair.
             (q(0), q(0), q(3,4), True),        # Zero is included when both comparisons are strict.
             (q(1,4), q(2), q(1), True),        # Perfect expert is included for a sufficiently high review fee.
             (q(0), q(1,2), q(1), False)]       # H equals one here, so one is excluded.
    for price, fee, expert, expected in tests:
        decisions = slice_decisions(value, classical, pair, price, fee, expert)
        assert decisions == (expected,) * 3, (price, fee, expert, decisions)
    for fee in (q(0), q(1,2), q(4,5), q(19,20), q(21,20), q(7,5), q(10)):
        conventional = 1 - q(2,5) * fee
        consuming = max(q(116,100) - q(3,5) * fee, q(685,1000) - q(1,10) * fee)
        assert (consuming > conventional) == (fee < q(4,5) or fee > q(21,20))
    return len(rows)


def draw_regions(figures):
    figures.mkdir(parents=True, exist_ok=True)
    b, classic, pair = 4.10, .75, (1 + 1 / np.sqrt(2)) / 2
    _, ceiling, floor, quality = cutoffs(b, classic, pair, .055, .50, .96)
    fig, axes = plt.subplots(4, 1, figsize=(12, 4.8))
    fig.subplots_adjust(left=.385, right=.969, top=.92, bottom=.09, hspace=1.12)
    teal, grey, ink = '#00796B', '#CBC7D0', '#342638'
    specs = [
        ('1a   Price per pair', 'Review fee 0.50, expert success 96%', .115,
         [(0, ceiling)], [0, ceiling, .10], ['0', '0.06357', '0.10'], False),
        ('1b   Fee per expert review', 'Pair price 0.055, expert success 96%', 1.15,
         [(floor, 1.15)], [0, floor, 1.0], ['0', '0.49143', '1.00'], True),
        ('1c   Expert success probability', 'Pair price 0.055, review fee 0.50', 1.,
         [(0, quality)], [0, .50, quality, 1], ['0%', '50%', '96.209%', '100%'], False),
        ('Two referral policies (constructed)', 'Pair price 0.05, expert quality fixed', 1.56,
         [(0, .80), (1.05, 1.56)], [0, .80, 1.05, 1.40], ['0', '0.80', '1.05', '1.40'], True)]
    for ax, (title, fixed, end, intervals, ticks, labels, extend) in zip(axes,specs):
        ax.set_xlim(-end*.035, end*1.04)
        ax.set_ylim(-.35,.35)
        ax.axis('off')
        ax.plot([0,end], [0,0], c=grey, lw=4, solid_capstyle='butt')
        ax.text(-.58,.72,title,transform=ax.transAxes,ha='left',va='center',color=ink,
                weight='bold',fontsize=14.5)
        ax.text(-.58,.10,fixed,transform=ax.transAxes,ha='left',va='center',color=ink,fontsize=11.2)
        for low, high in intervals:
            ax.plot([low,high], [0,0], c=teal,lw=6,solid_capstyle='butt')
            for pos in (low,high):
                if extend and pos==end:
                    ax.annotate('',(end*1.025,0),(end*.98,0),
                                arrowprops=dict(arrowstyle='-|>',lw=2.7,color=teal))
                else:
                    ax.plot(pos,0,'o',mec=teal,mfc=teal if pos==0 else 'white',ms=8,mew=2,zorder=3)
        for point,label in zip(ticks,labels):
            align='right' if label=='96.209%' else 'left' if label=='100%' else 'center'
            ax.text(point,-.23,label,va='top',ha=align,fontsize=11,color=ink)
    for suffix in ('png','pdf'):
        fig.savefig(figures / f'conditional-adoption-slices.{suffix}',dpi=190,facecolor='white')
    plt.close(fig)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--data',type=Path,default=Path('results/adoption_validation'))
    parser.add_argument('--figures',type=Path,default=Path('docs/tutorials/figures'))
    args = parser.parse_args()
    count = check_slices(args.data)
    draw_regions(args.figures)
    print(f'{count} route comparisons agree with all three conditional decisions; exact boundary checks passed.')


if __name__ == '__main__':
    main()
