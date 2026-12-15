"""Verify every symbolic and numerical claim in the Final Exam Study Guide and its solutions.

Run with the repository virtual environment:
    .venv/bin/python book/src/content/assignments/final-study-guide/final-study-guide-answers-check.py
"""

import numpy as np
import sympy as sp

s = sp.symbols("s")
t = sp.symbols("t", nonnegative=True)
w = sp.symbols("w", positive=True)
K, KP, KD, KI, a, b, wn, z, p, eps, c = sp.symbols(
    "K K_P K_D K_I a b omega_n z p eps c", positive=True
)


def routh_first_col_cubic(a3, a2, a1, a0):
    a3, a2, a1, a0 = map(sp.sympify, (a3, a2, a1, a0))
    return [a3, a2, sp.simplify((a2 * a1 - a3 * a0) / a2), a0]


def routh_first_col_quartic(a4, a3, a2, a1, a0):
    a4, a3, a2, a1, a0 = map(sp.sympify, (a4, a3, a2, a1, a0))
    b1 = sp.simplify((a3 * a2 - a4 * a1) / a3)
    b2 = sp.simplify((a3 * a0) / a3)
    c1 = sp.simplify((b1 * a1 - a3 * b2) / b1)
    return [a4, a3, b1, c1, a0]


# --- Problem 1: Short-answer spot checks ---
# 1b: Y(s) = 4 / (s(s^2+4))
Y1b = 4 / (s * (s**2 + 4))
assert sp.limit(s * Y1b, s, 0) == 1
y1b = sp.inverse_laplace_transform(Y1b, s, t).subs(sp.Heaviside(t), 1)
assert sp.simplify(y1b - (1 - sp.cos(2 * t))) == 0

# 1g: L0 = 1 / (s(s+2)(s+4))
sigma_1g = sp.Rational(0 - 2 - 4, 3)
assert sigma_1g == -2
# With zero (s+3): n-m=2, sigma = (-6 - (-3))/2 = -3/2
assert sp.Rational(-6 - (-3), 2) == sp.Rational(-3, 2)
# With pole 1/(s+6): n-m=4, sigma = (-6 - 6)/4 = -3
assert sp.Rational(-12, 4) == -3

# 1k: G1 = (1+s/a)/(1+s/b), G2 = (1-s/a)/(1+s/b)
G1 = (1 + sp.I * w / a) / (1 + sp.I * w / b)
G2 = (1 - sp.I * w / a) / (1 + sp.I * w / b)
assert sp.simplify(sp.Abs(G1) - sp.Abs(G2)) == 0

# 1l: -20 dB/dec, +20 dB at w=0.1 -> |L(j0.1)| = 10 -> Kv = 0.1 * 10 = 1
assert sp.Rational(1, 10) * 10 == 1

# 1o: zeta = 1/sqrt(2) -> Mr = 1, Mp = exp(-pi)
zeta_1o = 1 / sp.sqrt(2)
Mp_1o = sp.exp(-sp.pi * zeta_1o / sp.sqrt(1 - zeta_1o**2))
assert sp.simplify(Mp_1o - sp.exp(-sp.pi)) == 0

# --- Problem 2: Single-link robotic arm ---
# (a) theta'' + 2 theta' - 3 sin(theta) = tau, linearized about theta0=0
G2a = 1 / (s**2 + 2 * s - 3)
assert sp.factor(sp.denom(G2a)) == (s - 1) * (s + 3)
assert sp.sin(sp.pi / 6) == sp.Rational(1, 2)
# Equilibrium torque at theta0 = pi/6: tau0 = -3 sin(pi/6) = -3/2
assert -3 * sp.sin(sp.pi / 6) == sp.Rational(-3, 2)

# (b) Backup: G(s) = 1/(s^2+s-6), Dc = KP + KD*s
G2b = 1 / (s**2 + s - 6)
Dc2b = KP + KD * s
T2b = sp.simplify(Dc2b * G2b / (1 + Dc2b * G2b))
Tw2b = sp.simplify(G2b / (1 + Dc2b * G2b))
assert sp.simplify(T2b - (KD * s + KP) / (s**2 + (1 + KD) * s + (KP - 6))) == 0
assert sp.simplify(Tw2b - 1 / (s**2 + (1 + KD) * s + (KP - 6))) == 0

# (c) Backup: p(s) = s^3 + (3+KD)s^2 + (KP-2)s + KI
fc2c = routh_first_col_cubic(1, 3 + KD, KP - 2, KI)
assert sp.simplify(fc2c[2] - ((3 + KD) * (KP - 2) - KI) / (3 + KD)) == 0

# (d) Backup: E/R = s(s^2+5s+2)/(s^3+5s^2+8s+4), E/W = -s/(s^3+5s^2+8s+4)
den2d = s**3 + 5 * s**2 + 8 * s + 4
assert sp.factor(den2d) == (s + 1) * (s + 2) ** 2
ER2d = s * (s**2 + 5 * s + 2) / den2d
EW2d = -s / den2d
assert sp.limit(s * ER2d * (1 / s), s, 0) == 0  # step ref
assert sp.limit(s * ER2d * (1 / s**2), s, 0) == sp.Rational(1, 2)  # ramp ref
assert sp.limit(s * EW2d * (2 / s), s, 0) == 0  # constant dist w=2
assert sp.limit(s * EW2d * (1 / s**2), s, 0) == sp.Rational(-1, 4)  # ramp dist

# --- Problem 3: Laplace IVP, Pole-Zero Response, Sensitivity ---
# (a) y'' + 4 y' + 8 y = 8*1(t), y(0)=0, y'(0)=2
Y3a = sp.apart((2 + 8 / s) / (s**2 + 4 * s + 8), s)
y3a = sp.inverse_laplace_transform(Y3a, s, t).subs(sp.Heaviside(t), 1)
assert sp.simplify(y3a - (1 - sp.exp(-2 * t) * sp.cos(2 * t))) == 0
assert y3a.subs(t, 0) == 0
assert sp.diff(y3a, t).subs(t, 0) == 2
assert sp.limit(s * Y3a, s, 0) == 1

# (b) Backup: H1..H5
H1 = 16 / (s**2 + 4 * s + 16)
H2 = 8 / (s**2 + 4 * s + 8)
H3 = 32 / ((s + 2) * (s**2 + 4 * s + 16))
H4 = 16 * (1 - s / 2) / (s**2 + 4 * s + 16)
H5 = 16 * (1 + s / 2) / (s**2 + 4 * s + 16)
for H in [H1, H2, H3, H4, H5]:
    assert sp.simplify(H.subs(s, 0)) == 1
# Initial slopes y'(0+) = lim_{s->inf} s^2 * (H(s)/s) = lim_{s->inf} s * H(s)
assert sp.limit(s * H1, s, sp.oo) == 0
assert sp.limit(s * H3, s, sp.oo) == 0
assert sp.limit(s * H4, s, sp.oo) == -8
assert sp.limit(s * H5, s, sp.oo) == 8

# (c) Backup: L(s) = K / (s + a)
L3c = K / (s + a)
S3c = sp.simplify(1 / (1 + L3c))
T3c = sp.simplify(L3c / (1 + L3c))
assert sp.simplify(S3c + T3c - 1) == 0
ST_K = sp.simplify((K / T3c) * sp.diff(T3c, K))
assert sp.simplify(ST_K - S3c) == 0
assert sp.simplify(ST_K.subs(s, 0) - a / (a + K)) == 0
assert sp.limit(ST_K, s, sp.oo) == 1

# --- Problem 4: Routh Boundaries, Quartic, and Non-Gain Parameter Locus ---
# (a) G(s) = 1 / (s(s+4)^2), Dc = K
p4a = sp.expand(s * (s + 4) ** 2 + K)
assert p4a == s**3 + 8 * s**2 + 16 * s + K
fc4a = routh_first_col_cubic(1, 8, 16, K)
assert sp.solve(fc4a[2], K) == [128]
assert sp.factor(p4a.subs(K, 128)) == (s + 8) * (s**2 + 16)

# (b) Backup: p(s) = s^4 + 4s^3 + 7s^2 + 12s + K
p4b = s**4 + 4 * s**3 + 7 * s**2 + 12 * s + K
fc4b = routh_first_col_quartic(1, 4, 7, 12, K)
assert fc4b == [1, 4, 4, 12 - K, K]
assert sp.factor(p4b.subs(K, 12)) == (s + 2) ** 2 * (s**2 + 3)

# (c) Backup: G(s) = 1/(s(s+2)), Dc(s) = 4 + KD*s (unity feedback, vary KD >= 0)
p4c = sp.expand(s * (s + 2) + 4 + KD * s)
assert sp.simplify(p4c - ((s**2 + 2 * s + 4) + KD * s)) == 0
aux_poles_4c = sp.solve(s**2 + 2 * s + 4, s)
assert set(aux_poles_4c) == {-1 + sp.I * sp.sqrt(3), -1 - sp.I * sp.sqrt(3)}
KD_of_s = -(s**2 + 2 * s + 4) / s
bp4c = sp.solve(sp.diff(KD_of_s, s), s)
assert -2 in bp4c
assert KD_of_s.subs(s, -2) == 2
# Departure angle from -1 + j*sqrt(3): psi(0) = 120 deg, phi(-1-j*sqrt(3)) = 90 deg -> 120 - 90 - 180 = -150 deg
p_up = -1 + sp.I * sp.sqrt(3)
psi_0 = sp.arg(p_up - 0) * 180 / sp.pi
phi_low = sp.arg(p_up - (-1 - sp.I * sp.sqrt(3))) * 180 / sp.pi
assert sp.simplify(psi_0 - 120) == 0
assert sp.simplify(phi_low - 90) == 0
assert sp.simplify(psi_0 - phi_low - 180 - (-150)) == 0
# Kv = lim s*(4 + KD*s)/(s(s+2)) = 2 (independent of KD!)
assert sp.limit(s * (4 + KD * s) / (s * (s + 2)), s, 0) == 2

# --- Problem 5: Full 5-Rule Root Locus (Complex Poles), Trial Point, PD Zero ---
# (a) L0(s) = 1 / (s(s^2 + 4s + 8))
p5a = sp.expand(s * (s**2 + 4 * s + 8) + K)
assert sp.solve(s * (s**2 + 4 * s + 8), s) == [0, -2 - 2 * sp.I, -2 + 2 * sp.I]
sigma5a = sp.Rational(0 - 2 - 2, 3)
assert sigma5a == sp.Rational(-4, 3)
# Departure from -2 + 2j:
p_5a_up = -2 + 2 * sp.I
phi_from_0 = sp.arg(p_5a_up - 0) * 180 / sp.pi
phi_from_low = sp.arg(p_5a_up - (-2 - 2 * sp.I)) * 180 / sp.pi
assert phi_from_0 == 135
assert phi_from_low == 90
phi_dep_5a = (-(phi_from_0 + phi_from_low) - 180) % 360
assert phi_dep_5a == 315  # -45 deg
# No real breakaway: 3s^2 + 8s + 8 has disc = -32 < 0
assert sp.discriminant(sp.diff(s * (s**2 + 4 * s + 8), s), s) == -32
# Routh jw crossing:
fc5a = routh_first_col_cubic(1, 4, 8, K)
assert sp.solve(fc5a[2], K) == [32]
assert sp.factor(p5a.subs(K, 32)) == (s + 4) * (s**2 + 8)

# (b) Backup: L0(s) = 1 / ((s+1)(s+2)(s+4)), test s0 = -1 + j*sqrt(3)
s0_5b = -1 + sp.I * sp.sqrt(3)
L0_5b = 1 / ((s + 1) * (s + 2) * (s + 4))
val_5b = sp.simplify(L0_5b.subs(s, s0_5b))
assert val_5b == sp.Rational(-1, 12)
assert sp.factor((s + 1) * (s + 2) * (s + 4) + 12) == (s + 5) * (s**2 + 2 * s + 4)

# (c) Backup: G(s) = 1/(s(s+2)), sd = -2 + j*2*sqrt(3), PD Dc = K(s+z)
sd_5c = -2 + 2 * sp.I * sp.sqrt(3)
ang_G5c = -(sp.arg(sd_5c) + sp.arg(sd_5c + 2)) * 180 / sp.pi
assert sp.simplify(ang_G5c - (-210)) == 0
# Angle deficiency = +30 deg -> (2*sqrt(3))/(z-2) = 1/sqrt(3) -> z = 8
assert sp.simplify((sd_5c * (sd_5c + 2) + 2 * (sd_5c + 8))) == 0
assert sp.expand(s * (s + 2) + 2 * (s + 8)) == s**2 + 4 * s + 16

# --- Problem 6: Full 5-Rule RL (Breakaway/Break-in) & Lead Compensation ---
# (a) L0(s) = (s+3)/(s+1)^2
K6a = -(s + 1) ** 2 / (s + 3)
bp6a = sp.solve(sp.diff(K6a, s), s)
assert set(bp6a) == {-1, -5}
assert K6a.subs(s, -1) == 0
assert K6a.subs(s, -5) == 8

# (b) Backup: G(s) = 1/s^2, Dc = K(s+1)/(s+p), desired poles -2 +- 2j
a_pole = sp.symbols("a_pole")
lhs6b = sp.Poly(s**2 * (s + p) + K * (s + 1), s)
rhs6b = sp.Poly((s + a_pole) * (s**2 + 4 * s + 8), s)
sol6b = sp.solve(
    [lhs6b.nth(k) - rhs6b.nth(k) for k in range(3)], [p, K, a_pole], dict=True
)
assert sol6b == [{a_pole: 2, K: 16, p: 6}]

# --- Problem 7: Lag & PI Compensation ---
# (a) G(s) = 1/(s(s+4)), baseline K=8
assert set(sp.solve(s * (s + 4) + 8, s)) == {-2 + 2 * sp.I, -2 - 2 * sp.I}
assert sp.limit(s * 8 / (s * (s + 4)), s, 0) == 2
# Boost Kv by 10x -> z/p = 10, e.g. z=0.1, p=0.01
sd7a = -2 + 2 * sp.I
ang_shift = float(sp.N((sp.arg(sd7a + sp.Rational(1, 10)) - sp.arg(sd7a + sp.Rational(1, 100))) * 180 / sp.pi))
mag_ratio = float(sp.N(sp.Abs(sd7a + sp.Rational(1, 10)) / sp.Abs(sd7a + sp.Rational(1, 100))))
assert abs(ang_shift) < 2.0 and abs(mag_ratio - 1.0) < 0.05

# (b) Backup: residue comparison in Yr vs Yw with p = z + eps
Yr7b = 8 * ((z + eps) / z) * (s + z) / (s * (s + z + eps) * (s**2 + 4 * s + 8))
res_r = sp.simplify(sp.limit((s + z + eps) * Yr7b, s, -(z + eps)))
assert sp.simplify(res_r - 8 * eps / (z * ((z + eps) ** 2 - 4 * (z + eps) + 8))) == 0
Yw7b = c / (s * (s + z + eps) * (s**2 + 4 * s + 8))
res_w = sp.simplify(sp.limit((s + z + eps) * Yw7b, s, -(z + eps)))
assert sp.simplify(res_w - (-c / ((z + eps) * ((z + eps) ** 2 - 4 * (z + eps) + 8)))) == 0

# (c) Backup: G(s) = 1/((s+1)(s+3)), Dc = K(s+z)/s
p7c = sp.expand(s * (s + 1) * (s + 3) + K * (s + z))
assert sp.simplify(p7c - (s**3 + 4 * s**2 + (3 + K) * s + K * z)) == 0
fc7c = routh_first_col_cubic(1, 4, 3 + K, K * z)
assert sp.simplify(fc7c[2] - (4 * (3 + K) - K * z) / 4) == 0

# --- Problem 8: Bode Plots, Low-Freq Errors, Nonminimum Phase ---
# (a) L(s) = 10(1+s/10) / (s(1+s)(1+s/100))
L8a = 10 * (1 + s / 10) / (s * (1 + s) * (1 + s / 100))
assert sp.limit(s * L8a, s, 0) == 10
# Actual magnitude at w=1: 10*sqrt(1.01)/(1*sqrt(2)*sqrt(1.0001)) -> ~20 - 3 dB = 17 dB
mag_8a_w1_dB = float(20 * sp.log(sp.Abs(L8a.subs(s, sp.I)), 10))
assert abs(mag_8a_w1_dB - 17.03) < 0.1

# (b) Backup low-freq traces:
# A: 0 dB/dec at +12 dB -> Kp = 4 -> step err = 1/5
# B: -20 dB/dec, +20 dB at w=0.1 -> |L(0.1)|=10 -> Kv = 1 -> ramp err = 1
# C: -40 dB/dec, +40 dB at w=0.1 -> |L(0.1)|=100 -> Ka = 100*(0.01) = 1 -> parab err = 1
assert sp.Rational(1, 1 + 4) == sp.Rational(1, 5)

# (c) Backup: L1 = (1+s/10)/(s(1+s)), L2 = (1-s/10)/(s(1+s))
L8c1 = (1 + sp.I * w / 10) / (sp.I * w * (1 + sp.I * w))
L8c2 = (1 - sp.I * w / 10) / (sp.I * w * (1 + sp.I * w))
assert sp.simplify(sp.Abs(L8c1) - sp.Abs(L8c2)) == 0
# Phase diff at w=10: arg(1+j) - arg(1-j) = 45 - (-45) = 90 deg
assert sp.arg(1 + sp.I) - sp.arg(1 - sp.I) == sp.pi / 2

# --- Problem 9: Neutral Stability and Nyquist ---
# (a) G(s) = 1 / ((s-1)(s+2))
G9a = 1 / ((s - 1) * (s + 2))
re9a, im9a = sp.expand_complex(G9a.subs(s, sp.I * w)).as_real_imag()
assert sp.simplify(G9a.subs(s, 0) - sp.Rational(-1, 2)) == 0
assert sp.simplify(re9a - (-(w**2 + 2) / ((w**2 + 2) ** 2 + w**2))) == 0
assert sp.simplify(im9a - (-w / ((w**2 + 2) ** 2 + w**2))) == 0
assert sp.simplify(G9a.subs(s, sp.I) - (sp.Rational(-3, 10) - sp.I / 10)) == 0
# Routh check on s^2 + s + (K - 2) = 0 -> K > 2
assert sp.expand((s - 1) * (s + 2) + K) == s**2 + s + K - 2

# (b) Backup: G(s) = 9 / ((s-1)(s+3)(s+6))
G9b = 9 / ((s - 1) * (s + 3) * (s + 6))
assert G9b.subs(s, 0) == sp.Rational(-1, 2)
assert sp.simplify(G9b.subs(s, 3 * sp.I)) == sp.Rational(-1, 10)
p9b = sp.expand((s - 1) * (s + 3) * (s + 6) + 9 * K)
fc9b = routh_first_col_cubic(1, 8, 9, 9 * K - 18)
assert sp.solve(fc9b[3], K) == [2]
assert sp.solve(fc9b[2], K) == [10]

# (c) Backup: L(s) = K / ((s+1)^2 (s+4))
p9c = sp.expand((s + 1) ** 2 * (s + 4) + K)
re9c, im9c = sp.expand_complex(p9c.subs(s, sp.I * w)).as_real_imag()
assert sp.solve(im9c, w) == [3]
assert sp.solve(re9c.subs(w, 3), K) == [50]

# --- Problem 10: Stability Margins, Bode Reading, Closed-Loop Bandwidth ---
# (a) L(s) = 2 / (s(s + sqrt(3)))
L10a = 2 / (s * (s + sp.sqrt(3)))
mag_sq_10a = sp.simplify(sp.Abs(L10a.subs(s, sp.I * w)) ** 2)
assert sp.solve(sp.Eq(mag_sq_10a, 1), w) == [1]
phi_10a = sp.arg(L10a.subs(s, sp.I)) * 180 / sp.pi
assert sp.simplify(phi_10a - (-120)) == 0
# PM = 60 deg = pi/3 rad, tau_max = pi/3 s

# (b) Backup Bode: G(s) = 10 / (s(1+s/10)^2)
G10b = 10 / (s * (1 + s / 10) ** 2)
assert sp.limit(s * G10b, s, 0) == 10
assert sp.simplify(G10b.subs(s, 10 * sp.I)) == sp.Rational(-1, 2)  # GM = 2 = 6.02 dB
# Check actual wc and PM at K=1, and PM at K=1/2
ws = np.logspace(-2, 2, 200000)
mags = 10.0 / (ws * (1 + (ws / 10.0) ** 2))
phs = -90.0 - 2 * np.degrees(np.arctan(ws / 10.0))
wc_10b = ws[np.argmin(np.abs(mags - 1.0))]
pm_10b = 180.0 + phs[np.argmin(np.abs(mags - 1.0))]
wc_half = ws[np.argmin(np.abs(0.5 * mags - 1.0))]
pm_half = 180.0 + phs[np.argmin(np.abs(0.5 * mags - 1.0))]
assert abs(wc_10b - 6.82) < 0.05 and abs(pm_10b - 21.4) < 0.2
assert abs(wc_half - 4.24) < 0.05 and abs(pm_half - 44.1) < 0.2

# (c) Backup closed-loop: L(s) = wn^2 / (s(s + sqrt(2)*wn)) -> zeta = 1/sqrt(2)
L10c = wn**2 / (s * (s + sp.sqrt(2) * wn))
T10c = sp.simplify(L10c / (1 + L10c))
S10c = sp.simplify(1 / (1 + L10c))
assert sp.simplify(T10c - wn**2 / (s**2 + sp.sqrt(2) * wn * s + wn**2)) == 0
assert sp.simplify(S10c - s * (s + sp.sqrt(2) * wn) / (s**2 + sp.sqrt(2) * wn * s + wn**2)) == 0
T_mag_sq = sp.simplify(sp.Abs(T10c.subs(s, sp.I * w)) ** 2)
assert sp.simplify(T_mag_sq - wn**4 / (wn**4 + w**4)) == 0
assert sp.solve(sp.Eq(T_mag_sq, sp.Rational(1, 2)), w) == [wn]
S_at_wn = sp.simplify(sp.Abs(S10c.subs(s, sp.I * wn)))
assert sp.simplify(S_at_wn - sp.sqrt(sp.Rational(3, 2))) == 0

print("ALL STUDY GUIDE CHECKS PASSED!")
print(f"  SG7(a) lag perturbation: angle={ang_shift:.2f} deg, mag_ratio={mag_ratio:.4f}")
print(f"  SG10(b) G=10/(s(1+s/10)^2): wc={wc_10b:.2f}, PM={pm_10b:.1f} deg; K=1/2 -> wc={wc_half:.2f}, PM={pm_half:.1f} deg")
