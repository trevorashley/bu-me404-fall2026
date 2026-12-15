# ME404: Dynamics and Control of Mechanical Systems, Fall 2026
## Final Exam Study Guide — Solutions

Every symbolic identity and numerical value below has been verified with [final-study-guide-answers-check.py](final-study-guide-answers-check.py). All calculations are arranged so they can be completed by hand without a calculator using the [Final Exam Formula Sheet](formula-sheet.md).

---

### Problem #1: Short-Answer Pool

**(a)**
- **Two capabilities feedback provides:** (1) disturbance rejection and reduced sensitivity to plant-parameter uncertainty; (2) the ability to stabilize an open-loop unstable plant or reshape its closed-loop pole locations (transient speed and damping).
- **Two costs or limitations:** (1) sensor hardware cost and measurement noise injected directly into the control loop; (2) the risk of feedback-induced instability if gain or phase lag is too large. (A third cost is lost gain: the closed-loop gain $G/(1+GH)$ is smaller than the open-loop gain $G$, so more actuator effort or forward gain is needed.)
- **Linearization:** A Taylor-series linearization drops quadratic and higher-order terms in the perturbation ($\delta\theta^2$, etc.), so it remains accurate only while excursions stay small enough that those dropped terms are negligible compared with the linear terms.

**(b)**
- **Hypothesis:** The Final Value Theorem $\lim_{t\to\infty}y(t)=\lim_{s\to0}sY(s)$ applies if and only if **every pole of $sY(s)$ lies strictly in the open left half-plane** ($\Re s<0$).
- **Evaluation:** For $Y(s)=\dfrac{4}{s(s^2+4)}$, the formal limit $\lim_{s\to0}sY(s)=\lim_{s\to0}\dfrac{4}{s^2+4}=1$ exists.
- **Why it fails and actual behavior:** $sY(s)=\dfrac{4}{s^2+4}$ has poles on the imaginary axis at $s=\pm j2$ (not strictly in the open LHP). Inverting gives $Y(s)=\dfrac{1}{s}-\dfrac{s}{s^2+4}$, so $y(t)=1-\cos(2t)$ for $t\ge0$, which oscillates indefinitely between $0$ and $2$ and has no final value ($1$ is merely its time average).

**(c)**
1. Moving the poles radially from $-2\pm2j$ to $-4\pm4j$ **doubles** both $\sigma$ ($2\to4$) and $\omega_n$ ($2\sqrt{2}\to4\sqrt{2}$) while keeping the pole angle $\theta=45^\circ$ and damping ratio $\zeta=\sigma/\omega_n=1/\sqrt{2}$ **unchanged**. Therefore:
   - $t_r\simeq1.8/\omega_n$ is **halved** (faster rise);
   - $M_p=e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ is **unchanged** ($\approx4.3\%$, since $\zeta$ is unchanged);
   - $t_s\simeq4.6/\sigma$ is **halved** (twice as fast to settle).
2. For a zero-free second-order system starting from rest, $y_0(0)=0$ and $\dot y_0(0^+)=0$, while $\dot y_0(t)$ grows immediately positive as $y_0(t)$ begins to rise. Because $y(t)=y_0(t)-\frac{1}{4}\dot y_0(t)$ subtracts a positive derivative term that grows faster than $y_0(t)$ itself near $t=0^+$ (specifically, $\dot y(0^+)=-\frac{1}{4}\ddot y_0(0^+)<0$), the step response initially dips below zero (undershoot).

**(d)**
- **Identity:** $S(s)+\mathcal{T}(s)=1$ for all $s$, where $S=1/(1+L)$ and $\mathcal{T}=L/(1+L)$.
- **Fundamental conflict:** Rejecting output disturbances requires $|S(j\omega)|\ll1$, whereas attenuating sensor noise requires $|\mathcal{T}(j\omega)|\ll1$. Because $S(j\omega)+\mathcal{T}(j\omega)=1$, the triangle inequality gives $|S(j\omega)|+|\mathcal{T}(j\omega)|\ge1$, so both cannot be made small at the same frequency.
- **Frequency separation:** Practical loops make $|L(j\omega)|\gg1$ at low frequencies (so $|S|\ll1$, $|\mathcal{T}|\approx1$, tracking commands and rejecting slow disturbances) and roll off $|L(j\omega)|\ll1$ at high frequencies (so $|\mathcal{T}|\ll1$, $|S|\approx1$, rejecting high-frequency sensor noise).

**(e)**
- For reference tracking ($W=0$), $L(s)=D_cG=\dfrac{K}{s(s+5)}$ contains one integrator, so the loop is Type 1 with respect to $R$ and has zero steady-state step error.
- For a plant-input disturbance ($R=0$), $\dfrac{E}{W}=-\dfrac{Y}{W}=-\dfrac{G}{1+D_cG}=\dfrac{-1}{s^2+5s+K}$, which has **no zero at $s=0$** (Type 0 with respect to $W$, leaving $e_{ss}=-1/K$). Physically, the plant's integrator sits *downstream* of where $W$ enters, so it integrates $u+w$ together and cannot hold $e=0$ against a constant $w$.
- **Smallest controller change:** Add integral action to $D_c(s)$—that is, use PI control $D_c(s)=K+\dfrac{k_I}{s}$—placing an integrator upstream of the disturbance entry.

**(f)**
- **Angle condition:** $\arg L_0(s)=\sum_i\angle(s-z_i)-\sum_i\angle(s-p_i)=180^\circ+360^\circ k$ ($k\in\mathbb{Z}$).
- **Magnitude condition:** $K=\dfrac{1}{|L_0(s)|}=\dfrac{\prod_i|s-p_i|}{\prod_i|s-z_i|}$.
- **Roles:** Because $K>0$ scales $L_0(s)$ without changing its phase, $1+KL_0(s)=0\iff L_0(s)=-1/K$ holds for *some* positive $K$ if and only if $L_0(s)$ is negative real (angle $180^\circ$ mod $360^\circ$). Once a point $s$ passes the angle condition, the magnitude condition uniquely supplies the positive gain $K$ that puts a closed-loop pole there.

**(g)**
- For $L_0(s)=\dfrac{1}{s(s+2)(s+4)}$: $n=3$, $m=0$, so $n-m=3$ asymptotes at $\phi_l=60^\circ,180^\circ,300^\circ$ ($\pm60^\circ,180^\circ$) and centroid $\sigma_a=\dfrac{0-2-4}{3}=-2$.
- **(i) Multiply by $(s+3)$:** $n-m$ drops from $3$ to $2$; asymptote angles change to $\pm90^\circ$ (vertical, never entering the RHP); centroid shifts right to $\sigma_a=\dfrac{-6-(-3)}{2}=-\dfrac{3}{2}$.
- **(ii) Multiply by $1/(s+6)$:** $n-m$ rises from $3$ to $4$; asymptote angles change to $\pm45^\circ,\pm135^\circ$ (the $\pm45^\circ$ pair leans farther toward the RHP than the original $\pm60^\circ$ pair); centroid shifts left to $\sigma_a=\dfrac{-6-6}{4}=-3$.
- **High-gain stability:** Adding the **LHP zero** improves high-gain stability because the asymptotes swing from $\pm60^\circ$ (which cross into the RHP) to $\pm90^\circ$ (staying in the LHP along $\sigma=-3/2$).

**(h)**
- Writing $a(s)=s^n+a_{n-1}s^{n-1}+\dots+a_0$ and $b(s)=s^m+\dots+b_0$, the closed-loop characteristic polynomial is $a(s)+Kb(s)=s^n+a_{n-1}s^{n-1}+\dots$. Because $n-m\ge2$, $Kb(s)$ has degree at most $n-2$ and cannot change the $s^{n-1}$ coefficient $a_{n-1}$. By Vieta's formula, the sum of all $n$ closed-loop poles equals $-a_{n-1}=\sum p_i$ for every $K$.
- In a three-pole all-pole system, if increasing $K$ drives one real pole far to the left ($\text{Re}\to-\infty$), the remaining two poles must move to the **right** so the sum stays constant—eventually crossing into the RHP and destabilizing the loop.

**(i)**
- Both controllers add positive phase at a desired upper-half-plane pole $s_d$. The PD controller adds $\angle(s_d+z)>0$. The lead compensator adds the net angle $\angle(s_d+z)-\angle(s_d+p)>0$: because $z<p$, the zero at $-z$ lies to the right of the pole at $-p$, so the vector from $-z$ to $s_d$ makes the larger angle with the positive real axis. This positive phase pulls the root locus leftward to raise damping and speed.
- **Two practical reasons for the pole at $-p$:** (1) an ideal PD controller is improper ($|K(j\omega+z)|\to\infty$ as $\omega\to\infty$), so it cannot be built exactly without a roll-off pole; (2) bounding the high-frequency gain to $|D_{\text{lead}}(j\infty)|=K$ prevents unbounded amplification of high-frequency sensor noise and actuator saturation.

**(j)**
- **System type:** A lag compensator $D_{\text{lag}}(s)=\dfrac{s+z}{s+p}$ ($0<p<z$) leaves the system type unchanged and multiplies the existing error constant ($K_p$ or $K_v$) by the finite factor $z/p>1$. A PI controller moves the pole to $s=0$, **increasing system type by 1** and driving steady-state error to zero for the next polynomial input order.
- **Slow-pole visibility:** In $Y/R$, the compensator zero at $-z$ sits directly next to the slow closed-loop pole near $-z$, causing near pole–zero cancellation and a tiny residue. In the plant-input disturbance path $Y/W=\dfrac{G}{1+D_cG}$, the controller zero enters only the *denominator* (not the numerator), so there is no cancellation and the slow exponential mode of the closed-loop pole near $-z$ appears with a large residue (see Problem #7(b)).

**(k)**
- **Equal magnitudes:** $|1+j\omega/a|=\sqrt{1+(\omega/a)^2}=|1-j\omega/a|$, so $|G_1(j\omega)|=|G_2(j\omega)|=\dfrac{\sqrt{1+(\omega/a)^2}}{\sqrt{1+(\omega/b)^2}}$ for all $\omega\ge0$.
- **High-frequency phase:** As $\omega\to\infty$, $\arg(1+j\omega/a)\to+90^\circ$ while $\arg(1-j\omega/a)\to-90^\circ$ (and $\arg(1+j\omega/b)\to+90^\circ$). Thus $\arg G_1(j\omega)\to+90^\circ-90^\circ=0^\circ$, whereas $\arg G_2(j\omega)\to-90^\circ-90^\circ=-180^\circ$.
- **Bode's gain–phase relationship:** The slope rule $\arg G\approx90n^\circ$ holds only for **minimum-phase** systems (all poles and zeros strictly in the LHP, positive DC gain). $G_2$ is nonminimum-phase because of its RHP zero at $s=+a$; its high-frequency magnitude slope is $n=0$, which correctly predicts $0^\circ$ for $G_1$ but misses the $-180^\circ$ phase lag of $G_2$.

**(l)**
- A low-frequency slope of $-20\text{ dB/decade}$ means $|L(j\omega)|\approx K_v/\omega$, so the loop is **Type 1**.
- At $\omega=0.1\ \mathrm{rad/s}$, $+20\text{ dB}$ corresponds to linear magnitude $|L(j0.1)|=10^{20/20}=10$. Therefore $K_v=\omega|L(j\omega)|=0.1\times10=1\ \mathrm{s}^{-1}$.
- **Steady-state errors:** unit step $e_{ss,\text{step}}=0$; unit ramp $e_{ss,\text{ramp}}=1/K_v=1$.

**(m)**
- The argument principle requires the contour to avoid any pole or zero of $1+L(s)$, and $L(s)$ has a pole directly at $s=0$. Indenting rightward into the RHP on a tiny semicircle $s=\epsilon e^{j\theta}$ ($\theta:-\pi/2\to+\pi/2$) avoids the pole while keeping it **outside** the enclosed RHP region.
- Because the pole at $s=0$ lies outside the indented contour, it is **not** counted in $P$ (here $P=0$).
- On the small arc, $L(s)\approx K/s=K\epsilon^{-1}e^{-j\theta}$; as $\theta$ sweeps $+\pi$ radians from $-\pi/2$ to $+\pi/2$, the image sweeps a large semicircle of radius $K/\epsilon\to\infty$ **clockwise** by $\pi$ radians ($180^\circ$), from $+j\infty$ through $+\infty$ to $-j\infty$.

**(n)**
Two distinct reasons:
1. **Nominal stability (open-loop RHP poles):** If $P>0$ (or for a conditionally stable loop), positive GM and PM readings on a Bode plot do not verify that $Z=P+N=0$; an independent Nyquist or Routh stability check is required.
2. **Vector margin / simultaneous gain–phase vulnerability:** GM measures only radial distance along $-180^\circ$ and PM measures only angular distance along the unit circle. A Nyquist curve can pass dangerously close to $-1$ between $\omega_c$ and $\omega_{pc}$ (small vector margin $d_v=\min_\omega|1+L(j\omega)|$), leaving poor robustness to simultaneous gain and phase perturbations (or resonant peaking).

**(o)**
- **Why $M_r=1$ does not imply $M_p=0$:** $M_r$ measures the maximum steady-state amplitude ratio to a *single-frequency* sinusoid, which reaches its DC floor $M_r=1$ at $\zeta=1/\sqrt{2}\approx0.707$. A step input excites a broad spectrum of frequencies simultaneously, and its overshoot $M_p$ does not vanish until critical damping $\zeta=1$ (no oscillatory complex poles).
- **Benefit of larger $\omega_{BW}$:** Faster command tracking (shorter rise time) and wider frequency range of tracking/disturbance rejection.
- **Drawback of larger $\omega_{BW}$:** Greater transmission of high-frequency sensor noise to the plant output ($Y=\mathcal{T}R-\mathcal{T}V$) and larger actuator effort (risking saturation or exciting unmodeled high-frequency structural modes).

---

### Problem #2: Linearization, Block Diagrams, and Routh Stability of a Single-Link Robotic Arm

**(a)** Setting $\ddot\theta=\dot\theta=0$ in $\ddot\theta+2\dot\theta-3\sin\theta=\tau$ gives $\tau_0=-3\sin\theta_0$.
- At $\theta_0=0$: $\tau_0=0\ \mathrm{N\cdot m}$.
- At $\theta_0=\pi/6$: $\tau_0=-3\sin(\pi/6)=-\dfrac{3}{2}\ \mathrm{N\cdot m}$ (a holding torque opposing gravity's tendency to pull the link further down).

Linearizing about $\theta_0=0$: write $\theta=\delta\theta$, $\tau=\delta\tau$, and $\sin(\delta\theta)\approx\delta\theta$:

$$
\delta\ddot\theta+2\delta\dot\theta-3\delta\theta=\delta\tau.
$$

Taking the Laplace transform with zero initial conditions gives $(s^2+2s-3)\Delta\Theta(s)=\Delta T(s)$, so

$$
G(s)=\frac{\Delta\Theta(s)}{\Delta T(s)}=\frac{1}{s^2+2s-3}=\frac{1}{(s-1)(s+3)}.
$$

The open-loop poles are $p_1=+1\ \mathrm{s}^{-1}$ and $p_2=-3\ \mathrm{s}^{-1}$. Because $p_1=+1>0$ lies in the RHP, the upright arm is open-loop unstable: any small angular tilt creates a gravitational torque in the *same* direction as the tilt, causing the arm to fall away exponentially at rate $e^{+t}$.

**(b)** *(Backup: $G(s)=\dfrac{1}{s^2+s-6}$, $D_c(s)=K_P+K_Ds$, disturbance $W$ at plant input.)*

Block diagram signal flow: $E=R-\Theta$, $U=D_cE$, plant input $=U+W$, output $\Theta=G(U+W)$. Solving for $\Theta$:

$$
\Theta=G\bigl(D_c(R-\Theta)+W\bigr)\implies (1+D_cG)\Theta=D_cGR+GW.
$$

Substituting $G=\dfrac{1}{s^2+s-6}$ and $D_c=K_P+K_Ds$:

$$
\mathcal{T}(s)=\frac{\Theta(s)}{R(s)}=\frac{D_cG}{1+D_cG}=\frac{K_Ds+K_P}{s^2+(1+K_D)s+(K_P-6)},
\qquad
\frac{\Theta(s)}{W(s)}=\frac{G}{1+D_cG}=\frac{1}{s^2+(1+K_D)s+(K_P-6)}.
$$

For a monic quadratic $s^2+a_1s+a_0$, all roots lie in the open LHP iff $a_1>0$ and $a_0>0$:

$$
1+K_D>0 \iff K_D>-1,
\qquad\text{and}\qquad
K_P-6>0 \iff K_P>6.
$$

**(c)** *(Backup: $p(s)=s^3+(3+K_D)s^2+(K_P-2)s+K_I$.)*

Routh array:

$$
\begin{array}{c|cc}
s^3 & 1 & K_P-2 \\
s^2 & 3+K_D & K_I \\
s^1 & \dfrac{(3+K_D)(K_P-2)-K_I}{3+K_D} & 0 \\
s^0 & K_I &
\end{array}
$$

Every first-column entry is strictly positive if and only if:

$$
3+K_D>0\;(K_D>-3),\qquad K_I>0,\qquad (3+K_D)(K_P-2)>K_I.
$$

*(Note that $(3+K_D)(K_P-2)>K_I>0$ automatically implies $K_P>2$.)*

**Undamped upright pendulum under pure P control:** With $b=0$ and $\tau=-K_P\theta$, the closed-loop equation is $J\ddot\theta+(K_P-mg\ell)\theta=0$, whose characteristic equation $Js^2+(K_P-mg\ell)=0$ has no $s^1$ damping term. Even when $K_P>mg\ell$ provides a net restoring torque, the poles lie strictly on the imaginary axis at $s=\pm j\sqrt{(K_P-mg\ell)/J}$—the arm oscillates indefinitely without decaying. Derivative action (or physical damping) is required to dissipate energy and move the poles into the open LHP.

**(d)** *(Backup: $E/R=\dfrac{s(s^2+5s+2)}{s^3+5s^2+8s+4}$, $E/W=\dfrac{-s}{s^3+5s^2+8s+4}$.)*

Factoring the denominator: $s^3+5s^2+8s+4=(s+1)(s^2+4s+4)=(s+1)(s+2)^2$. All poles ($-1,-2,-2$) lie strictly in the open LHP, so the closed loop is asymptotically stable and the FVT applies.

- **Reference ($E/R$):** One zero at $s=0 \implies$ **Type 1** with respect to $R$.
  - (i) Unit step ($R=1/s$): $e_{ss}=\lim_{s\to0}s\cdot\frac{E}{R}\cdot\frac{1}{s}=0$.
  - (ii) Unit ramp ($R=1/s^2$): $e_{ss}=\lim_{s\to0}s\cdot\frac{E}{R}\cdot\frac{1}{s^2}=\dfrac{2}{4}=\dfrac{1}{2}$.
- **Disturbance ($E/W$):** One zero at $s=0 \implies$ **Type 1** with respect to $W$.
  - (iii) Constant disturbance $w=2\cdot1(t)$ ($W=2/s$): $e_{ss}=\lim_{s\to0}s\cdot\frac{E}{W}\cdot\frac{2}{s}=0$.
  - (iv) Unit-ramp disturbance $w=t$ ($W=1/s^2$): $e_{ss}=\lim_{s\to0}s\cdot\frac{E}{W}\cdot\frac{1}{s^2}=\dfrac{-1}{4}=-\dfrac{1}{4}$.

---

### Problem #3: Laplace Initial-Value Solution, Pole-Zero Response, and Feedback Sensitivity

**(a)**
1. **Predict:** Homogeneous equation $s^2+4s+8=(s+2)^2+2^2=0$ has **natural poles** at $s=-2\pm2j$ (strictly in the LHP, so the natural response is a decaying oscillation $e^{-2t}$). The step forcing $8\cdot1(t)$ introduces a **forcing pole** at $s=0$ (constant steady-state response).
2. **Solve:** Taking the unilateral Laplace transform with $y(0^-)=0$, $\dot y(0^-)=2$:
   $$
   \bigl(s^2Y-s\cdot0-2\bigr)+4\bigl(sY-0\bigr)+8Y=\frac{8}{s}
   \implies (s^2+4s+8)Y(s)=2+\frac{8}{s}=\frac{2s+8}{s}.
   $$
   Partial-fraction expansion:
   $$
   Y(s)=\frac{2s+8}{s(s^2+4s+8)}=\frac{A}{s}+\frac{Bs+C}{s^2+4s+8}.
   $$
   Cover-up gives $A=\left.\dfrac{2s+8}{s^2+4s+8}\right|_{s=0}=1$. Clearing denominators:
   $$
   2s+8=(s^2+4s+8)+s(Bs+C)=(1+B)s^2+(4+C)s+8 \implies B=-1,\ C=-2.
   $$
   Completing the square on the quadratic denominator:
   $$
   Y(s)=\frac{1}{s}-\frac{s+2}{(s+2)^2+2^2}
   \implies
   y(t)=1-e^{-2t}\cos(2t),\qquad t\ge0.
   $$
3. **Verify:**
   - Initial conditions: $y(0^+)=1-e^0\cos0=0$ (matches); $\dot y(t)=2e^{-2t}\cos(2t)+2e^{-2t}\sin(2t)$, so $\dot y(0^+)=2$ (matches).
   - FVT: $sY(s)=\dfrac{2s+8}{s^2+4s+8}$ has poles at $-2\pm2j$, strictly in the open LHP, so FVT applies: $\lim_{s\to0}sY(s)=8/8=1$, matching $\lim_{t\to\infty}(1-e^{-2t}\cos2t)=1$.

**(b)**
1. **$H_1$ and $H_2$:**
   - $H_1(s)=\dfrac{16}{s^2+4s+16}$: $\omega_n=4\ \mathrm{rad/s}$, $2\zeta\omega_n=4\implies\sigma=2\ \mathrm{s}^{-1}$, $\zeta=2/4=1/2$. From the formula sheet: $M_p=e^{-\pi/\sqrt{3}}\approx16\%$ (exact expression; $\zeta/\sqrt{1-\zeta^2}=1/\sqrt{3}$), $t_r\simeq1.8/4=0.45\ \mathrm{s}$, $t_s\simeq4.6/2=2.3\ \mathrm{s}$.
   - $H_2(s)=\dfrac{8}{s^2+4s+8}$: $\omega_n=\sqrt{8}=2\sqrt{2}\ \mathrm{rad/s}$, $\sigma=2\ \mathrm{s}^{-1}$, $\zeta=2/(2\sqrt{2})=1/\sqrt{2}\approx0.707$. From the formula sheet: $M_p=e^{-\pi}\approx4.3\%$ (exact), $t_r\simeq1.8/(2\sqrt{2})\approx0.64\ \mathrm{s}$, $t_s\simeq4.6/2=2.3\ \mathrm{s}$.
   - **Comparison:** Both share the same decay rate $\sigma=2\ \mathrm{s}^{-1}$, so their 1% envelope settling times $4.6/\sigma=2.3\ \mathrm{s}$ match. However, $H_2$ has smaller $\omega_n$ (slower rise) and larger $\zeta$ (much smaller overshoot).
2. **$H_3$, $H_4$, and $H_5$** (unit-step response has $Y(s)=H_i(s)/s$; velocity transform is $sY(s)-y(0^+)=H_i(s)$, since $y(0^+)=\lim_{s\to\infty}H_i(s)=0$; hence $\dot y(0^+)=\lim_{s\to\infty}sH_i(s)$):
   - $H_3$ (extra real pole at $s=-2$, same real part as dominant pair): $\dot y(0^+)=\lim_{s\to\infty}\dfrac{32s}{(s+2)(s^2+4s+16)}=0$. Relative to $H_1$: **slower rise** ($t_r$ increases), **much less overshoot** ($M_p$ decreases), and slightly longer $t_s$.
   - $H_4$ (RHP zero at $s=+2$): $\dot y(0^+)=\lim_{s\to\infty}\dfrac{16s(1-s/2)}{s^2+4s+16}=-8<0$. Because $\dot y(0^+)<0$, **$H_4$ exhibits initial undershoot**. Relative to $H_1$: delayed/longer apparent rise (dip before climbing), higher overshoot (after reversing), and longer settling time.
   - $H_5$ (LHP zero at $s=-2$): $\dot y(0^+)=\lim_{s\to\infty}\dfrac{16s(1+s/2)}{s^2+4s+16}=+8>0$. Because $y=y_1+\frac{1}{2}\dot y_1$ adds a large positive derivative term, relative to $H_1$: **faster rise** ($t_r$ decreases), **much larger overshoot** ($M_p$ increases), and slightly longer settling time (same decay envelope $\sigma=2$, larger initial peak).

**(c)** *(Backup: $L(s)=\dfrac{K}{s+a}$.)*

$$
S(s)=\frac{1}{1+L}=\frac{s+a}{s+a+K},
\qquad
\mathcal{T}(s)=\frac{L}{1+L}=\frac{K}{s+a+K},
\qquad
S(s)+\mathcal{T}(s)=\frac{s+a+K}{s+a+K}=1.
$$

Parameter sensitivity:

$$
S^{\mathcal{T}}_K(s)=\frac{K}{\mathcal{T}}\frac{\partial\mathcal{T}}{\partial K}
=\frac{K}{\frac{K}{s+a+K}}\cdot\frac{(s+a+K)-K}{(s+a+K)^2}
=\frac{s+a}{s+a+K}=S(s).
$$

- At DC ($s=0$): $S^{\mathcal{T}}_K(0)=\dfrac{a}{a+K}=\dfrac{1}{1+K/a}$, which becomes very small when the DC loop gain $K/a\gg1$.
- As $\omega\to\infty$: $S^{\mathcal{T}}_K(j\omega)=\dfrac{j\omega+a}{j\omega+a+K}\to1$, matching open-loop sensitivity because $|L(j\omega)|\to0$ at high frequency. Thus feedback reduces parameter sensitivity by the factor $1/|1+L(j\omega)|$, which is small only in the frequency band where $|L(j\omega)|\gg1$.

---

### Problem #4: Routh-Hurwitz Boundaries, Quartic Sign Changes, and Non-Gain Parameter Locus

**(a)** Characteristic polynomial: $s(s+4)^2+K=s^3+8s^2+16s+K=0$.

Routh array:

$$
\begin{array}{c|cc}
s^3 & 1 & 16 \\
s^2 & 8 & K \\
s^1 & \dfrac{128-K}{8} & 0 \\
s^0 & K &
\end{array}
$$

- **Stability range:** First column strictly positive iff **$0<K<128$**.
- **At $K_u=128$:** The $s^1$ row vanishes. Auxiliary polynomial from the $s^2$ row:
  $$
  A(s)=8s^2+128=0 \implies s^2=-16 \implies s=\pm j4 \implies \omega_u=4\ \mathrm{rad/s}.
  $$
- **Factoring check:** $s^3+8s^2+16s+128=s^2(s+8)+16(s+8)=(s+8)(s^2+16)$, confirming roots at $s=-8$ and $s=\pm j4$.

**(b)** *(Backup: $p(s)=s^4+4s^3+7s^2+12s+K$.)*

Routh array:

$$
\begin{array}{c|ccc}
s^4 & 1 & 7 & K \\
s^3 & 4 & 12 & 0 \\
s^2 & \dfrac{4(7)-1(12)}{4}=4 & K & 0 \\
s^1 & \dfrac{4(12)-4K}{4}=12-K & 0 & \\
s^0 & K & &
\end{array}
$$

- **Stability range:** First column $[1,\,4,\,4,\,12-K,\,K]$ is strictly positive iff **$0<K<12$**.
- **At $K_u=12$:** Auxiliary polynomial from the $s^2$ row is $A(s)=4s^2+12=0 \implies s=\pm j\sqrt{3}$ ($\omega_u=\sqrt{3}\ \mathrm{rad/s}$).
- **Complete factoring at $K=12$:** Dividing $s^4+4s^3+7s^2+12s+12$ by $(s^2+3)$ gives $s^2+4s+4=(s+2)^2$, so
  $$
  p(s)=(s+2)^2(s^2+3).
  $$
- **When $K>12$:** The first column signs are $+,\,+,\,+,\,-,\,+$ (two sign changes: $+\to-$ and $-\to+$), so there are **2 poles in the open RHP**.

**(c)** *(Backup: $G(s)=\dfrac{1}{s(s+2)}$, $D_c(s)=4+K_Ds$, vary $K_D\ge0$.)*

1. **Evans form:** $1+D_cG=0\implies s(s+2)+4+K_Ds=0\implies (s^2+2s+4)+K_Ds=0$. Dividing by $(s^2+2s+4)$ gives
   $$
   1+K_D\,L_{0,K_D}(s)=0,\qquad L_{0,K_D}(s)=\frac{s}{s^2+2s+4}.
   $$
   - **Auxiliary poles** (where branches start at $K_D=0$): roots of $s^2+2s+4=(s+1)^2+3=0$, namely $s=-1\pm j\sqrt{3}$. Physically, these are the *closed-loop* poles under pure proportional control ($K_P=4, K_D=0$), *not* the open-loop plant poles ($0,-2$).
   - **Auxiliary finite zero** (where one branch ends as $K_D\to\infty$): $s=0$.
2. **Root-locus construction ($K_D\ge0$):**
   - **Real axis (Rule 2):** Odd number of real auxiliary singularities to the right of $(-\infty,0)$ (just the zero at $0$).
   - **Asymptote (Rule 3):** $n-m=2-1=1$ asymptote along $\phi_1=180^\circ$ (negative real axis).
   - **Departure angle from $-1+j\sqrt{3}$ (Rule 4):** Vector from zero $0$ is $-1+j\sqrt{3}$ ($\psi=120^\circ$); vector from conjugate pole $-1-j\sqrt{3}$ is $+j2\sqrt{3}$ ($\phi=90^\circ$). Thus
     $$
     \phi_{\text{dep}}=120^\circ-90^\circ-180^\circ=-150^\circ\quad(\text{equivalently }+210^\circ).
     $$
     By symmetry, departure from $-1-j\sqrt{3}$ is $+150^\circ$.
   - **Break-in point (Rule 5):** $K_D(s)=-\dfrac{s^2+2s+4}{s}=-\left(s+2+\dfrac{4}{s}\right)$. Setting $\dfrac{dK_D}{ds}=-\left(1-\dfrac{4}{s^2}\right)=0$ gives $s=\pm2$. Only $s=-2$ lies on the allowed segment $(-\infty,0)$, with $K_D(-2)=2>0$. (The two complex branches form an exact circular arc of radius $2$ centered at the origin, entering the real axis at $s=-2$ at $\pm90^\circ$, after which one branch moves right to $0$ and the other left to $-\infty$.)

   ![Parameter root locus in KD for SG 4(c), showing circular arcs from -1 plus or minus j sqrt(3) meeting at break-in s = -2 and splitting toward 0 and -infinity.](final-study-guide-answers-figures/sg4c-rlocus.svg)

3. **System type & $K_v$:** The physical loop transfer function is $L(s)=D_c(s)G(s)=\dfrac{4+K_Ds}{s(s+2)}$, which has one pole at $s=0$ (**Type 1**). Its velocity constant is
   $$
   K_v=\lim_{s\to0}sL(s)=\lim_{s\to0}\frac{4+K_Ds}{s+2}=2\ \mathrm{s}^{-1},
   $$
   giving $e_{ss,\text{ramp}}=1/2$, **independent of $K_D$**. Because the derivative acts on the *error* $E=R-Y$ in the forward path, $K_Ds$ vanishes at $s=0$ (a ramp has constant error, whose derivative is zero), so $K_D$ adds damping without penalizing steady-state ramp tracking.

---

### Problem #5: Full Five-Rule Root-Locus Construction (Complex Poles), Trial-Point Check, and PD Zero Placement

**(a)** $L_0(s)=\dfrac{1}{s(s^2+4s+8)}$, $K>0$.
1. **Rule 1:** Open-loop poles at $p_1=0$, $p_{2,3}=-2\pm2j$ ($n=3$); no finite zeros ($m=0$). Three branches start at the poles and go to $\infty$; symmetric about the real axis.
2. **Rule 2:** Real-axis locus is $(-\infty,0)$ (one real pole at $0$ lies to its right; complex conjugate pairs do not change parity).
3. **Rule 3:** $n-m=3$ asymptotes at
   $$
   \phi_l=\frac{180^\circ+360^\circ(l-1)}{3}=60^\circ,\;180^\circ,\;300^\circ\;(\pm60^\circ,\,180^\circ),
   \qquad
   \sigma_a=\frac{0+(-2+2j)+(-2-2j)}{3}=-\frac{4}{3}.
   $$
4. **Rule 4:** Departure from $p_2=-2+2j$:
   - Vector from $p_1=0$: $(-2+2j)-0=-2+2j \implies \phi_1=135^\circ$.
   - Vector from $p_3=-2-2j$: $(-2+2j)-(-2-2j)=+4j \implies \phi_3=90^\circ$.
   - Departure angle:
     $$
     \phi_{\text{dep}}=-(\phi_1+\phi_3)-180^\circ=-(135^\circ+90^\circ)-180^\circ=-405^\circ\equiv-45^\circ\;(+315^\circ).
     $$
   - By symmetry, departure from $p_3=-2-2j$ is $+45^\circ$.
5. **Rule 5:** $K(s)=-(s^3+4s^2+8s)$, so $dK/ds=-(3s^2+8s+8)=0$. Its discriminant is $\Delta=8^2-4(3)(8)=64-96=-32<0$, so there are **no real-axis breakaway or break-in points**.
6. **$j\omega$-axis crossing & sketch:** Characteristic polynomial $s^3+4s^2+8s+K=0$. Routh first column is $[1,\,4,\,(32-K)/4,\,K]$, so stability holds for **$0<K<32$**. At $K_u=32$, the auxiliary polynomial $4s^2+32=0$ gives $s=\pm j2\sqrt{2}$ ($\omega_u=2\sqrt{2}\ \mathrm{rad/s}$), and the third real pole is $s=-4$ (since $\sum r_i=-4$, verified by $(s+4)(s^2+8)=s^3+4s^2+8s+32$).

![Complete five-rule root locus of 1/(s(s^2+4s+8)) showing poles at 0 and -2 plus or minus 2j, centroid -4/3, asymptotes at plus or minus 60 and 180 degrees, departure angle -45 degrees, and imaginary-axis crossings at plus or minus j 2 sqrt(2) for Ku = 32.](final-study-guide-answers-figures/sg5a-rlocus.svg)

**(b)** *(Backup: $L_0(s)=\dfrac{1}{(s+1)(s+2)(s+4)}$, test $s_0=-1+j\sqrt{3}$.)*

Individual pole vectors to $s_0=-1+j\sqrt{3}$:
- From $p_1=-1$: $s_0+1=+j\sqrt{3} \implies \phi_1=90^\circ$, length $\sqrt{3}$.
- From $p_2=-2$: $s_0+2=1+j\sqrt{3} \implies \phi_2=\tan^{-1}(\sqrt{3})=60^\circ$, length $\sqrt{1+3}=2$.
- From $p_3=-4$: $s_0+4=3+j\sqrt{3} \implies \phi_3=\tan^{-1}(1/\sqrt{3})=30^\circ$, length $\sqrt{9+3}=2\sqrt{3}$.

- **Angle test:** $\arg L_0(s_0)=-(\phi_1+\phi_2+\phi_3)=-(90^\circ+60^\circ+30^\circ)=-180^\circ$. **Yes**, $s_0$ lies on the positive root locus.
- **Magnitude condition:** $K=|s_0+1|\,|s_0+2|\,|s_0+4|=\sqrt{3}\cdot2\cdot2\sqrt{3}=12$.
- **Third pole (sum of roots):** Since $n-m=3\ge2$, the pole sum is invariant: $r_1+r_2+r_3=-1-2-4=-7$. The complex pair $-1\pm j\sqrt{3}$ sums to $-2$, so $r_3=-7-(-2)=-5$. *(Check: $(s+5)(s^2+2s+4)=s^3+7s^2+14s+20=(s+1)(s+2)(s+4)+12$.)*

**(c)** *(Backup: $G(s)=\dfrac{1}{s(s+2)}$, $s_d=-2+j2\sqrt{3}$.)*
1. Vectors from poles of $G$ to $s_d=-2+j2\sqrt{3}$:
   - From $0$: $-2+j2\sqrt{3}\implies\phi_1=180^\circ-\tan^{-1}(\sqrt{3})=120^\circ$, length $4$.
   - From $-2$: $+j2\sqrt{3}\implies\phi_2=90^\circ$, length $2\sqrt{3}$.
   - Thus $\arg G(s_d)=-(120^\circ+90^\circ)=-210^\circ\ne-180^\circ$, so proportional control alone cannot reach $s_d$. The angle deficiency is $\Delta\phi=-180^\circ-(-210^\circ)=+30^\circ$.
2. A PD zero at $-z$ must supply $\psi=\angle(s_d+z)=+30^\circ$:
   $$
   \tan 30^\circ=\frac{1}{\sqrt{3}}=\frac{2\sqrt{3}}{z-2}\implies z-2=6\implies z=8.
   $$
   Magnitude condition: $|s_d+8|=|6+j2\sqrt{3}|=\sqrt{36+12}=\sqrt{48}=4\sqrt{3}$, so
   $$
   K=\frac{|s_d|\,|s_d+2|}{|s_d+8|}=\frac{4\cdot2\sqrt{3}}{4\sqrt{3}}=2.
   $$
   *(Check: $s(s+2)+2(s+8)=s^2+4s+16$, with roots $-2\pm j2\sqrt{3}$.)*
3. The closed-loop LHP zero at $s=-8$ adds a positive derivative term $\frac{1}{8}\dot y_0$ to the step response, so the overshoot is **slightly larger** than the zero-free $16\%$ estimate (and the rise is faster), though modest because $z=8$ is four times the real part $\sigma=2$.

---

### Problem #6: Full Five-Rule Root-Locus Construction (Breakaway and Break-in) and Lead Compensation

**(a)** $L_0(s)=\dfrac{s+3}{(s+1)^2}$, $K>0$.
1. **Rules 1–3:** Two branches start at the double pole $p_{1,2}=-1$ ($q=2$); one branch ends at the finite zero $z_1=-3$; $n-m=1$ asymptote goes along $180^\circ$ to $-\infty$. By Rule 2, the real-axis locus is $(-\infty,-3)$ (the double pole at $-1$ contributes even parity $2$, so $(-3,-1)$ is *not* on the locus).
2. **Rule 4 (departure from double pole $q=2$):** Vector from zero $-3$ to $-1$ has angle $\psi=0^\circ$. Rule 4 gives $2\phi_{l,\text{dep}}=0^\circ-180^\circ-360^\circ(l-1)$, so $\phi_{1,\text{dep}}=-90^\circ$ and $\phi_{2,\text{dep}}=-270^\circ\equiv+90^\circ$ (vertical departure $\pm90^\circ$).
3. **Rule 5 (multiple roots):** $K(s)=-\dfrac{(s+1)^2}{s+3}$. Differentiating:
   $$
   \frac{dK}{ds}=-\frac{2(s+1)(s+3)-(s+1)^2}{(s+3)^2}=-\frac{(s+1)(s+5)}{(s+3)^2}=0
   \implies s=-1\;\text{and}\;s=-5.
   $$
   - $s=-1$ is the starting double pole ($K=0$, breakaway vertically at $\pm90^\circ$).
   - $s=-5$ lies in $(-\infty,-3)$ with $K(-5)=-\dfrac{(-4)^2}{-2}=8>0$ (valid **break-in**). At $s=-5$ ($q=2$), branches enter vertically at $\pm90^\circ$ and depart horizontally along $0^\circ$ (toward $-3$) and $180^\circ$ (toward $-\infty$).
4. **Sketch & stability:** The complex branches trace a circle of radius $2$ centered at $-3$. Every branch stays strictly in the open LHP for all $K>0$, so the closed loop is asymptotically stable for **all $K>0$** (and at $K=0$, poles are at $-1,-1$, also stable).

![Complete root locus of (s+3)/(s+1)^2 showing the circular path of radius 2 centered at -3 departing vertically from the double pole at -1 and breaking in at s = -5 for K = 8.](final-study-guide-answers-figures/sg6a-rlocus.svg)

**(b)** *(Backup: $G(s)=1/s^2$, $D_c(s)=K\dfrac{s+1}{s+p}$, desired poles $-2\pm2j$.)*

Closed-loop characteristic polynomial:

$$
s^2(s+p)+K(s+1)=s^3+ps^2+Ks+K.
$$

Matching to $(s+a)(s^2+4s+8)=s^3+(a+4)s^2+(4a+8)s+8a$:
- $s^0$ and $s^1$ coefficients: $K=8a$ and $K=4a+8 \implies 8a=4a+8 \implies a=2$, hence **$K=16$**.
- $s^2$ coefficient: **$p=a+4=6$**.
- **Third closed-loop pole:** $s=-a=-2$.
- **Validity check:** $p=6>z=1>0$, confirming a valid lead compensator.

**(c)**
- For the lead compensator $D_c(s)=16\dfrac{s+1}{s+6}$, $|D_c(j\omega)|=16\sqrt{\dfrac{\omega^2+1}{\omega^2+36}}\to 16$ (finite) as $\omega\to\infty$. For the ideal PD controller $D_{\text{PD}}(s)=16(s+1)$, $|D_{\text{PD}}(j\omega)|=16\sqrt{\omega^2+1}\to\infty$.
- High-frequency sensor noise passes through the controller to the actuator ($U=-D_cS\,V\approx-D_cV$ at high frequency), so the finite gain ceiling of the lead pole prevents noise from saturating or damaging the actuator. Moving $p$ too close to $z$ cancels the lead phase boost ($\angle(s_d+z)-\angle(s_d+p)\to0$), preventing the compensator from pulling the dominant poles leftward.

---

### Problem #7: Lag and PI Compensation on the Root Locus

**(a)**
1. Baseline characteristic equation: $s(s+4)+8=s^2+4s+8=(s+2)^2+4=0 \implies s_d=-2\pm2j$. Baseline velocity constant:
   $$
   K_v=\lim_{s\to0}s\cdot\frac{8}{s(s+4)}=2\ \mathrm{s}^{-1},
   \qquad
   e_{ss,\text{ramp}}=\frac{1}{K_v}=\frac{1}{2}.
   $$
2. Adding $D_{\text{lag}}(s)=\dfrac{s+z}{s+p}$ multiplies $K_v$ by $D_{\text{lag}}(0)=z/p$, so raising $K_v$ from $2$ to $20\ \mathrm{s}^{-1}$ requires **$z/p=10$**. Choosing $z\ll|s_d|=2\sqrt{2}\approx2.83$, for example **$z=0.1,\;p=0.01$**, ensures $s_d+z\approx s_d+p\approx s_d$, so $|D_{\text{lag}}(s_d)|\approx1$ and $\angle D_{\text{lag}}(s_d)=\angle(s_d+z)-\angle(s_d+p)\approx0^\circ$ (specifically, $-1.3^\circ$ and magnitude $0.98$), leaving the angle and magnitude conditions at $s_d$ virtually unchanged.

**(b)** *(Backup: $p=z+\epsilon$, $0<\epsilon\ll z\ll2$.)*

Using the cover-up method at the simple pole $s=-p$:
- **Reference step response** $Y_r(s)=\dfrac{8(p/z)(s+z)}{s(s+p)(s^2+4s+8)}$:
  $$
  C_r=\left.(s+p)Y_r(s)\right|_{s=-p}=\frac{8(p/z)(-p+z)}{(-p)(p^2-4p+8)}=\frac{8\epsilon}{z(p^2-4p+8)}\approx\frac{\epsilon}{z}\ll1.
  $$
- **Disturbance step response** $Y_w(s)=\dfrac{c}{s(s+p)(s^2+4s+8)}$:
  $$
  C_w=\left.(s+p)Y_w(s)\right|_{s=-p}=\frac{-c}{p(p^2-4p+8)}\approx-\frac{c}{8p}.
  $$
- **Physical interpretation:** In $Y_r$, the factor $(-p+z)=-\epsilon$ cancels the slow pole's contribution to order $\epsilon/z$, hiding the slow exponential tail $e^{-pt}$. In $Y_w$, no zero at $-z$ appears in the numerator, so the slow pole has a large residue proportional to $1/p$ and dominates the late settling tail after a disturbance.

**(c)** *(Backup: $G(s)=\dfrac{1}{(s+1)(s+3)}$, $D_c(s)=K\dfrac{s+z}{s}$.)*
1. Characteristic polynomial: $s(s+1)(s+3)+K(s+z)=s^3+4s^2+(3+K)s+Kz=0$. Routh first column:
   $$
   \left[1,\;4,\;\frac{4(3+K)-Kz}{4},\;Kz\right].
   $$
   Since $K,z>0$, stability requires $4(3+K)>Kz$, i.e., **$z<4+\dfrac{12}{K}$** (equivalently $K(z-4)<12$). This holds for *every* $K>0$ if and only if **$0<z\le4$**.
2. **PI vs. lag:** On this Type 0 plant, a lag compensator leaves the loop Type 0 (nonzero step error $1/(1+K_p)$, unbounded ramp error). The PI controller raises the loop to **Type 1**, eliminating step error ($e_{ss,\text{step}}=0$) and making the ramp error finite ($e_{ss,\text{ramp}}=3/(Kz)$).

---

### Problem #8: Bode Plots, Low-Frequency Steady-State Errors, and Nonminimum-Phase Loops

**(a)** $L(s)=\dfrac{10(1+s/10)}{s(1+s)(1+s/100)}$.
- **Low-frequency asymptote ($\omega<1$):** $L(j\omega)\approx10/(j\omega)$, slope **$-20\text{ dB/dec}$**, passing through $+40\text{ dB}$ at $\omega=0.1$ and $+20\text{ dB}$ at $\omega=1$; phase $-90^\circ$.
- **Corner $\omega=1$ (pole):** Slope changes to **$-40\text{ dB/dec}$**, dropping from $+20\text{ dB}$ at $\omega=1$ to $-20\text{ dB}$ at $\omega=10$ (crossing $0\text{ dB}$ at $\omega=\sqrt{10}\approx3.16\ \mathrm{rad/s}$). Phase drops by $90^\circ$ over $[0.1,10]$.
- **Corner $\omega=10$ (zero):** Slope returns to **$-20\text{ dB/dec}$**, dropping from $-20\text{ dB}$ at $\omega=10$ to $-40\text{ dB}$ at $\omega=100$. Phase rises by $90^\circ$ over $[1,100]$.
- **Corner $\omega=100$ (pole):** Slope becomes **$-40\text{ dB/dec}$** for $\omega>100$ ($-80\text{ dB}$ at $\omega=1000$). Phase drops by $90^\circ$ over $[10,1000]$, approaching **$-180^\circ$** as $\omega\to\infty$.
- **Exact check at $\omega=1$:** The simple pole corner at $\omega=1$ adds $-3\text{ dB}$ relative to the $+20\text{ dB}$ asymptote (the far corners at $10$ and $100$ contribute less than $0.05\text{ dB}$), so the actual magnitude at $\omega=1$ is **$\approx17\text{ dB}$**.

![Asymptotic and exact Bode magnitude and phase plots of 10(1+s/10)/(s(1+s)(1+s/100)) with the exact 17 dB point marked at omega = 1.](final-study-guide-answers-figures/sg8a-bode.svg)

**(b)** *(Low-frequency asymptotes in `sg8-lowfreq.svg`.)*

| Trace | Slope (dB/dec) | Type | Magnitude at $\omega=0.1$ | Error constant | Step error | Ramp error | Parabola error ($t^2/2$) |
|---|---|---|---|---|---|---|---|
| **A** | $0$ | Type 0 | $+12\text{ dB}\implies |L|=4$ | $K_p=4$ | $1/(1+4)=1/5$ | Unbounded | Unbounded |
| **B** | $-20$ | Type 1 | $+20\text{ dB}\implies |L|=10$ | $K_v=0.1\times10=1\ \mathrm{s}^{-1}$ | $0$ | $1/K_v=1$ | Unbounded |
| **C** | $-40$ | Type 2 | $+40\text{ dB}\implies |L|=100$ | $K_a=(0.1)^2\times100=1\ \mathrm{s}^{-2}$ | $0$ | $0$ | $1/K_a=1$ |

**(c)** *(Backup: $L_1(s)=\dfrac{1+s/10}{s(1+s)}$, $L_2(s)=\dfrac{1-s/10}{s(1+s)}$.)*
1. $|1+j\omega/10|=\sqrt{1+(\omega/10)^2}=|1-j\omega/10|$, while the denominators are identical, so $|L_1(j\omega)|=|L_2(j\omega)|$ for all $\omega>0$.
2. $\arg L_1(j\omega)-\arg L_2(j\omega)=\arg(1+j\omega/10)-\arg(1-j\omega/10)=2\tan^{-1}(\omega/10)$.
   - At $\omega=10\ \mathrm{rad/s}$: $\Delta\phi(10)=2\tan^{-1}(1)=2(45^\circ)=90^\circ$.
   - As $\omega\to\infty$: $\Delta\phi(\infty)=2(90^\circ)=180^\circ$.
3. At high frequency ($\omega\gg10$), both loops fall at $-20\text{ dB/dec}$ ($n=-1$). Bode's gain–phase relation predicts $\arg\approx-90^\circ$, which matches minimum-phase $L_1$ ($\arg L_1\to-90^\circ-90^\circ+90^\circ=-90^\circ$), but fails for nonminimum-phase $L_2$ ($\arg L_2\to-90^\circ-90^\circ-90^\circ=-270^\circ$) because Bode's relation assumes no RHP zeros. The extra phase lag severely erodes phase margin and destabilizes $L_2$ at high gain.

---

### Problem #9: Neutral Stability and the Nyquist Stability Criterion

**(a)** $G(s)=\dfrac{1}{(s-1)(s+2)}=\dfrac{1}{s^2+s-2}$.
1. Setting $s=j\omega$: $G(j\omega)=\dfrac{1}{-(\omega^2+2)+j\omega}=\dfrac{-(\omega^2+2)-j\omega}{(\omega^2+2)^2+\omega^2}$, so
   $$
   \Re G(j\omega)=\frac{-(\omega^2+2)}{(\omega^2+2)^2+\omega^2}<0,
   \qquad
   \Im G(j\omega)=\frac{-\omega}{(\omega^2+2)^2+\omega^2}<0\quad(\omega>0).
   $$
   Hence the entire $\omega>0$ branch lies strictly in the third quadrant.
2. Landmarks: $G(0)=-1/2$; $G(j1)=\dfrac{-3-j}{10}=-\dfrac{3}{10}-\dfrac{1}{10}j$; $G(j\omega)\to0$ as $\omega\to\infty$ along $-180^\circ$ from below. Reflecting across the real axis gives the $\omega<0$ branch in the second quadrant, traveling from $0$ leftward to $-1/2$, forming a single **counterclockwise** loop enclosing $(-1/2,0)$.

![Complete Nyquist plot of 1/((s-1)(s+2)), forming a single counterclockwise loop between -1/2 and 0.](final-study-guide-answers-figures/sg9a-nyquist.svg)

3. Here $P=1$ (open-loop pole at $s=+1$).
   - For $0<K<2$: $-1/K<-1/2$ lies outside the loop $\implies N=0 \implies Z=1+0=1$ (unstable).
   - For $K>2$: $-1/2<-1/K<0$ lies inside the CCW loop $\implies N=-1 \implies Z=1+(-1)=0$ (**stable**).
   - **Routh check:** Characteristic polynomial is $s^2+s+(K-2)=0$, whose coefficients are all positive iff **$K>2$**, matching Nyquist.

**(b)** *(Backup: printed Nyquist plot `sg9-nyquist.svg` with $P=1$, crossings at $-1/2$ and $-1/10$.)*
1. The critical points $-1/K=-1/2$ and $-1/K=-1/10$ correspond to $K=2$ and $K=10$, dividing $K>0$ into three intervals: $0<K<2$, $2<K<10$, and $K>10$.
2. Reading net clockwise encirclements $N$ of $-1/K$ (extending a ray leftward from $-1/K$ and counting upward crossings as $+1$, downward crossings as $-1$):

| Gain interval | Location of $-1/K$ | $N$ (net CW turns) | $Z=P+N$ ($P=1$) | Closed-loop stability |
|---|---|---|---|---|
| $0<K<2$ | $(-\infty,-1/2)$ | $0$ | $1$ | Unstable (1 RHP pole) |
| $2<K<10$ | $(-1/2,-1/10)$ | $-1$ (1 CCW) | $0$ | **Asymptotically stable** |
| $K>10$ | $(-1/10,0)$ | $+1$ (1 CW) | $2$ | Unstable (2 RHP poles) |

3. **Conditional stability:** The loop is stable only on the bounded intermediate range $2<K<10$. Unlike a standard open-loop-stable plant where reducing gain always increases stability margin, here an actuator gain drop (such as saturation or voltage sag pushing effective $K$ below $2$) *destabilizes* the loop, just as raising $K$ above $10$ does.

**(c)** *(Backup: $L(s)=\dfrac{K}{(s+1)^2(s+4)}$.)*

Expanding $(s+1)^2(s+4)=s^3+6s^2+9s+4$. Setting $s=j\omega$ in $(s^3+6s^2+9s+4)+K=0$:

$$
\bigl(4-6\omega^2+K\bigr)+j\omega\bigl(9-\omega^2\bigr)=0.
$$

- Imaginary part zero ($\omega>0$): $9-\omega^2=0\implies\omega_{pc}=3\ \mathrm{rad/s}$.
- Real part zero at $\omega=3$: $4-6(9)+K_u=0\implies K_u=50$.
- At $K=25$: $GM=\dfrac{K_u}{K}=\dfrac{50}{25}=2$, or $GM_{\text{dB}}=20\log_{10}(2)\approx6\text{ dB}$.

---

### Problem #10: Stability Margins, Bode Reading and Gain–Phase Shaping, and Closed-Loop Bandwidth

**(a)** $L(s)=\dfrac{2}{s(s+\sqrt{3})}$.
1. Magnitude condition at crossover:
   $$
   |L(j\omega_c)|=\frac{2}{\omega_c\sqrt{\omega_c^2+3}}=1
   \implies \omega_c^4+3\omega_c^2-4=(\omega_c^2+4)(\omega_c^2-1)=0
   \implies \boxed{\omega_c=1\ \mathrm{rad/s}}.
   $$
2. Phase at $\omega_c=1$: $\arg L(j1)=-90^\circ-\tan^{-1}(1/\sqrt{3})=-90^\circ-30^\circ=-120^\circ$.
   - **Phase margin:** $PM=180^\circ+(-120^\circ)=60^\circ=\dfrac{\pi}{3}\ \mathrm{rad}$.
   - **Gain margin:** Because $\arg L(j\omega)=-90^\circ-\tan^{-1}(\omega/\sqrt{3})>-180^\circ$ for every finite $\omega>0$, there is no finite phase crossover, so **$GM=\infty$**.
3. **Pure time delay $e^{-s\tau}$:** Since $|e^{-j\omega\tau}|=1$ for all $\omega$, adding delay leaves $|L(j\omega)|$ and therefore $\omega_c=1\ \mathrm{rad/s}$ completely unchanged, while subtracting $\omega\tau$ radians of phase. Reaching $-180^\circ$ at $\omega_c$ exhausts the phase margin:
   $$
   \omega_c\tau_{\max}=PM_{\text{rad}} \implies \tau_{\max}=\frac{\pi/3}{1}=\boxed{\frac{\pi}{3}\ \mathrm{s}}.
   $$

**(b)** *(Backup: printed Bode plot `sg10-bode.svg` of $G(s)=\dfrac{10}{s(1+s/10)^2}$.)*
1. **Low-frequency reading:** Slope is $-20\text{ dB/dec}$ (**Type 1**), passing through $+40\text{ dB}$ ($|G|=100$) at $\omega=0.1$ and $+20\text{ dB}$ ($|G|=10$) at $\omega=1$. Thus **$K_v=10\ \mathrm{s}^{-1}$** and $e_{ss,\text{ramp}}=1/K_v=0.1$.
2. **Margins at $K=1$:**
   - Gain crossover ($0\text{ dB}$): $\omega_c\approx6.8\ \mathrm{rad/s}$, where phase is $\approx-159^\circ$, giving **$PM\approx21^\circ$**.
   - Phase crossover ($-180^\circ$): $\omega_{pc}=10\ \mathrm{rad/s}$, where magnitude is **$-6\text{ dB}$**, giving **$GM\approx6\text{ dB}$** (linear factor **$GM=2$**).
3. **Achieving $PM\approx45^\circ$:** We need gain crossover where phase is $-180^\circ+45^\circ=-135^\circ$. From the phase panel, $\arg G=-135^\circ$ near $\omega\approx4.1\ \mathrm{rad/s}$. Reading straight up to the magnitude panel at $\omega\approx4.1\ \mathrm{rad/s}$ gives $|G|\approx+6\text{ dB}$ ($+6.3\text{ dB}$ exact). Therefore, lower the gain by **$-6\text{ dB}$**, i.e., **$K=1/2$** (exact $K\approx0.49$).
   - New gain margin: $6+6=12\text{ dB}$ (linear **$GM=4$**).
   - New velocity constant: $K_v=10\times(1/2)=5\ \mathrm{s}^{-1}$ (ramp error doubles to $0.2$).
4. **Bode's gain–phase explanation:** At $K=1$, $\omega_c\approx6.8\ \mathrm{rad/s}$ sits close to the double pole corner at $10\ \mathrm{rad/s}$, where the magnitude slope is rapidly steepening toward $-60\text{ dB/dec}$ ($n=-3$), dragging phase down toward $-180^\circ$. Lowering $K$ shifts $\omega_c$ leftward to $\approx4.1\ \mathrm{rad/s}$, closer to the $-20\text{ dB/dec}$ ($n=-1$) region, where Bode's relation predicts a phase closer to $-90^\circ$ and thus a much larger phase margin.

**(c)** *(Backup: $L(s)=\dfrac{\omega_n^2}{s(s+\sqrt{2}\,\omega_n)}$.)*
1. Closed-loop transfer functions:
   $$
   \mathcal{T}(s)=\frac{L}{1+L}=\frac{\omega_n^2}{s^2+\sqrt{2}\,\omega_n s+\omega_n^2},
   \qquad
   S(s)=\frac{1}{1+L}=\frac{s(s+\sqrt{2}\,\omega_n)}{s^2+\sqrt{2}\,\omega_n s+\omega_n^2}.
   $$
   Comparing $2\zeta\omega_n=\sqrt{2}\,\omega_n$ identifies **$\zeta=\dfrac{1}{\sqrt{2}}$**.
2. Proof at $\omega_c$: Because $\mathcal{T}(s)=L(s)S(s)$ for every unity-feedback loop and $|L(j\omega_c)|=1$ by definition of gain crossover,
   $$
   |\mathcal{T}(j\omega_c)|=|L(j\omega_c)|\,|S(j\omega_c)|=1\cdot|S(j\omega_c)|=|S(j\omega_c)|.
   $$
3. Exact tracking bandwidth $\omega_{BW}$ (with $|\mathcal{T}(0)|=1$):
   $$
   |\mathcal{T}(j\omega)|^2=\frac{\omega_n^4}{(\omega_n^2-\omega^2)^2+2\omega_n^2\omega^2}
   =\frac{\omega_n^4}{\omega_n^4+\omega^4}=\frac{1}{1+(\omega/\omega_n)^4}.
   $$
   Setting $|\mathcal{T}(j\omega_{BW})|^2=1/2$ yields $1+(\omega_{BW}/\omega_n)^4=2 \implies (\omega_{BW}/\omega_n)^4=1 \implies \omega_{BW}=\omega_n$.
4. **Resonant peak, sensitivity, and trade-off:**
   - Because $|\mathcal{T}(j\omega)|^2=\dfrac{1}{1+(\omega/\omega_n)^4}$ decreases monotonically from $1$ as $\omega$ increases (consistent with the formula sheet, since $\zeta=1/\sqrt{2}$ satisfies $\zeta\ge1/\sqrt{2}$), the resonant peak is **$M_r=1$** (no sinusoidal peaking).
   - At $\omega=\omega_n$:
     $$
     S(j\omega_n)=\frac{j\omega_n(j\omega_n+\sqrt{2}\,\omega_n)}{j\sqrt{2}\,\omega_n^2}=\frac{j+\sqrt{2}}{\sqrt{2}}
     \implies |S(j\omega_n)|=\frac{\sqrt{1+2}}{\sqrt{2}}=\boxed{\sqrt{\frac{3}{2}}>1},
     $$
     showing that disturbances near $\omega_n$ are amplified even though $|\mathcal{T}|$ has no resonant peak.
   - Comparing $M_r=1$ with the formula sheet's step overshoot **$M_p=e^{-\pi}\approx4.3\%$** illustrates that absence of frequency-domain peaking does *not* eliminate step overshoot (which vanishes only for $\zeta\ge1$).
   - **Trade-off:** Raising $\omega_n$ widens $\omega_{BW}=\omega_n$ and speeds up command tracking ($t_r\propto1/\omega_n$), but because $Y=\mathcal{T}R-\mathcal{T}V$, it pushes the passband of $|\mathcal{T}(j\omega)|$ to higher frequencies, admitting more high-frequency sensor noise into the physical output.
