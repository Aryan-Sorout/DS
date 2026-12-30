"""Refresh every analysis, text report and figure from the repository root."""
import contextlib
import runpy
from pathlib import Path
import matplotlib.pyplot as plt
import numpy as np

plt.rcParams.update({'axes.spines.top': False, 'axes.spines.right': False,
                     'axes.spines.left': False, 'font.size': 11})
teal, navy = '#008578', '#213653'


def render(folder, title):
    path = Path(folder)
    with (path/'results.txt').open('w') as output, contextlib.redirect_stdout(output):
        state = runpy.run_path(str(path/'run.py'))
    fig, ax = plt.subplots(figsize=(9, 4.6), layout='constrained')
    ax.set_title(title, loc='left', color=navy, weight='bold', pad=18)
    ax.set_axisbelow(True)
    ax.grid(axis='y', color='#e7edf1')
    lines = (path/'results.txt').read_text().splitlines()
    if folder == 'traffic-forecast':
        years = np.arange(1956, 1961)
        for i, label in enumerate(['Same month last year', 'Log ridge']):
            ax.bar(years + (i-.5)*.38, np.array(state['errors'])[:, i],
                   width=.38, label=label, color=[navy, teal][i])
        ax.legend(frameon=False, loc='upper center', ncol=2)
        ax.set_ylim(0, 60)
        ax.set_ylabel('Mean absolute error (thousands)')
    elif folder == 'digit-review':
        cuts = np.linspace(0, .99, 50)
        values = [state['score'](state['test'], state['truth'], t) for t in cuts]
        ax.plot([n/len(state['test'])*100 for n, _ in values],
                [a*100 for _, a in values], color=teal)
        ax.scatter(state['count']/len(state['test'])*100, state['accuracy']*100,
                   color=navy, s=80, label='Validation choice', zorder=4)
        ax.legend(frameon=False)
        ax.set(xlabel='Accepted without review (%)', ylabel='Accuracy on accepted digits (%)')
    elif folder == 'wine-segments':
        ax.bar(range(2,8), [float(line.split()[-1]) for line in lines[:6]],
               color=[navy, teal]+[navy]*4)
        ax.set(xlabel='Number of clusters', ylabel='Median adjusted Rand index', ylim=(0,1))
    elif folder == 'checkout-test':
        for i, line in enumerate(lines[1:4]):
            label, lift, interval, _ = line.split(' | ')
            lo, hi = map(float, interval.split('[')[1][:-1].split(', '))
            ax.plot([lo, hi], [i, i], lw=3, color=teal)
            ax.scatter(float(lift.split()[0]), i, color=navy, zorder=3, s=70)
        ax.axvline(0, color=navy, ls=':')
        ax.set_yticks(range(3), ['Purchase', 'Refund', 'Kept purchase'])
        ax.set(xlabel='Variant minus control (percentage points), 95% intervals', ylim=(-.5,2.5))
    else:
        matrix = np.full((12,5), np.nan)
        for cohort, age, _, _, pct in state['rows']:
            if age:
                matrix[cohort, age-1] = pct
                ax.text(age-1, cohort, f'{pct:.1f}', ha='center', va='center', color=navy)
        ax.grid(False)
        ax.imshow(matrix[:-1], cmap='GnBu', aspect='auto', vmin=10, vmax=70)
        ax.set_xticks(range(5), ['M1','M2','M3','M4','M5'])
        ax.set_yticks(range(11), range(1,12))
        ax.set_ylabel('First purchase cohort')
    fig.savefig(path/'report.png', dpi=150)
    plt.close(fig)


render('digit-review', 'How much handwriting can be processed automatically?')
render('traffic-forecast', 'A growing market rewards trend modeling except in 1958')
render('wine-segments', 'Three clusters are the most stable across resamples')
render('checkout-test', 'More orders come with more refunds · simulated trial')
render('retention-sql', 'Repeat purchase rate by month (%) · simulated orders')
