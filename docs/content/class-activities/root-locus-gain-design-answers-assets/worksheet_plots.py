"""Cumulative, equally scaled root-locus plots and response comparisons."""
from pathlib import Path
from itertools import permutations
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

BLUE = '#155f91'
ORANGE = '#b65a1d'
PURPLE = '#7b3f8c'
GRAY = '#6b7280'
plt.rcParams.update({'font.family': 'DejaVu Sans', 'font.size': 10,
                     'axes.titlesize': 11, 'svg.fonttype': 'none'})


def axes(ax, title, xlim, ylim):
    ax.set(xlim=xlim, ylim=ylim, title=title, xlabel=r'Re$(s)$ ($s^{-1}$)',
           ylabel=r'Im$(s)$ ($s^{-1}$)')
    ax.axhline(0, color=GRAY, lw=.7)
    ax.axvline(0, color=GRAY, lw=.7)
    ax.grid(True, color='#d8dee4', lw=.5)
    ax.set_aspect('equal', adjustable='box')


def landmarks(ax, poles, zeros=()):
    ax.plot(np.real(poles), np.imag(poles), 'x', color='black', ms=8, mew=1.5, zorder=5)
    if len(zeros):
        ax.plot(np.real(zeros), np.imag(zeros), 'o', mfc='white', mec='black', ms=7, zorder=5)
    if sum(abs(p) < 1e-10 for p in poles) == 2:
        ax.annotate('double', (0, 0), xytext=(5, 7), textcoords='offset points', fontsize=8)


def arrow(ax, start, end, color=BLUE):
    ax.annotate('', xy=end, xytext=start,
                arrowprops=dict(arrowstyle='->', color=color, lw=1.5))


def mark(ax, roots, label=None, color=ORANGE):
    roots = np.asarray(roots)
    ax.plot(roots.real, roots.imag, 's', mfc='white', mec=color, mew=1.5, ms=7, zorder=6,
            label=label)
    if label:
        ax.legend(loc='best', fontsize=8, framealpha=.95)


def locus(ax, a, b, max_k=1000, extra=(), min_k=1e-6):
    gains = np.unique(np.r_[0, np.geomspace(min_k, max_k, 1600), extra])
    values = []
    prev = None
    orders = np.asarray(list(permutations(range(len(a)-1))))
    for k in gains:
        roots = np.roots(np.polyadd(a, k*np.asarray(b)))
        if prev is not None:
            costs = np.sum(abs(prev-roots[orders]), axis=1)
            roots = roots[orders[np.argmin(costs)]]
        values.append(roots)
        prev = roots
    values = np.asarray(values)
    for branch in values.T:
        ax.plot(branch.real, branch.imag, color=BLUE, lw=1.6)


def draw_round(number, stage, destination):
    count = 2 if number in (1, 3) else 3 if number == 2 else 1
    fig, aa = plt.subplots(count, 1, figsize=(5.3, 5.9), layout='constrained')
    aa = np.atleast_1d(aa)
    if number == 1:
        for ax, title in zip(aa, ['Proportional: gain alone', 'PD: a zero at -1']):
            axes(ax, title, (-4.2, 1.2), (-1.7, 1.7))
        if stage >= 1:
            landmarks(aa[0], [0, 0])
            aa[0].plot([0, 0], [-1.7, 1.7], color=BLUE)
            arrow(aa[0], (0, .3), (0, 1.3)); arrow(aa[0], (0, -.3), (0, -1.3))
        if stage >= 2:
            ax = aa[1]; landmarks(ax, [0, 0], [-1])
            ax.plot([-4.2, -1], [0, 0], color=BLUE, lw=2)
            arrow(ax, (0, 0), (0, .55)); arrow(ax, (0, 0), (0, -.55))
        if stage >= 3:
            ax = aa[1]; angle = np.linspace(0, 2*np.pi, 400)
            ax.plot(-1+np.cos(angle), np.sin(angle), color=BLUE, lw=1.7)
            mark(ax, [-2], 'Meeting: K = 4')
            arrow(ax, (-.4, .8), (-.8, .98)); arrow(ax, (-.4, -.8), (-.8, -.98))
            arrow(ax, (-2.4, 0), (-3.2, 0)); arrow(ax, (-1.9, 0), (-1.3, 0))
        if stage >= 4:
            mark(aa[1], [-.5+1j*np.sqrt(3)/2, -.5-1j*np.sqrt(3)/2], 'K = 1', color=PURPLE)
    elif number == 2:
        for ax, p in zip(aa, [12, 9, 4]):
            axes(ax, f'Lead controller: p = {p}', (-13, 1), (-3.4, 3.4))
            if stage >= 1:
                landmarks(ax, [0, 0, -p], [-1])
                ax.axvline((1-p)/2, color=GRAY, ls='--', lw=1)
                ax.plot([-p, -1], [0, 0], color=BLUE, lw=2)
                arrow(ax, (0, 0), (0, .8)); arrow(ax, (0, 0), (0, -.8))
            if stage >= {12: 2, 9: 3, 4: 4}[p]:
                locus(ax, [1, p, 0, 0], [1, 1], extra=[27, 39.47079, 43.77921])
                if p == 12:
                    roots = [(-15+np.sqrt(33))/4, (-15-np.sqrt(33))/4]
                    mark(ax, roots)
                    ax.text(-6.6, 2.4, 'K = 43.78', fontsize=8)
                    ax.text(-3.1, -2.8, 'K = 39.47', fontsize=8)
                    arrow(ax, (-3, 0), (-4, 0)); arrow(ax, (-9, 0), (-7.8, 0))
                if p == 9:
                    mark(ax, [-3]); ax.text(-6.5, 2.4, 'K = 27: triple root', fontsize=8)
                    for ang in [0, 120, -120]:
                        z = -3+1.2*np.exp(1j*np.deg2rad(ang))
                        arrow(ax, (-3, 0), (z.real, z.imag))
    elif number == 3:
        for ax, collocated in zip(aa, [True, False]):
            axes(ax, 'Collocated: upper flexible mode' if collocated else 'Noncollocated: upper flexible mode',
                 (-.6, .4), (5.85, 6.85))
            if stage >= 1:
                landmarks(ax, [-.1+6.6j], [-.1+6j] if collocated else [])
            if stage >= (3 if collocated else 2):
                angle = 141.48502 if collocated else -38.51498
                end = -.1+6.6j+.32*np.exp(1j*np.deg2rad(angle))
                arrow(ax, (-.1, 6.6), (end.real, end.imag))
            if stage >= 4:
                a = np.polymul([1, 12, 0, 0], [1, .2, 43.57])
                b = np.polymul([1, 1], [1, .2, 36.01]) if collocated else [1, 1]
                locus(ax, a, b, max_k=400, extra=[100, 200])
    elif number == 4:
        ax = aa[0]; axes(ax, 'Fourth-order locus: repeated-root events', (-4, 2), (-3, 3))
        if stage >= 1:
            landmarks(ax, [0, -2, -1+2j, -1-2j])
            for sign in [-1, 1]:
                x = np.linspace(-4, 2, 100); ax.plot(x, sign*(x+1), '--', color=GRAY, lw=.8)
            ax.plot([-2, 0], [0, 0], color=BLUE, lw=2)
            arrow(ax, (-1, 2), (-1, 1.6)); arrow(ax, (-1, -2), (-1, -1.6))
            arrow(ax, (-2, 0), (-1.5, 0)); arrow(ax, (0, 0), (-.5, 0))
        if stage >= 2:
            mark(ax, [-1, -1+1j*np.sqrt(3), -1-1j*np.sqrt(3)], 'K = 4')
        if stage >= 3:
            ax.plot([-1, -1], [-2, 2], color=BLUE, lw=1.7)
            mark(ax, [-1+1j*np.sqrt(1.5), -1-1j*np.sqrt(1.5)],
                 'K = 6.25: two double roots', color=PURPLE)
            for sign in [-1, 1]:
                ax.annotate('double', (-1, sign*np.sqrt(1.5)), xytext=(8, 3*sign),
                            textcoords='offset points', fontsize=8, color=PURPLE)
        if stage >= 4:
            x = np.linspace(-4, 2, 500)
            for sign in [-1, 1]:
                ax.plot(x, sign*np.sqrt(1.5+(x+1)**2), color=BLUE, lw=1.7)
                arrow(ax, (-1, sign*.4), (-1, sign*.85))
                arrow(ax, (-1, sign*np.sqrt(1.5)), (-.45, sign*np.sqrt(1.5)))
                arrow(ax, (-1, sign*np.sqrt(1.5)), (-1.55, sign*np.sqrt(1.5)))
    elif number == 5:
        ax = aa[0]; axes(ax, 'Motor: fixed real part after breakaway', (-4, 1), (-2.8, 2.8))
        if stage >= 1:
            landmarks(ax, [0, -1]); ax.plot([-1, 0], [0, 0], color=BLUE, lw=2)
            ax.axvline(-.5, color=BLUE, lw=1.7)
            arrow(ax, (-1, 0), (-.6, 0)); arrow(ax, (0, 0), (-.4, 0))
            arrow(ax, (-.5, .8), (-.5, 1.5)); arrow(ax, (-.5, -.8), (-.5, -1.5))
        if stage >= 2:
            slope = np.tan(np.arccos(.5911550338)); x = np.linspace(-4, 0, 200)
            ax.fill_between(x, slope*x, -slope*x, color='#d7e7f3', alpha=.4)
            ax.plot(x, slope*x, '--', color=GRAY); ax.plot(x, -slope*x, '--', color=GRAY)
            ax.axvline(-2.3, color=ORANGE, ls='--')
            ax.axvspan(-4, -2.3, color=ORANGE, alpha=.10)
            ax.text(-3.95, -2.6, 'Approximate settling region: left of -2.3', fontsize=8)
        if stage >= 3:
            mark(ax, [-.5+1j*np.sqrt(3)/2, -.5-1j*np.sqrt(3)/2], 'K = 1')
        if stage >= 4:
            ax.plot(-2, 2, '^', mfc='white', mec='#ac2637', ms=8)
            ax.annotate('Off locus', (-2, 2), xytext=(-3.4, 2.35), fontsize=9,
                        arrowprops=dict(arrowstyle='->', color='#ac2637'))
    elif number == 6:
        ax = aa[0]; axes(ax, 'Cubic: supplied locus and damping ray', (-6, 1), (-3.3, 3.3))
        locus(ax, [1, 6, 8, 0], [1], extra=[224/27, 40, 48])
        landmarks(ax, [0, -2, -4])
        x = np.linspace(-1.9, 0, 100)
        ax.plot(x, -np.sqrt(3)*x, '--', color=GRAY)
        ax.plot(x, np.sqrt(3)*x, '--', color=GRAY)
        if stage >= 1:
            mark(ax, [-2/3+2j*np.sqrt(3)/3, -2/3-2j*np.sqrt(3)/3], 'K = 224/27')
        if stage >= 2:
            mark(ax, [-14/3])
    fig.savefig(destination.with_suffix('.pdf'))
    fig.savefig(destination.with_suffix('.svg'))
    plt.close(fig)


def draw_response(number, destination):
    if number == 1:
        models = [([1, 1], [1, 1, 1]), ([1], [1, 1, 1])]
        labels = ['Complete PD', 'Same poles, no zero']; end = 12
    elif number == 5:
        models = [([1], [1, 1, 1]), ([5], [1, 1, 5])]
        labels = ['K = 1', 'K = 5']; end = 12
    else:
        models = [([224/27], [1, 6, 8, 224/27]), ([16/9], [1, 4/3, 16/9])]
        labels = ['Complete cubic', 'Pair approximation']; end = 10
    fig, ax = plt.subplots(figsize=(5.3, 5.9), layout='constrained')
    for model, label, color in zip(models, labels, [BLUE, ORANGE]):
        # All response models here have simple poles and unit DC gain.
        numerator, denominator = model
        poles = np.roots(denominator)
        residues = np.polyval(numerator, poles)/(poles*np.polyval(np.polyder(denominator), poles))
        t = np.linspace(0, end, 12001)
        response = 1+np.sum(residues[:, None]*np.exp(poles[:, None]*t), axis=0)
        assert np.max(abs(response.imag)) < 1e-10
        y = response.real
        ax.plot(t, y, label=label, color=color, lw=1.8)
    ax.axhspan(.99, 1.01, color=GRAY, alpha=.20, label='1% settling band')
    ax.set(xlabel='Time (s)', ylabel='Output for a unit step', xlim=(0, end),
           title='Observe the complete response')
    ax.grid(True, lw=.5); ax.legend(loc='lower right', fontsize=9)
    fig.savefig(destination.with_suffix('.pdf')); fig.savefig(destination.with_suffix('.svg'))
    plt.close(fig)


def build(folder):
    folder = Path(folder); folder.mkdir(exist_ok=True)
    for number in range(1, 7):
        for stage in range(5):
            draw_round(number, stage, folder/f'round-{number}-stage-{stage}')
    for number in [1, 5, 6]:
        draw_response(number, folder/f'round-{number}-response')
