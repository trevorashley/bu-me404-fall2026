"""Generate all figures for the Final Exam Study Guide and its Solutions.

Run with the repository virtual environment:
    .venv/bin/python book/src/content/assignments/final-study-guide/final-study-guide-answers-make-figures.py
"""

from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FixedLocator, FormatStrFormatter, NullFormatter, MultipleLocator
import numpy as np

HERE = Path(__file__).resolve().parent
FIG = HERE / "figures"  # problem figures, published with the study guide
FIG.mkdir(exist_ok=True)
ANS_FIG = HERE / "final-study-guide-answers-figures"  # solution figures, stripped while Solutions are unlisted
ANS_FIG.mkdir(exist_ok=True)
SOLUTION_FIGURES = {"sg4c-rlocus.svg", "sg5a-rlocus.svg", "sg6a-rlocus.svg", "sg8a-bode.svg", "sg9a-nyquist.svg"}

INK = "#172b39"
BLUE = "#165f83"
GRAY = "#65747e"
RED = "#a63a33"
GREEN = "#2b6e4e"
AMBER = "#b36b00"

plt.rcParams.update({
    "font.size": 10,
    "axes.labelcolor": INK,
    "axes.edgecolor": GRAY,
    "axes.spines.top": False,
    "axes.spines.right": False,
    "svg.fonttype": "none",
    "svg.hashsalt": "me404-final-sg",
    "pdf.fonttype": 42,
    "savefig.facecolor": "white",
})


def apply_grid(ax):
    ax.set_axisbelow(True)
    ax.grid(True, which="major", color="#b8c3ca", lw=0.7)
    ax.grid(True, which="minor", color="#e3e8eb", lw=0.45)


def save_svg(fig, name):
    fig.savefig((ANS_FIG if name in SOLUTION_FIGURES else FIG) / name, metadata={"Date": None})
    plt.close(fig)


# 1. SG #8(b): Low-frequency Bode magnitude asymptotes
def make_sg8_lowfreq():
    fig, ax = plt.subplots(figsize=(6.8, 2.8), layout="constrained")
    w = np.geomspace(0.01, 0.2, 200)
    # A: Type 0, Kp = 4 -> 12 dB (0 dB/dec)
    # B: Type 1, Kv = 1 -> 20 dB at w=0.1 (-20 dB/dec)
    # C: Type 2, Ka = 1 -> 40 dB at w=0.1 (-40 dB/dec)
    traces = [
        ("A", 12.0 * np.ones_like(w), "-", BLUE),
        ("B", 20.0 * np.log10(1.0 / w), "--", RED),
        ("C", 20.0 * np.log10(1.0 / w**2), "-.", GREEN),
    ]
    for label, y, ls, col in traces:
        ax.semilogx(w, y, ls, color=col, lw=2.1)
        y_at_01 = np.interp(0.1, w, y)
        ax.plot(0.1, y_at_01, "o", color=col, ms=4.5)
        ax.annotate(
            label,
            (0.1, y_at_01),
            (8, 3 if label != "B" else 5),
            textcoords="offset points",
            weight="bold",
            color=col,
            bbox=dict(facecolor="white", edgecolor="none", pad=0.6),
        )
    ax.set(
        xlim=(0.01, 0.2),
        ylim=(0, 86),
        xlabel=r"Frequency $\omega$ (rad/s)",
        ylabel="Magnitude (dB)",
    )
    ax.xaxis.set_major_locator(FixedLocator([0.01, 0.02, 0.05, 0.1, 0.2]))
    ax.xaxis.set_major_formatter(FormatStrFormatter("%g"))
    ax.xaxis.set_minor_formatter(NullFormatter())
    ax.set_yticks([0, 12, 20, 40, 60, 80])
    apply_grid(ax)
    save_svg(fig, "sg8-lowfreq.svg")


# 2. SG #9(b): Conditional-stability Nyquist plot with inset zoom
# G(s) = 9 / ((s-1)(s+3)(s+6)), G(0) = -0.5, G(j3) = -0.1, P = 1
def make_sg9_nyquist():
    fig, (ax, axz) = plt.subplots(1, 2, figsize=(8.2, 3.6), layout="constrained")
    w_pos = np.r_[0.0, np.geomspace(1e-3, 1e3, 4000)]

    def G(omega):
        s = 1j * omega
        return 9.0 / ((s - 1.0) * (s + 3.0) * (s + 6.0))

    zp = G(w_pos)
    zn = np.conj(zp[::-1])

    for a, title, xlim, ylim in [
        (ax, "Full Nyquist plot of $G(j\\omega)$", (-0.62, 0.12), (-0.34, 0.34)),
        (axz, "Zoom near origin and crossing $-1/10$", (-0.16, 0.04), (-0.08, 0.08)),
    ]:
        a.plot(zp.real, zp.imag, "-", color=BLUE, lw=2.0, label=r"$\omega > 0$")
        a.plot(zn.real, zn.imag, "--", color=GRAY, lw=1.6, label=r"$\omega < 0$")
        a.axhline(0, color=INK, lw=0.8)
        a.axvline(0, color=INK, lw=0.8)
        a.set(xlim=xlim, ylim=ylim, aspect="equal", xlabel="Real", ylabel="Imaginary")
        a.set_title(title, fontsize=10.5)
        apply_grid(a)
    axz.xaxis.set_major_locator(MultipleLocator(0.05))
    # Arrows on full plot (increasing omega: -inf -> 0 -> +inf)
    for omega0, omega1, col in [(0.7, 0.85, BLUE), (-0.85, -0.7, GRAY)]:
        z0, z1 = G(omega0), G(omega1)
        ax.annotate(
            "",
            xy=(z1.real, z1.imag),
            xytext=(z0.real, z0.imag),
            arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6, mutation_scale=13),
        )
    # Arrows on zoom plot around the inner crossing (w > 3 -> Re < 0, Im > 0 for w > 3!)
    for omega0, omega1, col in [(2.1, 2.35, BLUE), (4.2, 4.7, BLUE), (-4.7, -4.2, GRAY), (-2.35, -2.1, GRAY)]:
        z0, z1 = G(omega0), G(omega1)
        axz.annotate(
            "",
            xy=(z1.real, z1.imag),
            xytext=(z0.real, z0.imag),
            arrowprops=dict(arrowstyle="-|>", color=col, lw=1.4, mutation_scale=11),
        )

    # Landmark dots and labels
    ax.plot(-0.5, 0, "o", color=RED, ms=5.5, zorder=5)
    ax.annotate(r"$-\frac{1}{2}\;(\omega=0)$", (-0.5, 0), (-12, -22),
                textcoords="offset points", color=RED, fontsize=9,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    ax.plot(-0.1, 0, "o", color=RED, ms=4.5, zorder=5)
    ax.annotate(r"$-\frac{1}{10}$", (-0.1, 0), (-18, 12),
                textcoords="offset points", color=RED, fontsize=9,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4))
    ax.legend(loc="upper left", fontsize=8.5, frameon=True)

    axz.plot(-0.1, 0, "o", color=RED, ms=5.5, zorder=5)
    axz.annotate(r"$-\frac{1}{10}\;(\omega=3)$", (-0.1, 0), (-40, -24),
                 textcoords="offset points", color=RED, fontsize=9,
                 arrowprops=dict(arrowstyle="-", color=RED, lw=0.8),
                 bbox=dict(facecolor="white", edgecolor="none", pad=0.5))
    axz.plot(0, 0, "o", color=INK, ms=3.5, zorder=5)
    save_svg(fig, "sg9-nyquist.svg")


# 3. SG #10(b): Bode plot of G(s) = 10 / (s (1 + s/10)^2)
def make_sg10_bode():
    fig, (mag, phase) = plt.subplots(2, 1, figsize=(7.0, 4.6), sharex=True, layout="constrained")
    w = np.geomspace(0.1, 100.0, 1200)
    G = 10.0 / (1j * w * (1.0 + 1j * w / 10.0) ** 2)
    m_dB = 20.0 * np.log10(np.abs(G))
    ph_deg = -90.0 - 2.0 * np.degrees(np.arctan(w / 10.0))

    mag.semilogx(w, m_dB, color=BLUE, lw=2.1)
    phase.semilogx(w, ph_deg, color=BLUE, lw=2.1)

    mag.axhline(0, color=INK, lw=1.0, ls="--")
    phase.axhline(-180, color=INK, lw=1.0, ls="--")

    mag.set(ylabel="Magnitude (dB)", ylim=(-42, 44))
    mag.yaxis.set_major_locator(MultipleLocator(10))
    mag.yaxis.set_minor_locator(MultipleLocator(2))

    phase.set(
        ylabel="Phase (deg)",
        xlabel=r"Frequency $\omega$ (rad/s)",
        xlim=(0.1, 100.0),
        ylim=(-275, -80),
        yticks=[-270, -240, -210, -180, -150, -120, -90],
    )
    phase.yaxis.set_minor_locator(MultipleLocator(15))
    phase.xaxis.set_major_locator(FixedLocator([0.1, 0.2, 0.4, 0.7, 1, 2, 4, 7, 10, 20, 40, 100]))
    phase.xaxis.set_major_formatter(FormatStrFormatter("%g"))
    phase.xaxis.set_minor_formatter(NullFormatter())
    apply_grid(mag)
    apply_grid(phase)
    save_svg(fig, "sg10-bode.svg")


# 4. Solution figure: SG #4(c) parameter locus 1 + KD * s / (s^2 + 2s + 4) = 0
def make_sg4c_rlocus():
    fig, ax = plt.subplots(figsize=(5.6, 4.0), layout="constrained")
    K_vals = np.r_[np.linspace(0, 1.999, 400), np.geomspace(2.001, 200, 400)]
    roots = np.array([np.roots([1, 2 + k, 4]) for k in K_vals])
    for col in range(2):
        ax.plot(roots[:, col].real, roots[:, col].imag, color=BLUE, lw=2.0)
    # Circle guide + real axis
    ax.plot([-1, -1], [np.sqrt(3), -np.sqrt(3)], "x", color=INK, ms=9, mew=2.0, label="Auxiliary poles ($K_D=0$)")
    ax.plot(0, 0, "o", mfc="white", mec=INK, ms=8.5, mew=1.8, label="Auxiliary zero ($K_D\\to\\infty$)")
    ax.plot(-2, 0, "s", color=RED, ms=6.5, zorder=5, label="Break-in $s=-2$ ($K_D=2$)")
    # Arrows
    for ang_deg in [145, -145]:
        th = np.radians(ang_deg)
        dth = np.radians(8 if ang_deg > 0 else -8)
        ax.annotate(
            "",
            xy=(2 * np.cos(th + dth), 2 * np.sin(th + dth)),
            xytext=(2 * np.cos(th), 2 * np.sin(th)),
            arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=12),
        )
    ax.annotate("", xy=(-0.8, 0), xytext=(-1.4, 0),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=12))
    ax.annotate("", xy=(-4.5, 0), xytext=(-3.5, 0),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.6, mutation_scale=12))
    ax.axhline(0, color=INK, lw=0.8)
    ax.axvline(0, color=INK, lw=0.8)
    ax.set(xlim=(-5.5, 1.0), ylim=(-2.6, 2.6), aspect="equal", xlabel="Real ($\\mathrm{s}^{-1}$)", ylabel="Imaginary ($\\mathrm{s}^{-1}$)")
    ax.set_title(r"SG #4(c): Parameter locus $1 + K_D\,\dfrac{s}{s^2+2s+4} = 0$", fontsize=10.5)
    apply_grid(ax)
    ax.legend(loc="upper left", fontsize=8)
    save_svg(fig, "sg4c-rlocus.svg")


# 5. Solution figure: SG #5(a) full 5-rule root locus L0 = 1 / (s(s^2+4s+8))
def make_sg5a_rlocus():
    fig, ax = plt.subplots(figsize=(6.0, 4.6), layout="constrained")
    K_vals = np.r_[0.0, np.geomspace(1e-3, 120.0, 1200)]
    branches = np.zeros((len(K_vals), 3), dtype=complex)
    prev = np.array([0.0 + 0j, -2.0 + 2j, -2.0 - 2j])
    for i, k in enumerate(K_vals):
        r = np.roots([1, 4, 8, k])
        # Match to previous for smooth lines
        used = []
        ordered = np.zeros(3, dtype=complex)
        for j in range(3):
            dists = [abs(r[m] - prev[j]) if m not in used else 1e9 for m in range(3)]
            best = int(np.argmin(dists))
            used.append(best)
            ordered[j] = r[best]
        branches[i] = ordered
        prev = ordered

    for j in range(3):
        ax.plot(branches[:, j].real, branches[:, j].imag, color=BLUE, lw=2.1)

    # Asymptotes from sigma_a = -4/3
    sa = -4.0 / 3.0
    for deg in [60, -60, 180]:
        rad = np.radians(deg)
        L = 6.5
        ax.plot([sa, sa + L * np.cos(rad)], [0, L * np.sin(rad)], "--", color=GRAY, lw=1.2)
    ax.plot(sa, 0, "^", color=GRAY, ms=6.5, label=r"Centroid $\sigma_a = -4/3$")

    # Poles & crossings
    ax.plot([0, -2, -2], [0, 2, -2], "x", color=INK, ms=9, mew=2.0, label="Open-loop poles")
    ax.plot([0, 0], [2 * np.sqrt(2), -2 * np.sqrt(2)], "s", color=RED, ms=6.5, zorder=5,
            label=r"Crossing $\pm j2\sqrt{2}$ ($K_u=32$)")
    ax.plot(-4, 0, "D", color=RED, mfc="white", mew=1.6, ms=6.0, zorder=5,
            label=r"Third pole $-4$ at $K_u=32$")

    # Departure tangent arrow at -2+2j (-45 deg)
    ax.annotate("", xy=(-1.2, 1.2), xytext=(-2.0, 2.0),
                arrowprops=dict(arrowstyle="-|>", color=AMBER, lw=1.6, mutation_scale=12))
    ax.annotate(r"$\phi_{\mathrm{dep}} = -45^\circ$", (-1.6, 1.5), (10, -8),
                textcoords="offset points", color=AMBER, fontsize=8.5,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4))

    # Branch direction arrowheads: zero shrink keeps short segments from reversing the head.
    for K_arrow in [6.0, 20.0]:
        idx = int(np.searchsorted(K_vals, K_arrow))
        for j in [1, 2]:
            z0, z1 = branches[idx, j], branches[idx + 15, j]
            ax.annotate("", xy=(z1.real, z1.imag), xytext=(z0.real, z0.imag),
                        arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5, mutation_scale=11,
                                        shrinkA=0, shrinkB=0))
    ax.annotate("", xy=(-3.2, 0), xytext=(-2.0, 0),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5, mutation_scale=11))

    ax.axhline(0, color=INK, lw=0.8)
    ax.axvline(0, color=INK, lw=0.8)
    ax.set(xlim=(-5.5, 2.5), ylim=(-4.2, 4.2), aspect="equal", xlabel="Real ($\\mathrm{s}^{-1}$)", ylabel="Imaginary ($\\mathrm{s}^{-1}$)")
    ax.set_title(r"SG #5(a): Root locus of $L_0(s) = \frac{1}{s(s^2+4s+8)}$", fontsize=10.5)
    apply_grid(ax)
    ax.legend(loc="upper left", fontsize=8)
    save_svg(fig, "sg5a-rlocus.svg")


# 6. Solution figure: SG #6(a) breakaway/break-in L0 = (s+3)/(s+1)^2
def make_sg6a_rlocus():
    fig, ax = plt.subplots(figsize=(6.0, 3.8), layout="constrained")
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(-3 + 2 * np.cos(th), 2 * np.sin(th), color=BLUE, lw=2.1)
    ax.plot([-9.0, -3.0], [0, 0], color=BLUE, lw=2.1)
    ax.plot([-1, -1], [0, 0], "x", color=INK, ms=9.5, mew=2.1, label="Double pole at $-1$")
    ax.plot(-3, 0, "o", mfc="white", mec=INK, ms=8.5, mew=1.8, label="Zero at $-3$")
    ax.plot(-5, 0, "s", color=RED, ms=6.5, zorder=5, label="Break-in at $-5$ ($K=8$)")
    for ang_deg in [45, -45, 135, -135]:
        t0 = np.radians(ang_deg)
        dt = np.radians(10 if ang_deg > 0 else -10)
        ax.annotate("", xy=(-3 + 2 * np.cos(t0 + dt), 2 * np.sin(t0 + dt)),
                    xytext=(-3 + 2 * np.cos(t0), 2 * np.sin(t0)),
                    arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5, mutation_scale=11))
    ax.annotate("", xy=(-3.6, 0), xytext=(-4.4, 0),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5, mutation_scale=11))
    ax.annotate("", xy=(-7.5, 0), xytext=(-6.3, 0),
                arrowprops=dict(arrowstyle="-|>", color=BLUE, lw=1.5, mutation_scale=11))
    ax.axhline(0, color=INK, lw=0.8)
    ax.axvline(0, color=INK, lw=0.8)
    ax.set(xlim=(-8.5, 1.0), ylim=(-2.8, 2.8), aspect="equal", xlabel="Real ($\\mathrm{s}^{-1}$)", ylabel="Imaginary ($\\mathrm{s}^{-1}$)")
    ax.set_title(r"SG #6(a): Root locus of $L_0(s) = \frac{s+3}{(s+1)^2}$", fontsize=10.5)
    apply_grid(ax)
    ax.legend(loc="upper left", fontsize=8)
    save_svg(fig, "sg6a-rlocus.svg")


# 7. Solution figure: SG #8(a) Bode plot of L(s) = 10(1+s/10)/(s(1+s)(1+s/100))
def make_sg8a_bode():
    fig, (mag, phase) = plt.subplots(2, 1, figsize=(6.8, 4.2), sharex=True, layout="constrained")
    w = np.geomspace(0.01, 1000.0, 1200)
    j = 1j * w
    L = 10.0 * (1.0 + j / 10.0) / (j * (1.0 + j) * (1.0 + j / 100.0))
    m_exact = 20.0 * np.log10(np.abs(L))
    p_exact = -90.0 - np.degrees(np.arctan(w)) + np.degrees(np.arctan(w / 10.0)) - np.degrees(np.arctan(w / 100.0))

    # Straight-line asymptotes
    m_asym = 20.0 - 20.0 * np.log10(w) - 20.0 * np.maximum(np.log10(w / 1.0), 0.0) \
        + 20.0 * np.maximum(np.log10(w / 10.0), 0.0) - 20.0 * np.maximum(np.log10(w / 100.0), 0.0)
    p_corner = lambda c: 45.0 * np.clip(1.0 + np.log10(w / c), 0.0, 2.0)
    p_asym = -90.0 - p_corner(1.0) + p_corner(10.0) - p_corner(100.0)

    mag.semilogx(w, m_asym, "--", color=GRAY, lw=1.5, label="Asymptotic sketch")
    mag.semilogx(w, m_exact, color=BLUE, lw=2.0, label="Exact")
    mag.plot(1.0, 20.0 * np.log10(np.abs(10.0 * (1 + 0.1j) / (1j * (1 + 1j) * (1 + 0.01j)))),
             "o", color=RED, ms=5, label=r"Exact at $\omega=1$ ($\approx 17$ dB)")
    mag.axhline(0, color=INK, lw=0.8, ls=":")
    mag.set(ylabel="Magnitude (dB)", ylim=(-85, 65), yticks=[-80, -60, -40, -20, 0, 20, 40, 60])
    mag.legend(loc="lower left", fontsize=8)

    phase.semilogx(w, p_asym, "--", color=GRAY, lw=1.5)
    phase.semilogx(w, p_exact, color=BLUE, lw=2.0)
    phase.plot(1.0, -90.0 - 45.0 + np.degrees(np.arctan(0.1)) - np.degrees(np.arctan(0.01)),
               "o", color=RED, ms=5)
    phase.axhline(-180, color=INK, lw=0.8, ls=":")
    phase.set(ylabel="Phase (deg)", xlabel=r"Frequency $\omega$ (rad/s)", xlim=(0.01, 1000),
              ylim=(-195, -75), yticks=[-180, -150, -135, -120, -90])
    phase.xaxis.set_major_locator(FixedLocator([0.01, 0.1, 1, 10, 100, 1000]))
    phase.xaxis.set_major_formatter(FormatStrFormatter("%g"))
    apply_grid(mag)
    apply_grid(phase)
    save_svg(fig, "sg8a-bode.svg")


# 8. Solution figure: SG #9(a) Nyquist plot of G(s) = 1 / ((s-1)(s+2))
def make_sg9a_nyquist():
    fig, ax = plt.subplots(figsize=(5.6, 3.6), layout="constrained")
    w = np.r_[0.0, np.geomspace(1e-3, 1e3, 1500)]
    zp = 1.0 / ((1j * w - 1.0) * (1j * w + 2.0))
    zn = np.conj(zp[::-1])
    ax.plot(zp.real, zp.imag, color=BLUE, lw=2.1, label=r"$\omega > 0$")
    ax.plot(zn.real, zn.imag, "--", color=GRAY, lw=1.6, label=r"$\omega < 0$")
    for w0, w1, col in [(0.8, 1.0, BLUE), (-1.0, -0.8, GRAY)]:
        z0 = 1.0 / ((1j * w0 - 1.0) * (1j * w0 + 2.0))
        z1 = 1.0 / ((1j * w1 - 1.0) * (1j * w1 + 2.0))
        ax.annotate("", xy=(z1.real, z1.imag), xytext=(z0.real, z0.imag),
                    arrowprops=dict(arrowstyle="-|>", color=col, lw=1.6, mutation_scale=12))
    ax.plot(-0.5, 0, "o", color=RED, ms=5.5)
    ax.annotate(r"$-\frac{1}{2}\;(\omega=0)$", (-0.5, 0), (-15, -20),
                textcoords="offset points", color=RED, fontsize=8.5,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4))
    ax.plot(-0.3, -0.1, "o", color=BLUE, ms=4.5)
    ax.annotate(r"$\omega=1: -\frac{3}{10}-\frac{1}{10}j$", (-0.3, -0.1), (-15, -18),
                textcoords="offset points", color=BLUE, fontsize=8.5,
                bbox=dict(facecolor="white", edgecolor="none", pad=0.4))
    ax.axhline(0, color=INK, lw=0.8)
    ax.axvline(0, color=INK, lw=0.8)
    ax.set(xlim=(-0.62, 0.12), ylim=(-0.22, 0.22), aspect="equal", xlabel="Real", ylabel="Imaginary")
    ax.set_title(r"SG #9(a): Nyquist plot of $G(s) = \frac{1}{(s-1)(s+2)}$ ($P=1$)", fontsize=10.5)
    apply_grid(ax)
    ax.legend(loc="upper right", fontsize=8)
    save_svg(fig, "sg9a-nyquist.svg")


if __name__ == "__main__":
    make_sg8_lowfreq()
    make_sg9_nyquist()
    make_sg10_bode()
    make_sg4c_rlocus()
    make_sg5a_rlocus()
    make_sg6a_rlocus()
    make_sg8a_bode()
    make_sg9a_nyquist()
    print("Generated all 8 Study Guide figures in", FIG, "and", ANS_FIG)
