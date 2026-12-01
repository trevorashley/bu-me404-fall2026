"""Verify the PS5 answer key and regenerate its figures.

Run from the repository root with the repository virtual environment
(NumPy, SymPy, Matplotlib):
    .venv/bin/python book/src/content/assignments/ps5/ps5-answers-check.py

Every closed-form result quoted in ps5-answers.md is rederived symbolically here.
The Problem 4 response metrics are recomputed independently of MATLAB: the
noise record is regenerated with NumPy's MT19937 generator, which reproduces
MATLAB's RandStream('mt19937ar','Seed',40405) draws, and the responses are
simulated by exact modal discretization with a piecewise-linear input, which is
what MATLAB's lsim(...,'foh') computes. (SciPy is deliberately not used.)
The student-facing MATLAB equivalent is ps5_answers.m, which uses ps5_servo.m.
"""

from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

OUT = Path(__file__).resolve().parent / "ps5-answers-figures"
OUT.mkdir(exist_ok=True)
INK, REF, GRID = "#1f2430", "#8a8f99", "#d9dce3"
COLORS = ["#2d6fb4", "#b4552d", "#3a8a4f", "#8a4fb4"]
s, K, beta, p, lam = sp.symbols("s K beta p lambda")


def axes_style(ax):
    ax.grid(True, color=GRID, lw=0.8)
    ax.set_axisbelow(True)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    ax.axhline(0, color=REF, lw=0.8, ls=":")
    ax.axvline(0, color=REF, lw=0.8, ls=":")
    ax.set_xlabel(r"Real part (s$^{-1}$)")
    ax.set_ylabel(r"Imaginary part (s$^{-1}$)")


def coeffs(expr):
    return [float(c) for c in sp.Poly(sp.expand(expr), s).all_coeffs()]


def locus(char_coeffs, grid):
    """Roots of char_coeffs(k) for each k in grid, sorted by continuity."""
    paths = [np.sort_complex(np.roots(char_coeffs(grid[0])))]
    for k in grid[1:]:
        r = list(np.roots(char_coeffs(k)))
        prev = paths[-1]
        ordered = []
        for q in prev:
            j = int(np.argmin([abs(q - x) for x in r]))
            ordered.append(r.pop(j))
        paths.append(np.array(ordered))
    return np.array(paths)


def draw_locus(ax, R, poles, zeros):
    for b in range(R.shape[1]):
        ax.plot(R[:, b].real, R[:, b].imag, color=INK, lw=1.2)
    ax.plot(np.real(poles), np.imag(poles), "x", color=INK, ms=9, mew=1.8, label="starts (poles of $L_0$)")
    if len(zeros):
        ax.plot(np.real(zeros), np.imag(zeros), "o", mfc="none", color=INK, ms=9, mew=1.5, label="finite endpoints (zeros of $L_0$)")


def routh(poly, var=s):
    c = sp.Poly(sp.expand(poly), var).all_coeffs()
    n = len(c)
    width = (n + 1) // 2
    rows = [list(c[0::2]), list(c[1::2])]
    for r in rows:
        r.extend([0] * (width - len(r)))
    for i in range(2, n):
        a, b = rows[i - 1], rows[i - 2]
        rows.append([sp.simplify((a[0] * b[j + 1] - b[0] * a[j + 1]) / a[0]) for j in range(width - 1)] + [0])
    return [r[0] for r in rows]


def deg(z):
    return float(sp.deg(sp.arg(z)))


# --------------------------------------------------------------------------- #
# Problem 1
# --------------------------------------------------------------------------- #
def problem1():
    P = sp.expand(s * (s + 2) + K * (s + 3))
    assert P == sp.expand(s**2 + (2 + K) * s + 3 * K)
    Ks = -s * (s + 2) / (s + 3)
    dK = sp.factor(sp.diff(Ks, s))
    assert sp.simplify(dK + (s**2 + 6 * s + 6) / (s + 3) ** 2) == 0
    cands = sp.solve(s**2 + 6 * s + 6, s)
    gains = [sp.nsimplify(sp.simplify(Ks.subs(s, c))) for c in cands]
    assert set(sp.simplify(g) for g in gains) == {4 - 2 * sp.sqrt(3), 4 + 2 * sp.sqrt(3)}
    assert sp.simplify(sp.quo(s * (s + 2), s + 3) - (s - 1)) == 0  # centroid sigma_a = 1
    st = -2 + sp.sqrt(2) * sp.I
    angs = [deg(st + 3), deg(st), deg(st + 2)]
    total = angs[0] - angs[1] - angs[2]
    Kst = sp.simplify(sp.Abs(st) * sp.Abs(st + 2) / sp.Abs(st + 3))
    assert sp.simplify(Kst - 2) == 0 and abs(total + 180) < 1e-9
    assert sp.expand(P.subs(K, 2)) == s**2 + 4 * s + 6
    # Points on the circle |s + 3| = sqrt(3): check the complex branch exactly
    th = sp.symbols("theta", real=True)
    sc = -3 + sp.sqrt(3) * sp.exp(sp.I * th)
    Kc = sp.simplify(-(sc * (sc + 2)) / (sc + 3))
    assert sp.simplify(sp.im(sp.expand_complex(Kc))) == 0
    print("Problem 1")
    print(f"  dK/ds = 0 at s = {[sp.N(c, 6) for c in cands]}, K = {[sp.N(g, 6) for g in gains]}")
    print(f"  trial point angles (zero at -3, pole 0, pole -2) = {[round(a, 3) for a in angs]}, sum = {total:.3f}, K = {Kst}")

    grid = np.concatenate([np.linspace(0, 0.53, 400), np.linspace(0.53, 0.54, 400), np.linspace(0.54, 7.4, 800),
                           np.linspace(7.4, 7.5, 400), np.linspace(7.5, 60, 600)])
    R = locus(lambda k: [1, 2 + k, 3 * k], grid)
    fig, ax = plt.subplots(figsize=(7, 4.6))
    draw_locus(ax, R, [0, -2], [-3])
    for x, k, lab in [(-3 + np.sqrt(3), 4 - 2 * np.sqrt(3), "breakaway"), (-3 - np.sqrt(3), 4 + 2 * np.sqrt(3), "break-in")]:
        ax.plot(x, 0, "D", color=COLORS[1], ms=7)
        ax.annotate(f"{lab}\n$s={x:.3f}$, $K={k:.3f}$", (x, 0), (x - 0.4, -1.45), fontsize=8.5,
                    arrowprops=dict(arrowstyle="-", color=REF))
    ax.plot([-2, -2], [np.sqrt(2), -np.sqrt(2)], "s", color=COLORS[0], ms=7, label=r"$K=2$: $s=-2\pm j\sqrt{2}$")
    for th0 in (np.radians(55), -np.radians(55)):  # increasing K moves away from the breakaway
        th1 = th0 + np.sign(th0) * np.radians(12)
        ax.annotate("", (-3 + np.sqrt(3) * np.cos(th1), np.sqrt(3) * np.sin(th1)),
                    (-3 + np.sqrt(3) * np.cos(th0), np.sqrt(3) * np.sin(th0)),
                    arrowprops=dict(arrowstyle="-|>", color=INK, lw=1.2))
    ax.annotate("", (-6.5, 0), (-5.6, 0), arrowprops=dict(arrowstyle="->", color=INK))
    ax.set_xlim(-7, 1)
    ax.set_ylim(-2, 2)
    ax.set_aspect("equal")
    axes_style(ax)
    ax.set_title(r"Problem 1: gain locus of $L_0=(s+3)/[s(s+2)]$, $K\geq0$")
    ax.legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT / "problem-1-locus.png", dpi=160)
    plt.close(fig)


# --------------------------------------------------------------------------- #
# Problem 2
# --------------------------------------------------------------------------- #
def problem2():
    P = sp.expand((s + 1) * (s**2 + 4 * s + 8) + K)
    assert P == s**3 + 5 * s**2 + 12 * s + 8 + K
    up = -2 + 2 * sp.I
    a_real, a_conj = deg(up + 1), deg(up - (-2 - 2 * sp.I))
    dep = 180 - a_real - a_conj
    dK = sp.diff(-(P - K), s)
    disc = sp.discriminant(sp.Poly(dK, s))
    assert disc < 0
    col = routh(P)
    Kmax = sp.solve(col[2], K)
    assert Kmax == [52]
    w = sp.sqrt(12)
    assert sp.expand(P.subs({K: 52, s: sp.I * w})) == 0
    y_asym = sp.Rational(5, 3) * sp.tan(sp.pi / 3)
    print("Problem 2")
    print(f"  angles to upper pole: from -1 = {a_real:.3f}, from lower pole = {a_conj:.3f}; departure = {dep:.3f} deg")
    print(f"  dK/ds discriminant = {disc}; Routh first column = {col}")
    print(f"  crossing K = 52 at w = {sp.N(w, 6)}; asymptote meets jw axis at {sp.N(y_asym, 6)}")

    grid = np.concatenate([np.linspace(0, 52, 1500), np.linspace(52, 400, 800)])
    R = locus(lambda k: [1, 5, 12, 8 + k], grid)
    fig, ax = plt.subplots(figsize=(7, 5))
    draw_locus(ax, R, [-1, -2 + 2j, -2 - 2j], [])
    xs = np.linspace(-5 / 3, 2.5, 10)
    for sg in (1, -1):
        ax.plot(xs, sg * np.sqrt(3) * (xs + 5 / 3), color=REF, ls="--", lw=0.9)
    ax.plot([0, 0], [np.sqrt(12), -np.sqrt(12)], "D", color=COLORS[1], ms=7,
            label=r"crossing $s=\pm j2\sqrt{3}=\pm j3.464$, $K=52$")
    ax.plot(-5 / 3, 0, "+", color=REF, ms=10, label=r"centroid $-5/3$; asymptotes $\pm60^\circ$, $180^\circ$")
    ax.set_xlim(-6, 3)
    ax.set_ylim(-6, 6)
    ax.set_aspect("equal")
    axes_style(ax)
    ax.set_title(r"Problem 2: gain locus of $1/[(s+1)(s^2+4s+8)]$, $K\geq0$")
    ax.legend(fontsize=8, loc="upper left")
    fig.tight_layout()
    fig.savefig(OUT / "problem-2-locus.png", dpi=160)
    plt.close(fig)


# --------------------------------------------------------------------------- #
# Problem 3
# --------------------------------------------------------------------------- #
def problem3():
    J = sp.symbols("J", positive=True)
    num = (J - beta) * s**2 + (2 - 2 * beta) * s + 4 - beta
    den = (s + 1) ** 2 * (J * s**2 + 2 * s + 4)
    print("Problem 3")
    for b in (sp.Rational(1, 2), 1, sp.Rational(6, 5), sp.Rational(3, 2)):
        z = sp.solve(num.subs({J: 1, beta: b}), s)
        print(f"  beta = {b}: plant zeros {[sp.nsimplify(x) for x in z]} = {[complex(sp.N(x, 6)) for x in z]}")
    P = sp.expand((den + 3 * num).subs(J, 1))
    q = s**2 + 2 * s + 4
    assert sp.expand(P - (q**2 - 3 * beta * (s + 1) ** 2)) == 0
    mu = sp.symbols("mu", positive=True)
    assert sp.expand((s**2 + (2 - mu) * s + 4 - mu) * (s**2 + (2 + mu) * s + 4 + mu) - (q**2 - mu**2 * (s + 1) ** 2)) == 0
    # departure: first-order root perturbation from s0 = -1 + j sqrt(3)
    s0 = -1 + sp.sqrt(3) * sp.I
    delta = sp.simplify(mu * (s0 + 1) / sp.diff(q, s).subs(s, s0))
    assert sp.simplify(delta - mu / 2) == 0
    # stability boundary: s-coefficient 2 - mu = 0
    bcrit = sp.Rational(4, 3)
    assert sp.expand((s**2 + (2 - mu) * s + 4 - mu).subs(mu, 2)) == s**2 + 2
    print(f"  departure perturbation = {delta}; boundary beta = {bcrit}, crossing w = sqrt(2)")
    rows = []
    for b in (0.5, 1.0, 1.2, 1.5):
        m = np.sqrt(3 * b)
        r1 = np.roots([1, 2 - m, 4 - m])
        r2 = np.roots([1, 2 + m, 4 + m])
        slow = r1[0]
        zeta = -slow.real / abs(slow)
        rows.append((b, r1[np.argmax(r1.imag)], r2[np.argmax(r2.imag)], zeta))
        allr = np.roots(coeffs(P.subs(beta, b)))
        assert np.allclose(np.sort_complex(allr), np.sort_complex(np.r_[r1, r2]))
        print(f"  beta = {b}: roots {r1[np.argmax(r1.imag)]:.4f}, {r2[np.argmax(r2.imag)]:.4f} (and conjugates); slow zeta = {zeta:.4f}")
    # (e) J = 0.25, beta = 0.5
    ze = sp.solve(num.subs({J: sp.Rational(1, 4), beta: sp.Rational(1, 2)}), s)
    pe = sp.factor(den.subs(J, sp.Rational(1, 4)))
    Pe = sp.expand(4 * (den + 3 * num).subs({J: sp.Rational(1, 4), beta: sp.Rational(1, 2)}))
    re = np.roots(coeffs(Pe))
    print(f"  (e) zeros {ze} = {[float(x) for x in ze]}; plant denominator {pe}")
    print(f"  (e) 4*P = {Pe}; roots = {np.sort_complex(re)}")
    for r in re:
        if r.imag > 0:
            print(f"      pair {r:.4f}: zeta = {-r.real / abs(r):.4f}, wn = {abs(r):.4f}")

    # figure: geometry locus of L0beta = -3(s+1)^2/(s^2+2s+4)^2
    grid = np.concatenate([np.linspace(0, 4, 2000), np.linspace(4, 400, 1500)])
    R = locus(lambda b: coeffs(P.subs(beta, b)), grid)
    fig, ax = plt.subplots(figsize=(9.5, 5))
    for bnd in range(4):
        ax.plot(R[:, bnd].real, R[:, bnd].imag, color=INK, lw=1.0)
    phys = (grid >= 0.5) & (grid <= 1.5)
    for bnd in range(4):
        ax.plot(R[phys, bnd].real, R[phys, bnd].imag, color="#f0b429", lw=5, alpha=0.6,
                label=r"physical interval $0.5\leq\beta\leq1.5$" if bnd == 0 else None, zorder=1)
    ax.plot([-1, -1], [np.sqrt(3), -np.sqrt(3)], "x", color=INK, ms=10, mew=2, label=r"double starts $-1\pm j\sqrt{3}$ ($\beta=0$)")
    ax.plot(-1, 0, "o", mfc="none", color=INK, ms=10, mew=1.5, label=r"double endpoint $-1$")
    marks = ["o", "s", "^", "v"]
    for (b, a1, a2, _), mk, c in zip(rows, marks, COLORS):
        pts = np.array([a1, a1.conjugate(), a2, a2.conjugate()])
        ax.plot(pts.real, pts.imag, mk, color=c, ms=7, label=fr"$\beta={b:g}$")
    ax.plot([0, 0], [np.sqrt(2), -np.sqrt(2)], "D", color="k", ms=6, mfc="w",
            label=r"crossing $\pm j\sqrt{2}$ at $\beta=4/3$")
    ax.set_xlim(-4, 2)
    ax.set_ylim(-2.4, 2.4)
    ax.set_aspect("equal")
    axes_style(ax)
    ax.set_title(r"Problem 3: geometry locus in $\beta$ ($D_c=3$, $J=1$), $1+\beta L_{0,\beta}=0$")
    ax.legend(fontsize=8, loc="center left", bbox_to_anchor=(1.02, 0.5))
    fig.tight_layout()
    fig.savefig(OUT / "problem-3-locus.png", dpi=160)
    plt.close(fig)


# --------------------------------------------------------------------------- #
# Problem 4
# --------------------------------------------------------------------------- #
def noise_record():
    """Reproduce the ps5_servo.m noise fixture (MT19937 seed 40405)."""
    t = np.arange(60001) / 1000
    phase = 2 * np.pi * np.random.RandomState(40405).random_sample(128)
    omega = 2 * np.pi * np.arange(128, 637, 4) / 40
    amp = 0.02 * np.sqrt(2 / 128)
    n = np.zeros_like(t)
    for w, ph in zip(omega, phase):
        n += amp * np.cos(w * t + ph)
    return t, n


def lsim_foh(num, den, u, h):
    """Exact response of num/den (strictly proper or proper, distinct poles) to a
    piecewise-linear input sampled at spacing h, from rest."""
    num = np.asarray(num, float) / den[0]
    den = np.asarray(den, float) / den[0]
    D = 0.0
    if len(num) == len(den):
        D = num[0]
        num = np.polysub(num, D * den)[1:]
    poles = np.roots(den)
    dden = np.polyder(den)
    res = np.polyval(num, poles) / np.polyval(dden, poles)
    y = D * u.astype(complex)
    for pk, rk in zip(poles, res):
        E = np.exp(pk * h)
        b1 = (E - 1 - pk * h) / (pk**2 * h)
        b0 = (E - 1) / pk - b1
        z = np.empty(len(u), complex)
        z[0] = 0
        zk = 0j
        for k in range(len(u) - 1):
            zk = E * zk + b0 * u[k] + b1 * u[k + 1]
            z[k + 1] = zk
        y += rk * z
    return y.real


def servo(lmb, pf, t, n):
    if np.isinf(pf):
        num = lmb * np.array([5, 8, 4.0])
        den = np.array([1, 1 + 5 * lmb, 8 * lmb, 4 * lmb])
    else:
        num = lmb * pf * np.array([5, 8, 4.0])
        den = np.array([1, 1 + pf, (1 + 5 * lmb) * pf, 8 * lmb * pf, 4 * pf * lmb])
    h = t[1] - t[0]
    ys = lsim_foh(num, den, np.ones_like(t), h)
    yn = lsim_foh(num, den, n, h)
    y = ys - yn
    keep = (t >= 20) & (t < 60)
    yf = 1.0
    out = np.abs(ys - yf) > 0.01
    ts = t[np.max(np.nonzero(out)[0]) + 1]
    return dict(t=t, ys=ys, y=y, keep=keep, poles=np.roots(den), Mp=100 * (ys.max() - 1), ts=ts,
                std=np.std((1 - y)[keep], ddof=1), tail=np.max(np.abs(1 - ys[keep])))


def problem4():
    print("Problem 4")
    a = s**2 * (s + 1)
    b = 5 * s**2 + 8 * s + 4
    Pl = sp.expand(a + lam * b)
    assert sp.expand(Pl - (s**3 + (1 + 5 * lam) * s**2 + 8 * lam * s + 4 * lam)) == 0
    col = routh(Pl)
    print(f"  (a) Routh column: {[sp.factor(c) for c in col]}")
    assert sp.simplify(col[2] - lam * (40 * lam + 4) / (5 * lam + 1)) == 0
    zl = sp.solve(b, s)
    print(f"  (a) zeros {zl}; centroid {sp.simplify((0 + 0 - 1) - sum(zl))}")
    assert sp.simplify(sp.quo(a, b / 5) - (s - sp.Rational(3, 5))) == 0
    # departure from double origin
    z1 = zl[0]
    angz = deg(0 - zl[0]) + deg(0 - zl[1])
    print(f"  (a) zero angles at origin sum = {angz:.3f}; pole -1 angle = 0 -> 2theta = 180 (mod 360) -> theta = +/-90")
    # arrival at upper zero (optional)
    zu = [z for z in zl if sp.im(z) > 0][0]
    arr = 180 + 2 * deg(zu) + deg(zu + 1) - deg(zu - sp.conjugate(zu))
    print(f"  (a) arrival angle at {zu}: {((arr + 180) % 360) - 180:.3f} deg")

    # (c) filter locus
    Pp = sp.expand(sp.numer(sp.together(1 + lam * b / s * p / (s + p) / (s * (s + 1)))))
    assert sp.expand(Pp - (s**3 * (s + 1) + p * (a + lam * b))) == 0
    P1 = sp.expand(Pp.subs(lam, 1))
    assert P1 == sp.expand(s**4 + (1 + p) * s**3 + 6 * p * s**2 + 8 * p * s + 4 * p)
    col = routh(P1)
    print(f"  (c) Routh column (lambda=1): {[sp.factor(c) for c in col]}")
    pc = sp.solve(11 * p**2 - 6 * p - 1, p)
    assert sp.simplify(sp.factor(col[3]) - 4 * (11 * p**2 - 6 * p - 1) / (6 * p - 2)) == 0
    pcrit = max(pc, key=lambda v: float(v))
    w2 = sp.simplify(8 * pcrit / (1 + pcrit))
    assert sp.simplify(w2 - 4 * (1 + pcrit) / (6 * pcrit - 2)) == 0
    assert sp.simplify(sp.expand(P1.subs({p: pcrit, s: sp.I * sp.sqrt(w2)}))) == 0
    print(f"  (c) p_crit = {sp.nsimplify(pcrit)} = {float(pcrit):.6f}; w^2 = {sp.nsimplify(sp.radsimp(w2))} -> w = {float(sp.sqrt(w2)):.6f}")
    zp = np.roots([1, 6, 8, 4])
    print(f"  (d) zeros of L0p = {zp}; centroid = {(-1) - zp.sum().real:.6f}")
    angz = sum(np.degrees(np.angle(0 - z)) for z in zp)
    print(f"  (d) sum of zero angles at origin = {angz:.3e} -> 3theta = 180 mod 360")
    for sb, pb in [(-0.773802, 0.111628), (-9.063428, 18.751541)]:
        val = float(P1.subs({s: sb, p: pb}))
        dval = float(sp.diff(P1, s).subs({s: sb, p: pb}))
        assert abs(val) < 1e-3 and abs(dval) < 1e-2
    # branch identification
    for pv in (0.05, 0.111628, 0.3, float(pcrit), 1, 3, 8, 12, 18.751541, 20, 100):
        print(f"      p = {pv:9.5f}: roots {np.round(np.sort_complex(np.roots(coeffs(P1.subs(p, pv)))), 4)}")

    t, n = noise_record()
    print("  (b) unfiltered gain comparison (independent Python simulation)")
    gains = {}
    for lv in (0.25, 0.5, 1.0):
        r = servo(lv, np.inf, t, n)
        gains[lv] = r
        print(f"      lambda={lv}: poles {np.round(r['poles'], 4)}, Mp={r['Mp']:.3f}%, ts={r['ts']:.3f}, std={r['std']:.7f}")
    print("  (e) filter comparison at lambda = 1")
    filt = {}
    for pv in (np.inf, 8, 12, 20):
        r = servo(1.0, pv, t, n)
        filt[pv] = r
        zs = [f"{-x.real / abs(x):.3f}" for x in r["poles"] if x.imag > 1e-9]
        print(f"      p={pv}: poles {np.round(r['poles'], 4)} zetas {zs}, Mp={r['Mp']:.3f}%, ts={r['ts']:.3f}, std={r['std']:.7f}, tail={r['tail']:.2e}")

    # ---- figures ----
    # gain locus
    grid = np.concatenate([np.linspace(0, 2, 3000), np.linspace(2, 60, 1500)])
    R = locus(lambda l: [1, 1 + 5 * l, 8 * l, 4 * l], grid)
    fig, ax = plt.subplots(figsize=(7.2, 4.8))
    draw_locus(ax, R, [0, 0, -1], np.roots([5, 8, 4]))
    for (lv, r), mk, c in zip(gains.items(), ["o", "s", "^"], COLORS):
        ax.plot(r["poles"].real, r["poles"].imag, mk, color=c, ms=7, label=fr"$\lambda={lv:g}$")
    ax.set_xlim(-6, 1)
    ax.set_ylim(-1.6, 1.6)
    axes_style(ax)
    ax.set_title(r"Problem 4(a,b): gain locus, $L_{0,\lambda}=(5s^2+8s+4)/[s^2(s+1)]$")
    ax.legend(fontsize=8, loc="lower left")
    fig.tight_layout()
    fig.savefig(OUT / "problem-4-gain-locus.png", dpi=160)
    plt.close(fig)

    fig, ax = plt.subplots(figsize=(7, 3.8))
    for (lv, r), c in zip(gains.items(), COLORS):
        ax.plot(t, r["ys"], color=c, lw=1.4, label=fr"$\lambda={lv:g}$: {r['Mp']:.1f}%, $t_s$={r['ts']:.2f} s")
    for v, ls in [(1, ":"), (0.99, "--"), (1.01, "--")]:
        ax.axhline(v, color=REF, ls=ls, lw=0.8)
    ax.set_xlim(0, 12)
    ax.grid(True, color=GRID)
    ax.set_xlabel("Time (s)")
    ax.set_ylabel("Noise-free true output")
    ax.set_title("Problem 4(b): unfiltered step responses (dashed: 1% band)")
    ax.legend(fontsize=8.5)
    fig.tight_layout()
    fig.savefig(OUT / "problem-4-gain-steps.png", dpi=160)
    plt.close(fig)

    # filter locus, full and zoomed
    grid = np.unique(np.concatenate([np.logspace(-5, 0, 3000), np.linspace(1, 30, 3000), np.logspace(np.log10(30), 3, 800)]))
    R = locus(lambda pv: coeffs(P1.subs(p, pv)), grid)
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    for ax, (xl, yl) in zip(axs, [((-22, 3), (-8, 8)), ((-1.5, 0.5), (-2.5, 2.5))]):
        draw_locus(ax, R, [0, 0, 0, -1], zp)
        ax.plot(-0.773802, 0, "D", color=COLORS[1], ms=6, label=r"breakaway $-0.774$, $p=0.112$")
        ax.plot(-9.063428, 0, "D", color=COLORS[2], ms=6, label=r"break-in $-9.063$, $p=18.75$")
        wc = float(sp.sqrt(w2))
        ax.plot([0, 0], [wc, -wc], "s", color=COLORS[3], ms=6, label=fr"crossing $\pm j{wc:.3f}$, $p={float(pcrit):.4f}$")
        for pv, mk in [(8, "^"), (12, "v"), (20, "P")]:
            ax.plot(filt[pv]["poles"].real, filt[pv]["poles"].imag, mk, color=REF, ms=6, label=fr"$p={pv}$")
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
        axes_style(ax)
    axs[0].set_title(r"Problem 4(d): filter locus in $p$ ($\lambda=1$), full view")
    axs[1].set_title("Zoomed view")
    axs[1].legend(fontsize=7.5, loc="lower left")
    fig.tight_layout()
    fig.savefig(OUT / "problem-4-filter-locus.png", dpi=160)
    plt.close(fig)

    labels = {np.inf: "Unfiltered", 8: "p = 8", 12: "p = 12", 20: "p = 20"}
    fig, axs = plt.subplots(2, 1, figsize=(7.5, 6.4))
    for (pv, r), c in zip(filt.items(), COLORS):
        axs[0].plot(t, r["ys"], color=c, lw=1.3, label=f"{labels[pv]}: {r['Mp']:.1f}%, $t_s$={r['ts']:.2f} s")
        axs[1].plot(t[r["keep"]], r["y"][r["keep"]], color=c, lw=0.6, label=f"{labels[pv]}: std {r['std']:.5f}")
    for v, ls in [(1, ":"), (0.99, "--"), (1.01, "--")]:
        axs[0].axhline(v, color=REF, ls=ls, lw=0.8)
    axs[0].set_xlim(0, 8)
    axs[0].set_ylabel("Noise-free true output")
    axs[0].set_title(r"Problem 4(e): $\lambda=1$, noise-free steps (dashed: 1% band)")
    axs[1].set_xlim(20, 30)
    axs[1].set_ylabel("True noisy output")
    axs[1].set_title(r"Retained interval $20\leq t<60$ s (first 10 s of it shown)")
    for ax in axs:
        ax.grid(True, color=GRID)
        ax.set_xlabel("Time (s)")
        ax.legend(fontsize=8, loc="upper right")
    fig.tight_layout()
    fig.savefig(OUT / "problem-4-filter-comparison.png", dpi=160)
    plt.close(fig)


if __name__ == "__main__":
    problem1()
    problem2()
    problem3()
    problem4()
