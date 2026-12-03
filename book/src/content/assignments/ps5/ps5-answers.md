# ME404: Dynamics and Control of Mechanical Systems, Fall 2026
## Problem Set #5: Root-Locus Construction and Servo Analysis, Answer Key

This key follows the notation of [Problem Set 5](ps5.md). Every locus uses unity negative feedback, and every construction follows the [Root Locus I checklist](../../book-notes/root-locus-construction_student.md#section-4): (1) starts and endpoints, (2) real-axis portions, (3) asymptotes, (4) departure or arrival angles, and (5) multiple-root events. Angles are measured counterclockwise from the positive real axis. For a loop $1+kL_0(s)=0$ with $L_0=b(s)/a(s)$, the gain at a point $s$ on the locus is $k=-a(s)/b(s)=1/|L_0(s)|$, and the angle condition is $\sum\angle(s-z_i)-\sum\angle(s-p_i)=180^\circ+360^\circ\ell$ when the fixed multiplier of $L_0$ is positive.

All closed-form results below were rederived symbolically in `ps5-answers-check.py`. That script also recomputes the Problem 4 response metrics independently of MATLAB, regenerating the supplied noise record and simulating the responses exactly; its numbers agree with those printed by `ps5_servo.m` to every reported digit. The MATLAB commands for the plotting parts are in `ps5_answers.m`, which was run in MATLAB R2026a and reproduces the same values.

---

### Problem #1: Breakaway and Break-In

The loop is $L=KL_0$ with $L_0=(s+3)/[s(s+2)]$ and $K\geq0$. This first problem exercises the real-axis rule and the $dK/ds=0$ method for finding where branches meet.

#### (a) Characteristic equation and basic features

Clearing denominators in $1+KL_0=0$ gives the polynomial and Evans forms

$$
s(s+2)+K(s+3)=s^2+(2+K)s+3K=0,
\qquad
1+K\,\frac{s+3}{s(s+2)}=0 .
$$

- **Branch starts** ($K=0$): the poles of $L_0$, $s=0$ and $s=-2$, each of multiplicity one.
- **Finite endpoint** ($K\to\infty$): the zero of $L_0$ at $s=-3$.
- **Branch count:** $n=2$ (the degree of the characteristic polynomial). One branch ends at $-3$, and $n-m=1$ branch goes to infinity.
- **Symmetry:** the polynomial has real coefficients, so the locus is symmetric about the real axis.
- **Real-axis portions:** a real point is on the locus when an odd number of real poles and zeros lie to its right. This holds on $-2\leq s\leq0$ (one pole to the right) and on $s\leq-3$ (three to the right), but not on $-3<s<-2$ (two to the right) or $s>0$ (none).
- **Asymptote:** one asymptote at $180^\circ$ with centroid

$$
\sigma_a=\frac{\sum p_i-\sum z_i}{n-m}=\frac{(0-2)-(-3)}{1}=+1 .
$$

As the single-asymptote hint explains, the positive centroid does not imply instability. Polynomial division gives $s(s+2)/(s+3)=s-1+3/(s+3)$, so with $c=1$ the escaping root satisfies $s\approx1-K$, which moves left without bound.

#### (b) Multiple-root candidates

On the locus, $K(s)=-s(s+2)/(s+3)$. Differentiating with the quotient rule,

$$
\frac{dK}{ds}=-\frac{(2s+2)(s+3)-s(s+2)}{(s+3)^2}=-\frac{s^2+6s+6}{(s+3)^2}=0
\quad\Longrightarrow\quad
s=-3\pm\sqrt3 .
$$

| Candidate | On a real-axis portion? | Gain $K=-s(s+2)/(s+3)$ | Type |
|---|---|---|---|
| $s=-3+\sqrt3=-1.268$ | yes, in $[-2,0]$ | $4-2\sqrt3=0.536$ | breakaway |
| $s=-3-\sqrt3=-4.732$ | yes, in $(-\infty,-3]$ | $4+2\sqrt3=7.464$ | break-in |

Both candidates lie on real-axis portions and give $K>0$, so both are accepted. The point at $-1.268$ is a **breakaway** because the two branches leaving $0$ and $-2$ travel toward each other along the real axis and meet there. The point at $-4.732$ is a **break-in** because the complex branches return to the real axis there.

Rule 5 states that $r$ branches meeting at a point arrive and depart separated by $180^\circ/r$. With $r=2$, the branches arrive at the breakaway along the real axis from the left and right ($0^\circ$ and $180^\circ$) and depart vertically at $\pm90^\circ$. At the break-in, they arrive vertically from $\pm90^\circ$ and depart along the real axis: one toward the zero at $-3$ and the other toward $-\infty$.

The completed sketch therefore has two branches meeting at $-1.268$, a symmetric complex arc into the left half-plane, a break-in at $-4.732$, and real-axis branches ending at $-3$ and $-\infty$. For this two-pole, one-zero loop the arc is in fact the circle $|s+3|=\sqrt3$, centered at the zero; that shape was not required.

#### (c) Trial point $s=-2+j\sqrt2$

The individual vector angles from each pole and zero to the trial point are

| From | Vector | Angle |
|---|---|---|
| zero at $-3$ | $1+j\sqrt2$ | $\arctan\sqrt2=54.74^\circ$ |
| pole at $0$ | $-2+j\sqrt2$ | $180^\circ-35.26^\circ=144.74^\circ$ |
| pole at $-2$ | $j\sqrt2$ | $90^\circ$ |

The angle sum is $54.74^\circ-144.74^\circ-90^\circ=-180^\circ$, so the **angle condition is satisfied** and the point is on the locus. The magnitude condition gives the gain:

$$
K=\frac{|s|\,|s+2|}{|s+3|}=\frac{\sqrt6\cdot\sqrt2}{\sqrt3}=\boxed{2}.
$$

At $K=2$ the characteristic polynomial is $s^2+4s+6$, so the closed-loop poles are $\boxed{s=-2\pm j\sqrt2}$. Both poles are accounted for because the system is second order. (The point also lies on the circle $|s+3|=\sqrt3$, as expected.)

#### (d) Stability interval

A second-order polynomial is stable exactly when all of its coefficients are positive. Here $2+K>0$ and $3K>0$ for every $K>0$, so the closed loop is asymptotically stable for $\boxed{K>0}$. At $K=0$ the polynomial $s(s+2)$ has a pole at the origin, so the system is only marginally stable, not asymptotically stable.

#### (e) MATLAB verification

![Root locus of L0 = (s+3)/(s(s+2)) with equal axis scales. Branches leave 0 and -2, meet at the breakaway -1.268 (K = 0.536), travel around a circle centered at -3, and break in at -4.732 (K = 7.464). The trial-point poles -2 plus or minus j root 2 at K = 2 are marked.](ps5-answers-figures/problem-1-locus.png)

*Figure 1. Problem 1 gain locus, plotted with `rlocus(L0)` data and `axis equal`.*

The plotted locus matches the hand sketch: the real-axis portions, the break points, the circular complex arc, and the trial-point poles all fall where predicted. In MATLAB, `L0 = tf([1 3],[1 2 0]); rlocus(L0); axis equal` produces the same curve.

---

### Problem #2: Complex Departure and a Stability Limit

The loop is $L=K/[(s+1)(s^2+4s+8)]$ with $K\geq0$. This problem adds a departure-angle calculation from complex poles and an imaginary-axis crossing.

#### (a) Locus features and departure angle

The characteristic polynomial is

$$
(s+1)(s^2+4s+8)+K=s^3+5s^2+12s+8+K .
$$

- **Starts:** $s=-1$ and $s=-2\pm2j$. **Endpoints:** there are no finite zeros, so all three branches go to infinity.
- **Symmetry:** about the real axis.
- **Real-axis portion:** $s\leq-1$ (one real pole to the right).
- **Asymptotes:** $n-m=3$, at angles $(180^\circ+360^\circ\ell)/3=60^\circ,180^\circ,300^\circ$, with centroid $\sigma_a=(-1-2-2)/3=-5/3$.
- **Departure from $-2+2j$:** the angle condition at a point just next to the upper pole requires $-\theta_{dep}-\sum(\text{other pole angles})=180^\circ$. The vectors from the other poles to $-2+2j$ are

| From | Vector | Angle |
|---|---|---|
| pole at $-1$ | $-1+2j$ | $180^\circ-63.43^\circ=116.57^\circ$ |
| pole at $-2-2j$ | $4j$ | $90^\circ$ |

$$
\theta_{dep}=-180^\circ-116.57^\circ-90^\circ=-386.57^\circ\equiv\boxed{-26.57^\circ}.
$$

By symmetry the branch leaves the lower pole at $\boxed{+26.57^\circ}$. Both complex branches start out heading to the right, toward the imaginary axis.

#### (b) Break points and sketch

On the locus, $K=-(s^3+5s^2+12s+8)$, so

$$
\frac{dK}{ds}=-(3s^2+10s+12)=0 .
$$

The discriminant is $10^2-4(3)(12)=-44<0$, so there are **no real roots** and therefore **no breakaway or break-in points**. The real branch leaves $-1$ and moves left along the $180^\circ$ asymptote forever, while the complex branches leave at $\mp26.57^\circ$, bend upward and downward, and approach the $\pm60^\circ$ asymptotes through the centroid $-5/3$, crossing into the right half-plane.

#### (c) Imaginary-axis crossing and stable range

The Routh array for $s^3+5s^2+12s+(8+K)$ is

| Row | | |
|---|---|---|
| $s^3$ | $1$ | $12$ |
| $s^2$ | $5$ | $8+K$ |
| $s^1$ | $\dfrac{5(12)-(8+K)}{5}=\dfrac{52-K}{5}$ | $0$ |
| $s^0$ | $8+K$ | |

For $K\geq0$, every first-column entry is positive exactly when $K<52$. At $K=52$ the $s^1$ row vanishes, and the auxiliary polynomial from the $s^2$ row, $5s^2+60=0$, gives the crossing

$$
\boxed{s=\pm j2\sqrt3=\pm j3.464\ \mathrm{s^{-1}},\qquad K=52,}
$$

with the third pole at $s=-5$ (the sum of the roots is $-5$). The stable gain interval is $\boxed{0\leq K<52}$. The case $K=0$ is included because the open-loop poles are all in the left half-plane. For $K>52$ the $s^1$ entry is negative, and the two sign changes indicate two right-half-plane poles.

The $60^\circ$ asymptote meets the imaginary axis at $j(5/3)\tan60^\circ=j5/\sqrt3=j2.887$, not at $j3.464$. Asymptotes describe the locus only as $K\to\infty$, where $|s|$ is large. A crossing happens at finite gain, where the nearby poles still bend the branches, so the branch and its asymptote generally intersect the imaginary axis at different points. Here the branch lies to the left of its asymptote and crosses higher.

#### (d) MATLAB verification

![Root locus of 1/((s+1)(s^2+4s+8)). The real branch moves left from -1. Complex branches leave -2 plus or minus 2j toward the right, then curve to follow the plus and minus 60 degree asymptotes from -5/3, crossing the imaginary axis at plus or minus j3.464 when K = 52.](ps5-answers-figures/problem-2-locus.png)

*Figure 2. Problem 2 gain locus with the asymptotes and the calculated crossing marked.*

The MATLAB locus agrees with the sketch, including the slight initial dip of the upper branch at $-26.57^\circ$, the absence of break points, and the crossing at $\pm j3.464$. MATLAB's `rlocus(L,52)` returns $-5$ and $\pm j3.4641$.

---

### Problem #3: Geometry of a Noncollocated Servo

In parts (a)–(d) and (f), $J=1$ and $D_c=3$ are fixed, and the product $\beta=ab$ varies through the sensor offset $b$. This problem separates three ideas that are often confused: plant zeros, closed-loop damping, and closed-loop stability.

#### (a) Plant zeros and fixed poles

With $J=1$, the numerator is $(1-\beta)s^2+2(1-\beta)s+4-\beta=(1-\beta)(s^2+2s)+4-\beta$. For $\beta\neq1$, dividing by $1-\beta$ and completing the square gives

$$
(s+1)^2=1-\frac{4-\beta}{1-\beta}=-\frac{3}{1-\beta}
\quad\Longrightarrow\quad
z=-1\pm\sqrt{\frac{-3}{1-\beta}}.
$$

| $\beta$ | Plant zeros | Description |
|---|---|---|
| 0.5 | $-1\pm j\sqrt6=-1\pm2.449j$ | complex, left half-plane |
| 1 | none (numerator is the constant 3) | both zeros at infinity |
| 1.2 | $-1\pm\sqrt{15}$: $+2.873$, $-4.873$ | one right-half-plane zero |
| 1.5 | $-1\pm\sqrt6$: $+1.449$, $-3.449$ | one right-half-plane zero |

At $\beta=1$, both the $s^2$ and $s$ coefficients vanish, leaving $G=3/[(s+1)^2(s^2+2s+4)]$, which has relative degree four and no finite zeros. As $\beta\to1^-$ the complex zeros move off to infinity vertically, and for $\beta>1$ they return from infinity along the real axis, one on each side of the origin. The sign change of $J-\beta$ (the high-frequency gain) is what puts a zero in the right half-plane.

The plant poles $-1$ (double) and $-1\pm j\sqrt3$ do not change because the denominator $(ms^2+c_xs+k_x)(Js^2+c_\theta s+k_\theta)$ contains only the body's mass, inertia, damping, and stiffness. Moving the sensor changes only the output equation $y=x-b\theta$, which is how the two modes are combined in the measurement, so only the numerator depends on $\beta$.

#### (b) Characteristic polynomial and the geometry-parameter Evans form

With $D_c=3$, the closed-loop characteristic polynomial is $\text{den}+3\,\text{num}$:

$$
\begin{aligned}
P(s,\beta)&=(s+1)^2(s^2+2s+4)+3\left[(1-\beta)s^2+(2-2\beta)s+4-\beta\right]\\
&=(s+1)^2(s^2+2s+4)+3(s^2+2s+4)-3\beta(s^2+2s+1)\\
&=(s^2+2s+4)\left[(s+1)^2+3\right]-3\beta(s+1)^2\\
&=(s^2+2s+4)^2-3\beta(s+1)^2\\
&=s^4+4s^3+(12-3\beta)s^2+(16-6\beta)s+16-3\beta .
\end{aligned}
$$

The third line uses $(s+1)^2+3=s^2+2s+4$. Dividing by the $\beta$-free part gives the Evans form

$$
\boxed{1+\beta L_{0,\beta}(s)=0,\qquad L_{0,\beta}(s)=\frac{-3(s+1)^2}{(s^2+2s+4)^2}.}
$$

The fixed multiplier $-3$ is negative, so with $\beta\geq0$ this is a **complementary (0°) locus**: the angle condition becomes $\angle\left[(s+1)^2/(s^2+2s+4)^2\right]=0^\circ+360^\circ\ell$, and a real point is on the locus when an **even** number of real poles and zeros lie to its right ([Root Locus I, §8](../../book-notes/root-locus-construction_student.md#section-8)).

The auxiliary model's poles and zeros are not the plant's poles and zeros:

- **Poles of $L_{0,\beta}$:** $-1\pm j\sqrt3$, each of multiplicity two. These are the closed-loop poles at $\beta=0$, where the sensor sits at the center of mass ($y=x$). The loop then sees only translation, giving closed-loop poles $(s+1)^2+3=s^2+2s+4$, and the rotational mode $s^2+2s+4$ is unobservable and stays where it is. With these coefficients the two quadratics coincide, which is why the starts are double.
- **Zeros of $L_{0,\beta}$:** $s=-1$, multiplicity two. These are the roots of the coefficient multiplying $\beta$, not plant zeros; they coincide with the translational plant poles.
- **Physical plant:** poles $-1,-1,-1\pm j\sqrt3$ (fixed), and zeros that move with $\beta$ as tabulated in part (a).

#### (c) Departure directions, sketch, and stability boundary

With $\mu=\sqrt{3\beta}$, the supplied factors give exact roots. Applying the quadratic formula to the first factor,

$$
s^2+(2-\mu)s+4-\mu=0
\quad\Longrightarrow\quad
s=-1+\frac{\mu}{2}\pm\frac{j}{2}\sqrt{12-\mu^2}\qquad(\mu^2<12),
$$

and the second factor gives $s=-1-\mu/2\pm\tfrac{j}{2}\sqrt{12-\mu^2}$.

**Departure directions.** As $\beta$ increases from zero, the imaginary part changes only at second order in $\mu$, while the real part moves by $\pm\mu/2$. Each double start therefore splits into two branches that leave **horizontally**: one at $0^\circ$ (to the right, from the first factor) and one at $180^\circ$ (to the left, from the second factor). The angle rule confirms this. At the upper start, the double zero at $-1$ contributes $2(90^\circ)$, and the double pole at $-1-j\sqrt3$ contributes $2(90^\circ)$, so the 0° condition is $180^\circ-180^\circ-2\theta=0^\circ+360^\circ\ell$, which gives $\theta=0^\circ$ or $180^\circ$.

**Sketch.** For $\beta<4$, every complex root satisfies $|s+1|^2=\mu^2/4+(12-\mu^2)/4=3$, so all four branches move along the circle $|s+1|=\sqrt3$. The first factor's branches move right toward the imaginary axis, and the second factor's branches move left. At $\beta=4$ the branches reach the real axis at $-1+\sqrt3$ and $-1-\sqrt3$ (the supplied values). Thereafter two branches approach the double zero at $-1$, one goes to $+\infty$, and one goes to $-\infty$. These ends agree with the 0° rules: the entire real axis has an even count to its right and is on the locus, and the $n-m=2$ asymptotes lie at $0^\circ$ and $180^\circ$ with centroid $[(-4)-(-2)]/2=-1$.

**Stability boundary.** A quadratic with leading coefficient one is stable exactly when both remaining coefficients are positive. The second factor always is. The first factor requires $2-\mu>0$ and $4-\mu>0$, and the first condition binds:

$$
\mu<2\quad\Longleftrightarrow\quad\boxed{0\leq\beta<\tfrac43}.
$$

At $\beta=4/3$ the first factor is $s^2+2$, so the crossing frequency is $\boxed{\omega=\sqrt2=1.414\ \mathrm{s^{-1}}}$. The physical comparison interval $0.5\leq\beta\leq1.5$ contains this boundary, so the sensor geometry alone, with the same controller, decides whether the loop is stable.

#### (d) Closed-loop roots across the physical interval

Using the formulas from part (c), the upper-half-plane roots are listed below; their conjugates complete the set of four. The damping ratio is $\zeta=-\Re s/|s|$, and the slow pair is the first factor's pair.

| $\beta$ | $\mu$ | Slow pair | $\zeta$ (slow) | Fast pair | $\zeta$ (fast) | Stability |
|---|---|---|---|---|---|---|
| 0.5 | 1.225 | $-0.388\pm1.620j$ | 0.233 | $-1.612\pm1.620j$ | 0.705 | stable |
| 1 | 1.732 | $-0.134\pm1.500j$ | 0.089 | $-1.866\pm1.500j$ | 0.779 | stable, poorly damped |
| 1.2 | 1.897 | $-0.051\pm1.449j$ | 0.035 | $-1.949\pm1.449j$ | 0.802 | stable, very poorly damped |
| 1.5 | 2.121 | $+0.061\pm1.369j$ | $-0.044$ | $-2.061\pm1.369j$ | 0.833 | **unstable** |

These three observations are distinct:

- A **right-half-plane plant zero** is an open-loop property of $G$. It appears for $\beta>1$ regardless of the controller.
- **Poor damping** is a property of the closed-loop poles at this particular gain. The slow pair's damping decreases continuously as $\beta$ increases, from 0.233 at $\beta=0.5$ to 0.089 at $\beta=1$.
- **Instability** occurs only for $\beta>4/3$, when the slow pair crosses the imaginary axis.

The value $\beta=1$ shows that these properties do not switch at the same place. At $\beta=1$ the plant has **no finite zeros at all**, yet the closed loop is already poorly damped ($\zeta=0.089$). At $\beta=1.2$ the plant has a right-half-plane zero, yet the loop is still stable. The characteristic-polynomial coefficients vary smoothly with $\beta$, so nothing special happens to the closed-loop poles when a zero passes through infinity into the right half-plane. A right-half-plane zero does limit how much gain a loop can use, but whether a given gain is unstable is decided by the closed-loop poles.

#### (e) Reduced inertia, $J=0.25$ and $\beta=0.5$

With $J=0.25$ and $\beta=0.5$, the plant is

$$
G=\frac{-0.25s^2+s+3.5}{(s+1)^2(0.25s^2+2s+4)}=\frac{-0.25s^2+s+3.5}{0.25(s+1)^2(s+4)^2}.
$$

The zeros satisfy $s^2-4s-14=0$, so $\boxed{z=2\pm3\sqrt2=+6.243,\ -2.243}$. Because $J<\beta$, the high-frequency gain is negative and one zero is now in the right half-plane, even though $\beta=0.5$. The plant poles also move: the rotational mode changes from $-1\pm j\sqrt3$ to a double pole at $-4$.

With $D_c=3$, multiplying the characteristic polynomial by 4 gives $s^4+10s^3+30s^2+52s+58$, whose roots are

$$
s=-6.330,\quad -2.436,\quad -0.617\pm1.839j\qquad(\zeta=0.318,\ \omega_n=1.939\ \mathrm{s^{-1}}).
$$

| Case | Plant zeros | Plant poles | Slow-pair $\zeta$ | Stable? |
|---|---|---|---|---|
| $J=1$, $\beta=0.5$ | $-1\pm2.449j$ | $-1,-1,-1\pm1.732j$ | 0.233 | yes |
| $J=0.25$, $\beta=0.5$ | $+6.243$, $-2.243$ | $-1,-1,-4,-4$ | 0.318 | yes |

Both closed loops are stable, and the slow pair is actually better damped with the smaller inertia, even though a right-half-plane zero has appeared. The change in damping cannot be attributed to the zero alone because $J$ appears in **both** the numerator and the denominator of $G$. Reducing $J$ moved the rotational poles far to the left and changed the numerator's coefficients at the same time, so the closed-loop poles reflect all of these changes together.

#### (f) MATLAB geometry-parameter locus

![Geometry-parameter locus of L0beta = -3(s+1)^2/(s^2+2s+4)^2 with equal axis scales. Four branches leave the double starts at -1 plus or minus j root 3 horizontally and move along the circle of radius root 3 about -1. The physical interval 0.5 to 1.5 is highlighted, roots at beta = 0.5, 1, 1.2, and 1.5 are marked, and the crossing at plus or minus j root 2 for beta = 4/3 is marked.](ps5-answers-figures/problem-3-locus.png)

*Figure 3. Problem 3 geometry-parameter locus in $\beta$, with $D_c=3$ and $J=1$.*

The plot is generated from `L0beta = -3*(s+1)^2/(s^2+2*s+4)^2`, keeping the negative multiplier. Calling `rlocus` on the physical loop $3G$ would vary the controller gain instead of the geometry and would answer a different question.

---

### Problem #4: Shared PID Gain and Measurement-Noise Filtering

This problem uses two different parameter loci for the same servo: first in the shared PID gain $\lambda$, and then in the filter pole $p$ with $\lambda$ fixed. The second half connects the filter locus to the measured noise and transient tradeoff.

#### (a) Gain locus in $\lambda$

The characteristic equation $1+\lambda D_0G=0$ becomes, after multiplying by $s^2(s+1)$,

$$
s^2(s+1)+\lambda(5s^2+8s+4)=s^3+(1+5\lambda)s^2+8\lambda s+4\lambda=0,
$$

$$
\boxed{1+\lambda L_{0,\lambda}(s)=0,\qquad L_{0,\lambda}(s)=\frac{5s^2+8s+4}{s^2(s+1)}=5\,\frac{s^2+1.6s+0.8}{s^2(s+1)}.}
$$

- **Starts:** $s=0$ (multiplicity two: the plant and controller integrators) and $s=-1$. **Finite endpoints:** the PID zeros $s=-0.8\pm0.4j$. Three branches, one going to infinity.
- **Real-axis portion:** $s\leq-1$ (three poles to the right). The interval $-1<s<0$ has two poles to its right and is not on the locus.
- **Asymptote and centroid:** one asymptote at $180^\circ$ with $\sigma_a=[(0+0-1)-(-1.6)]/1=+0.6$. By the single-asymptote hint with $c=5$, the escaping root satisfies $s\approx0.6-5\lambda$, so it moves left for large $\lambda$.
- **Departure from the double origin:** the vectors from the zeros to the origin have angles $\pm26.57^\circ$, which cancel, and the pole at $-1$ contributes $0^\circ$. The angle condition $0-2\theta-0=180^\circ+360^\circ\ell$ gives $\boxed{\theta=\pm90^\circ}$, so the two branches leave the origin vertically into the left half-plane. (Optional: the arrival angle at $-0.8+0.4j$ is $180^\circ+2(153.43^\circ)+63.43^\circ-90^\circ\equiv100.3^\circ$.)

The sketch has the two origin branches leaving vertically and curving left to end at the complex zeros, while the third branch leaves $-1$ and moves left along the real axis to $-\infty$.

**Stable range.** The Routh first column is

$$
1,\qquad 1+5\lambda,\qquad \frac{(1+5\lambda)(8\lambda)-4\lambda}{1+5\lambda}=\frac{4\lambda(10\lambda+1)}{5\lambda+1},\qquad 4\lambda,
$$

and every entry is positive for every $\lambda>0$. The closed loop is stable for $\boxed{\text{all }\lambda>0}$; at $\lambda=0$ the double pole at the origin makes it unstable. In MATLAB, keep the factor 5: `L0lam = tf([5 8 4],[1 1 0 0])`.

#### (b) Gain comparison and selection

| $\lambda$ | Closed-loop poles | Overshoot | 1% settling time | 10–90% rise time | Meets both specs? |
|---|---|---|---|---|---|
| 0.25 | $-1.305$, $-0.473\pm0.737j$ | 24.8% | 8.67 s | 0.94 s | no |
| 0.5 | $-2.000$, $-0.750\pm0.661j$ | 15.8% | 4.25 s | 0.58 s | no (both missed) |
| **1** | $-4.383$, $-0.809\pm0.509j$ | **9.31%** | **3.68 s** | 0.34 s | **yes** |

![Gain locus of L0lambda with the closed-loop poles at lambda = 0.25, 0.5, and 1 marked. The origin branches loop left toward the PID zeros at -0.8 plus or minus 0.4j, and the real branch moves left from -1.](ps5-answers-figures/problem-4-gain-locus.png)

*Figure 4. Problem 4 gain locus with the three candidate gains marked.*

![Noise-free unit-step responses for lambda = 0.25, 0.5, and 1 with the 1% band. Overshoot decreases from 24.8% to 9.3% and settling time decreases from 8.67 s to 3.68 s as lambda increases.](ps5-answers-figures/problem-4-gain-steps.png)

*Figure 5. Unfiltered step responses for the three gains.*

The selected gain is $\boxed{\lambda=1}$, so $(k_P,k_I,k_D)=(8,4,5)$; it is the only candidate that meets both limits. Increasing $\lambda$ drives the complex pair toward the PID zeros at $-0.8\pm0.4j$ and the real pole to the left. At $\lambda=1$ the complex pair has $\zeta=0.846$, so most of the 9.3% overshoot comes from the zeros, not from that pair. The helper reports a true-output error standard deviation of 0.00222 for this setting, matching the value quoted in the assignment.

#### (c) Filter-parameter Evans form and stable range

With $D_{c,p}=\lambda D_0F_p$, the characteristic equation is

$$
1+\lambda\frac{b(s)}{s}\cdot\frac{p}{s+p}\cdot\frac{1}{s(s+1)}=0 .
$$

Multiplying by $s^2(s+1)(s+p)=a(s)(s+p)$ and collecting the terms in $p$ gives

$$
a(s)(s+p)+\lambda p\,b(s)=s\,a(s)+p\left[a(s)+\lambda b(s)\right]=0,
$$

$$
\boxed{1+pL_{0,p}(s)=0,\qquad L_{0,p}(s)=\frac{a(s)+\lambda b(s)}{s\,a(s)}=\frac{s^3+(1+5\lambda)s^2+8\lambda s+4\lambda}{s^3(s+1)}.}
$$

For the selected gain $\lambda=1$,

$$
L_{0,p}=\frac{s^3+6s^2+8s+4}{s^3(s+1)},\qquad
P(s,p)=s^4+(1+p)s^3+6ps^2+8ps+4p .
$$

The Routh array is

| Row | | | |
|---|---|---|---|
| $s^4$ | $1$ | $6p$ | $4p$ |
| $s^3$ | $1+p$ | $8p$ | |
| $s^2$ | $\dfrac{(1+p)6p-8p}{1+p}=\dfrac{2p(3p-1)}{1+p}$ | $4p$ | |
| $s^1$ | $8p-\dfrac{4p(1+p)^2}{2p(3p-1)}=\dfrac{2(11p^2-6p-1)}{3p-1}$ | | |
| $s^0$ | $4p$ | | |

Stability requires $p>0$, $p>1/3$, and $11p^2-6p-1>0$. The last quadratic has the positive root $(3+2\sqrt5)/11$, which exceeds $1/3$, so

$$
\boxed{p>p^*=\frac{3+2\sqrt5}{11}=0.6793\ \mathrm{s^{-1}}}.
$$

At $p=p^*$ the $s^1$ row vanishes, and the $s^3$ row's auxiliary polynomial $(1+p^*)s^3+8p^*s$ gives

$$
\omega^2=\frac{8p^*}{1+p^*}=1+\sqrt5
\quad\Longrightarrow\quad
\boxed{s=\pm j\sqrt{1+\sqrt5}=\pm j1.799\ \mathrm{s^{-1}}}.
$$

The $s^2$ row gives the same value, $2(1+p^*)/(3p^*-1)=1+\sqrt5$. A filter pole slower than about $0.68\ \mathrm{s^{-1}}$ adds enough phase lag to destabilize the loop. The limit $p\to0$ is only an endpoint of the locus, since the filter would then block the controller entirely.

#### (d) Filter-parameter locus

- **Starts ($p=0$):** $s=0$ with multiplicity three (the plant integrator, the controller integrator, and the filter pole, which sits at the origin when $p=0$) and $s=-1$ (the plant pole).
- **Finite endpoints ($p\to\infty$):** the zeros of $L_{0,p}$, $s=-4.383$ and $s=-0.809\pm0.509j$. These are exactly the **unfiltered closed-loop poles** at $\lambda=1$ from part (b): as $p\to\infty$ the filter becomes $F_p\to1$ and the loop returns to the unfiltered design.
- **Real-axis portions:** $-1\leq s\leq0$ (three poles to the right) and $s\leq-4.383$ (five to the right).
- **Asymptote:** one, at $180^\circ$, with centroid $\sigma_a=[-1-(-6)]/1=+5=5\lambda$. By the single-asymptote hint, the escaping root is $s\approx5-p$; physically, this is the filter's own pole, which moves to $-\infty$ as the filter becomes faster.
- **Departure from the triple origin:** the zeros contribute angles that cancel (the real zero gives $0^\circ$ and the complex pair gives $\pm32.2^\circ$), and the pole at $-1$ gives $0^\circ$. The condition $-3\theta=180^\circ+360^\circ\ell$ gives $\boxed{\theta=180^\circ,\ \pm60^\circ}$. Two branches therefore leave the origin into the right half-plane, which is why small $p$ is unstable.

**Branch connections.** Using the supplied multiple-root points and the crossing from part (c):

1. The $180^\circ$ branch from the origin and the branch from $-1$ meet at the **breakaway** $s=-0.774$ ($p=0.112$), leave the real axis vertically, and become the slow pair that ends at $-0.809\pm0.509j$.
2. The $\pm60^\circ$ branches curve back, cross the imaginary axis at $\pm j1.799$ when $p=0.679$, and sweep through the left half-plane as a fast complex pair (for example, $-3.68\pm4.64j$ at $p=8$).
3. This fast pair reaches the real axis at the **break-in** $s=-9.063$ ($p=18.75$). Afterward, one root moves right to the zero at $-4.383$, and the other moves left along the asymptote to $-\infty$.

Rule 5 gives vertical departure at the breakaway and vertical arrival at the break-in, with real-axis travel on either side.

![Filter-parameter locus of L0p = (s^3+6s^2+8s+4)/(s^3(s+1)) for lambda = 1, in a full view and a view zoomed to -1.5 to 0.5 by -2.5 to 2.5. Two branches leave the triple origin at plus and minus 60 degrees, cross the imaginary axis at plus or minus j1.799 when p = 0.679, sweep around a large loop, and break in at -9.063. The breakaway at -0.774 joins the branches from the origin and -1, which end at -0.809 plus or minus 0.509j. Poles at p = 8, 12, and 20 are marked.](ps5-answers-figures/problem-4-filter-locus.png)

*Figure 6. Problem 4 filter-parameter locus in $p$ with $\lambda=1$: full view (left) and zoomed view (right).*

#### (e) Filter comparison

| Setting | Closed-loop poles | Overshoot | 1% settling | Error std. dev. | Meets 15% and 4 s? |
|---|---|---|---|---|---|
| Unfiltered | $-4.383$, $-0.809\pm0.509j$ | 9.31% | 3.68 s | 0.002223 | baseline |
| $p=8$ | $-3.683\pm4.635j$, $-0.817\pm0.495j$ | 21.35% | 3.49 s | 0.000589 | **no** (overshoot) |
| $p=12$ | $-5.686\pm4.499j$, $-0.814\pm0.500j$ | 14.20% | 3.55 s | 0.000855 | yes |
| $p=20$ | $-12.186$, $-7.190$, $-0.812\pm0.504j$ | 10.67% | 3.60 s | 0.001271 | yes |

![Top panel: noise-free unit-step responses for the unfiltered controller and p = 8, 12, and 20, with the 1% band. Overshoot is 9.3%, 21.4%, 14.2%, and 10.7%. Bottom panel: true noisy output in the retained interval, starting at 20 s, with standard deviations 0.00222, 0.00059, 0.00085, and 0.00127.](ps5-answers-figures/problem-4-filter-comparison.png)

*Figure 7. Noise-free steps (top) and true noisy outputs in the retained interval $20\leq t<60$ s (bottom; the first 10 s of the interval are shown for legibility).*

**Why the first 20 s are discarded.** Across all four settings, the slowest closed-loop poles have real parts no larger than $-0.808\ \mathrm{s^{-1}}$. That is the slow pair near $-0.81\pm0.50j$, and every other pole decays faster. Every transient term, including the start-up of the noise response from zero initial states, therefore decays at least as fast as $e^{-0.808t}$. At $t=20$ s this envelope is $e^{-16.2}\approx9\times10^{-8}$. The helper confirms this: the largest noise-free tail error in the retained interval is between $1.8\times10^{-8}$ and $2.6\times10^{-8}$, more than four orders of magnitude below the noise standard deviations of $6\times10^{-4}$ to $2\times10^{-3}$. The standard deviations therefore measure noise alone. The mean errors, all below $10^{-9}$, are consistent with this, but a small mean by itself would not prove that the transient had decayed, because an oscillating transient can average to nearly zero.

**Filter choice.** The $p=8$ filter gives the least jitter (0.000589, a 74% reduction) but fails the overshoot limit with 21.4%. Of the two filters that meet both limits, $\boxed{p=12\ \mathrm{s^{-1}}}$ has the lower error standard deviation: 0.000855, a 62% reduction from the unfiltered 0.002223, with 14.2% overshoot and 3.55 s settling. Its overshoot margin is only 0.8 percentage points, however. If the model or the actuator is uncertain, $p=20$ is a defensible alternative: it keeps 4.3 points of overshoot margin but reduces the jitter by only 43% (0.001271). Either choice earns credit when it is justified this way; a value between 12 and 20 would trade between the two.

**Which pair changes below the break-in.** Below the break-in at $p=18.75$, the fast pair that crossed the imaginary axis at $p=0.679$ remains complex and becomes less damped as $p$ decreases ($\zeta=0.784$ at $p=12$, $0.622$ at $p=8$), while the slow pair barely moves ($\zeta\approx0.85$ throughout), so it is the fast complex pair that adds the larger early peak seen in the full step response.

---

### Sources

These are original course exercises. The construction rules follow Franklin, Powell, and Emami-Naeini, *Feedback Control of Dynamic Systems*, 8th edition, §§5.1–5.2, checked against the 7th edition, and the break-point method follows Nise, *Control Systems Engineering*, 7th edition, §8.5 and Example 8.3.
