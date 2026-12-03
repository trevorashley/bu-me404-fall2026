"""Verify the unpublished ME404 root-locus activity key (SymPy and NumPy).

Run from the repository root with .venv/bin/python. No files are written.
"""

import numpy as np
import sympy as sp


s, p, gain, alpha = sp.symbols("s p K alpha", real=True)
q = (s + 1) ** 2


def identical(left, right):
    assert sp.simplify(left - right) == 0, (left, right)


# Exact analytical identities; these check the key's intermediate calculations.
identical(sp.diff(-s**2 / (s + 1), s), -s * (s + 2) / (s + 1) ** 2)
identical(
    sp.diff(-s**2 * (s + p) / (s + 1), s),
    -s * (2 * s**2 + (p + 3) * s + 2 * p) / (s + 1) ** 2,
)
identical((p + 3) ** 2 - 16 * p, (p - 1) * (p - 9))
identical(s**3 + 9 * s**2 + 27 * s + 27, (s + 3) ** 3)
quartic = s * (s + 2) * ((s + 1) ** 2 + 4) + gain
identical(quartic, q**2 + 3 * q - 4 + gain)
identical(quartic.subs(gain, 4), (s + 1) ** 2 * ((s + 1) ** 2 + 3))
identical(quartic.subs(gain, sp.Rational(25, 4)), (s**2 + 2 * s + sp.Rational(5, 2)) ** 2)
# Beyond the complex meeting, branches curve along y^2-(x+1)^2=3/2.
x, y = sp.symbols("x y", real=True)
quartic_xy = sp.expand(quartic.subs(s, x + sp.I * y))
identical(sp.im(quartic_xy), 2 * (x + 1) * y * (2 * ((x + 1)**2 - y**2) + 3))
identical(sp.re(quartic_xy).subs(y**2, (x + 1)**2 + sp.Rational(3, 2)),
          gain - sp.Rational(25, 4) - 4 * (x + 1)**2 * ((x + 1)**2 + sp.Rational(3, 2)))
cubic = s**3 + 6 * s**2 + 8 * s + gain
ray_value = sp.expand(cubic.subs(s, -alpha + sp.I * sp.sqrt(3) * alpha))
identical(sp.re(ray_value), 8 * alpha**3 - 12 * alpha**2 - 8 * alpha + gain)
identical(sp.im(ray_value), sp.sqrt(3) * alpha * (8 - 12 * alpha))
chosen_gain = sp.Rational(224, 27)
pair_den = s**2 + sp.Rational(4, 3) * s + sp.Rational(16, 9)
den = cubic.subs(gain, chosen_gain)
identical(den, (s + sp.Rational(14, 3)) * pair_den)
identical(
    chosen_gain / (s * den),
    1 / s - sp.Rational(4, 39) / (s + sp.Rational(14, 3))
    - (sp.Rational(35, 39) * s + sp.Rational(196, 117)) / pair_den,
)
# Laplace transforms of the stated exact response, using elementary pairs.
decay, freq = sp.Rational(2, 3), 2 * sp.sqrt(3) / 3
identical(
    chosen_gain / (s * den),
    1 / s - sp.Rational(4, 39) / (s + sp.Rational(14, 3))
    - (sp.Rational(35, 39) * (s + decay)
       + 21 / (13 * sp.sqrt(3)) * freq) / ((s + decay) ** 2 + freq**2),
)
identical((s + 1) / (s * (s**2 + s + 1)), 1 / s - s / (s**2 + s + 1))
print("All symbolic identities passed.")

print("\nLead meeting points:")
for pole_parameter in [12, 9, 4]:
    points = sp.solve(2 * s**2 + (pole_parameter + 3) * s + 2 * pole_parameter, s)
    for point in points:
        if point.is_real:
            g = -point**2 * (point + pole_parameter) / (point + 1)
            print(f"p={pole_parameter}, s={float(point):.8f}, K={float(g):.8f}")

flex_pole = -0.1 + 6.6j
other_poles = [0, 0, -12, -0.1 - 6.6j]
print("\nFlexible-pole vector angles:")
for location in [-1, 0, -12, -0.1 - 6.6j, -0.1 + 6j, -0.1 - 6j]:
    print(f"from {location}: {np.angle(flex_pole-location, deg=True):.8f} degrees")
dep = 180 + np.angle(flex_pole + 1, deg=True) - sum(
    np.angle(flex_pole - point, deg=True) for point in other_poles
)
assert np.isclose(dep, -38.51497667881887)
print(f"Departures: noncollocated {dep:.8f}, collocated {dep+180:.8f}")

flex_den = s**2 * (s + 12) * ((s + sp.Rational(1, 10)) ** 2 + sp.Rational(66, 10) ** 2)
flex_zero = (s + sp.Rational(1, 10)) ** 2 + 36
identical(sp.limit(s**2 * (s + 1) * flex_zero / flex_den, s, 0), sp.Rational(3601, 52284))
identical(sp.limit(s**2 * (s + 1) / flex_den, s, 0), sp.Rational(25, 13071))
print("\nFlexible-mode poles:")
for name, numerator in [("collocated", (s + 1) * flex_zero), ("noncollocated", s + 1)]:
    for k in [100, 200]:
        coeff = np.array(sp.Poly(flex_den + k * numerator, s).all_coeffs(), dtype=float)
        roots = np.roots(coeff)
        stable = bool(np.all(roots.real < 0))
        assert stable == (name == "collocated" or k == 100)
        print(name, k, "stable:", stable, "poles:", roots)

w2 = sp.Rational(47687, 1120)
cross_gain = sp.Rational(4597, 100) * w2 - w2**2
identical((flex_den + gain * (s + 1)).subs({s: sp.I * sp.sqrt(w2), gain: cross_gain}), 0)
print(f"Noncollocated crossing: w={float(sp.sqrt(w2)):.8f}, K={float(cross_gain):.8f}")

t = np.arange(0, 30.0001, 0.001)


def response_metrics(numerator, denominator):
    poles = np.roots(denominator)
    assert np.all(poles.real < 0)
    # Simple-pole partial fractions of T(s)/s; all these models have unit DC gain.
    residues = np.polyval(numerator, poles) / (poles * np.polyval(np.polyder(denominator), poles))
    y_complex = 1 + np.sum(residues[:, None] * np.exp(poles[:, None] * t), axis=0)
    assert np.max(np.abs(y_complex.imag)) < 1e-10
    y = y_complex.real
    assert np.max(np.abs(y[t >= 25] - 1)) < 0.01
    t10 = np.interp(0.1, y[: np.argmax(y) + 1], t[: np.argmax(y) + 1])
    t90 = np.interp(0.9, y[: np.argmax(y) + 1], t[: np.argmax(y) + 1])
    last_outside = np.flatnonzero(np.abs(y - 1) > 0.01)[-1]
    settling = t[last_outside + 1]
    return np.array([100 * (np.max(y) - 1), t90 - t10, settling])


print("\nStep metrics: overshoot (%), rise (s), 1% settling (s)")
k = float(chosen_gain)
models = {
    "PD": ([1, 1], [1, 1, 1]),
    "Motor K=1": ([1], [1, 1, 1]),
    "Motor K=5": ([5], [1, 1, 5]),
    "Cubic pair": ([16 / 9], [1, 4 / 3, 16 / 9]),
    "Complete cubic": ([k], [1, 6, 8, k]),
}
for name, (num, denominator) in models.items():
    values = response_metrics(num, denominator)
    print(name, np.round(values, 6))
    if name == "PD":
        assert np.isclose(values[0], 100 * np.exp(-2 * np.pi / (3 * np.sqrt(3))), atol=1e-5)
    if name == "Complete cubic":
        assert np.allclose(values, [15.54, 1.296, 6.803], atol=0.005)
    if name == "Cubic pair":
        assert np.allclose(values, [16.30, 1.228, 6.586], atol=0.005)
print("Cubic K=40 poles:", np.roots([1, 6, 8, 40]))
print("Overshoot-bound motor gain:", 1 / (4 * (-np.log(0.1) / np.sqrt(np.pi**2 + np.log(0.1)**2)) ** 2))
print("Verification passed.")
