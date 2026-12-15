# ME404: Dynamics and Control of Mechanical Systems, Fall 2026
## Final Exam Study Guide (FPE Chapters 1–6.6)

**Status:** Ungraded practice and review set (do not submit). Solutions will be posted in a few days; work each problem on your own first, because the exam rewards method rather than memorized answers.  
**Final Exam:** Thursday, December 17, 2026, **3:00–5:00 PM** (note the 3:00 PM start time), **PHO 202**.

### How this study guide relates to the final exam

The final exam is **comprehensive through FPE §6.6**, **closed book and closed notes**, and **no calculator is permitted**. You will be provided with the attached [Final Exam Formula Sheet](formula-sheet.md), which includes exact special-angle trigonometric values and decibel conversions. The exam consists of:

- **Part I — five short-answer questions, of which you answer any four** (20 points total), drawn from the pool in Problem #1 with rewording or minor variations, and
- **Part II — three full problems** (80 points total), each based on one of Problems #2–#10 below with minor variations (at least one full problem covers a complete five-rule root-locus construction).

**Decoupled ("back up") parts:** Both this study guide and the final exam decouple multi-part derivations by supplying a fresh, distinct expression whenever a later part would otherwise depend on an earlier answer (for example, *"For this part, suppose instead that the characteristic polynomial is..."*). Treat each such prompt as independent: doing so keeps an earlier slip from blocking full credit on the rest of the problem.

**Standing conventions:** Throughout, $D_c(s)$ is the controller, $G(s)$ is the plant, $H(s)$ is the sensor, $L(s)$ is the loop transfer function, $\mathcal{T}(s)=Y(s)/R(s)$ is the complementary sensitivity, $S(s)=1/(1+L(s))$ is the sensitivity function, and $E=R-Y$ is the system error. Unity negative feedback ($H=1$) applies unless stated otherwise. Every steady-state result assumes a stable closed loop. Measure rise time from 10% to 90% of the final value, overshoot relative to the final value, and settling time with a **1% band**. Work every problem by hand without a calculator; leave exact radicals ($\sqrt{2}, \sqrt{3}$) and $\pi$-fractions unrounded where appropriate.

---

### Problem #1: Short-Answer Pool

Answer each question in at most three sentences or a few lines of algebra. The final exam will contain **five** questions drawn from this pool and reworded, and you will answer any **four** of them.

**(a)** Name two capabilities feedback provides compared with open-loop control, and two costs or limitations of feedback. Separately, explain in one sentence why a linearized model of a nonlinear actuator is trustworthy only near its operating point. See [Feedback Properties](../../book-notes/feedback-properties_student.md).

**(b)** State the exact hypothesis under which the Final Value Theorem applies to a signal $y(t)$ with Laplace transform $Y(s)$. For $Y(s)=\dfrac{4}{s(s^2+4)}$, evaluate the formal limit $\lim_{s\to0}sY(s)$, explain why it is *not* the final value of $y(t)$, and describe what $y(t)$ actually does as $t\to\infty$.

**(c)** A zero-free second-order system has closed-loop poles at $s=-2\pm2j$.
1. If the poles are moved radially outward to $-4\pm4j$, state what happens to the rise time $t_r$, the percent overshoot $M_p$, and the 1% settling time $t_s$, and give the reason for each.
2. If instead a single right-half-plane zero is added at $s=+4$ (preserving unit DC gain), use the derivative relation $y(t)=y_0(t)-\frac{1}{4}\dot y_0(t)$ to explain why the unit-step response initially moves downward.

**(d)** Write the identity relating the sensitivity function $S(s)$ and complementary sensitivity $\mathcal{T}(s)$ for a unity-feedback loop. Using $Y=\mathcal{T}R+SW_{\text{out}}-\mathcal{T}V$, explain why no controller can simultaneously achieve strong output-disturbance rejection and strong sensor-noise attenuation at the *same* frequency, and state how practical control loops resolve this conflict across frequency.

**(e)** A stable unity-feedback loop has $D_c(s)=K$ and $G(s)=\dfrac{1}{s(s+5)}$. Explain why the loop tracks a constant reference with zero steady-state error yet fails to reject a constant disturbance entering at the *plant input*. What is the smallest structural change to $D_c(s)$ that eliminates the steady-state disturbance error?

**(f)** For the positive root locus $1+KL_0(s)=0$ ($K>0$), state both the angle condition and the magnitude condition. Explain why the angle condition alone determines *which points* in the $s$-plane belong to the locus, while the magnitude condition determines *which gain* places a closed-loop pole at a given point on the locus.

**(g)** Consider $L_0(s)=\dfrac{1}{s(s+2)(s+4)}$. Compute its number of asymptotes, asymptote angles, and centroid $\sigma_a$. Without sketching the full locus, state how each of those three quantities changes if you multiply $L_0(s)$ by (i) a left-half-plane zero $(s+3)$, or (ii) an extra left-half-plane pole $1/(s+6)$, and say which change generally improves high-gain stability.

**(h)** For a unity-feedback characteristic equation $a(s)+Kb(s)=0$ with monic polynomials and relative degree $n-m\ge2$, explain why the sum of all closed-loop poles is independent of $K$. What does this imply if increasing $K$ pushes one real pole far to the left in an all-pole third-order system?

**(i)** Compare an ideal PD controller $D_{\text{PD}}(s)=K(s+z)$ with a lead compensator $D_{\text{lead}}(s)=K\dfrac{s+z}{s+p}$ ($0<z<p$). Why do both pull a root locus leftward near the desired poles, and what two practical reasons motivate adding the pole at $-p$ in hardware? See [Root Locus III](../../book-notes/root-locus-lead-pd_student.md).

**(j)** Compare a lag compensator $D_{\text{lag}}(s)=\dfrac{s+z}{s+p}$ ($0<p<z$, both close to the origin) with a PI controller $D_{\text{PI}}(s)=\dfrac{s+z}{s}$ ($z>0$ small). How do their effects on system type differ? Why does the slow closed-loop pole near $-z$ barely disturb the reference step response yet remain prominent in a plant-input disturbance response? See [Root Locus IV](../../book-notes/root-locus-lag-pi_student.md).

**(k)** Consider $G_1(s)=\dfrac{1+s/a}{1+s/b}$ and $G_2(s)=\dfrac{1-s/a}{1+s/b}$ with $a,b>0$. Show that $|G_1(j\omega)|=|G_2(j\omega)|$ for all $\omega\ge0$, compare $\arg G_1(j\omega)$ and $\arg G_2(j\omega)$ as $\omega\to\infty$, and explain why Bode's gain–phase slope estimate ($\arg G\approx90n^\circ$) applies to $G_1$ but fails for $G_2$. See [Bode's Gain–Phase Relationship](../../book-notes/frequency-response-gain-phase_student.md).

**(l)** A stable unity-feedback loop has a low-frequency Bode magnitude asymptote of slope $-20\text{ dB/decade}$ that passes through $+20\text{ dB}$ at $\omega=0.1\ \mathrm{rad/s}$. Identify its system type, its exact error constant, and its steady-state errors to a unit step and a unit ramp.

**(m)** When applying the Nyquist stability criterion ($Z=P+N$) to $L(s)=\dfrac{K}{s(s+1)^2}$, why must the Nyquist contour indent rightward around $s=0$? State whether the integrator pole is counted in $P$, and describe the direction and angular sweep of the mapped indentation arc. See [Nyquist Plots](../../book-notes/frequency-response-nyquist_student.md).

**(n)** Give two distinct reasons why reading a positive gain margin and positive phase margin from an open-loop Bode plot does *not* by itself guarantee a well-behaved, robustly stable closed loop. See [Stability Margins](../../book-notes/frequency-response-stability-margins_student.md).

**(o)** For the zero-free second-order closed-loop system $\mathcal{T}(s)=\dfrac{\omega_n^2}{s^2+2\zeta\omega_n s+\omega_n^2}$ at $\zeta=1/\sqrt{2}$, the frequency-response resonant peak is $M_r=1$, yet the unit-step overshoot is $M_p=e^{-\pi}\approx4.3\%$. Explain why $M_r=1$ does not imply $M_p=0$, and state one benefit and one drawback of increasing the closed-loop tracking bandwidth $\omega_{BW}$.

---

### Problem #2: Linearization, Block Diagrams, and Routh Stability of a Single-Link Robotic Arm

*Source: original robotics modeling and stability exercise drawing on FPE, 8th ed., §§2.1, 3.2, 3.6, 4.2 (7th ed., §§2.1, 3.2, 3.6, 4.2).*

A single-link robotic arm balancing near the upright position obeys

$$
J\ddot\theta + b\dot\theta - m g \ell \sin\theta = \tau,
$$

where $\theta$ is measured from the upright vertical ($\theta=0$ is straight up) and $\tau$ is the joint actuator torque. Take $J=1\ \mathrm{kg\cdot m^2}$, $b=2\ \mathrm{N\cdot m\cdot s/rad}$, and $m g \ell = 3\ \mathrm{N\cdot m}$.

**(a)** Find the constant equilibrium torque $\tau_0$ required to hold the arm stationary at $\theta_0=0$, and also find the torque $\tau_0$ that would be needed to hold it at $\theta_0=\pi/6$. Then linearize the equation of motion about the upright equilibrium $\theta_0=0$ (writing $\theta=\theta_0+\delta\theta$ and $\tau=\tau_0+\delta\tau$), derive the transfer function $G(s)=\Delta\Theta(s)/\Delta T(s)$, locate its open-loop poles, and explain physically why one pole lies in the right half-plane.

**(b)** *For this part, suppose instead that the linearized plant is*

$$
G(s)=\frac{1}{s^2+s-6}.
$$

Place $G(s)$ in a unity-feedback loop with a PD controller $D_c(s)=K_P+K_Ds$, and let a load-torque disturbance $W(s)$ enter at the plant input. Draw the closed-loop block diagram, derive $\mathcal{T}(s)=\Theta(s)/R(s)$ and $\Theta(s)/W(s)$ symbolically in terms of $K_P$ and $K_D$, and determine the exact conditions on $K_P$ and $K_D$ for closed-loop asymptotic stability.

**(c)** *For this part, suppose instead that adding integral action yields the closed-loop characteristic polynomial*

$$
p(s)=s^3+(3+K_D)s^2+(K_P-2)s+K_I.
$$

Construct the Routh array and state the complete set of symbolic inequalities on $(K_P,K_D,K_I)$ required for asymptotic stability. Then explain physically why pure proportional feedback ($K_D=K_I=0$) can never asymptotically stabilize an *undamped* upright pendulum ($b=0$), even when $K_P>mg\ell$.

**(d)** *For this part, suppose instead that a stable PI-controlled arm has the error transfer functions*

$$
\frac{E(s)}{R(s)}=\frac{s(s^2+5s+2)}{s^3+5s^2+8s+4},
\qquad
\frac{E(s)}{W(s)}=\frac{-s}{s^3+5s^2+8s+4}.
$$

Confirm closed-loop stability by factoring the denominator (or via Routh's criterion). Give the system type with respect to both $R$ and $W$, and compute the exact steady-state errors to (i) a unit-step reference, (ii) a unit-ramp reference, (iii) a constant torque disturbance $w(t)=2\cdot1(t)$, and (iv) a unit-ramp torque disturbance $w(t)=t$.

> **What the exam may change.** A different physical plant (such as a downward pendulum, a mass–spring–damper with nonlinear stiffness, or a fluid tank), a different linearization point, or different symbolic coefficients in the backup polynomials of (b)–(d).

---

### Problem #3: Laplace Initial-Value Solution, Pole-Zero Response, and Feedback Sensitivity

*Source: in the style of FPE, 8th ed., §§3.1, 3.4–3.5, 4.1 (7th ed., §§3.1, 3.4–3.5, 4.1).*

**(a)** Solve the initial-value problem

$$
\ddot y + 4\dot y + 8y = 8\cdot1(t),\qquad y(0^-)=0,\quad \dot y(0^-)=2
$$

for $t\ge0$ using the unilateral Laplace transform, showing the initial-condition terms explicitly.
1. Identify the natural poles and the forcing pole, and predict whether the natural response decays, persists, or grows.
2. Find $Y(s)$, perform the partial-fraction expansion, and obtain the real-valued time response $y(t)$.
3. Verify both initial conditions directly from your $y(t)$, check the Final Value Theorem hypothesis, and confirm that $\lim_{t\to\infty}y(t)$ matches $\lim_{s\to0}sY(s)$.

**(b)** *For this part, consider instead these five stable, unit-DC-gain closed-loop transfer functions:*

$$
\begin{aligned}
H_1(s)&=\frac{16}{s^2+4s+16}, &
H_2(s)&=\frac{8}{s^2+4s+8}, &
H_3(s)&=\frac{32}{(s+2)(s^2+4s+16)},\\[6pt]
H_4(s)&=\frac{16(1-s/2)}{s^2+4s+16}, &
H_5(s)&=\frac{16(1+s/2)}{s^2+4s+16}.
\end{aligned}
$$

1. For $H_1$ and $H_2$, find exact values of $\omega_n$, $\sigma$, and $\zeta$, and use the formula sheet to state $M_p$ (exact), $t_r$ (approximate), and $t_s$ (1% envelope estimate). Explain why both have the same envelope settling time while differing in rise time and overshoot.
2. For $H_3$, $H_4$, and $H_5$, compute the initial slope $\dot y(0^+)$ of the unit-step response via the Initial Value Theorem applied to $sY(s)=H_i(s)$. State how $t_r$, $M_p$, and $t_s$ shift relative to $H_1$, and identify which transfer function exhibits initial undershoot.

**(c)** *For this part, consider instead a unity-feedback loop with $L(s)=\dfrac{K}{s+a}$ ($K,a>0$), output disturbance $W_{\text{out}}$, and sensor noise $V$.* Derive $S(s)$ and $\mathcal{T}(s)$ symbolically and verify $S(s)+\mathcal{T}(s)=1$. Compute the parameter sensitivity $S^{\mathcal{T}}_K(s)=\dfrac{K}{\mathcal{T}}\dfrac{\partial\mathcal{T}}{\partial K}$, evaluate it at DC ($s=0$) and in the high-frequency limit ($\omega\to\infty$), and explain why feedback reduces parameter sensitivity only where the loop gain $|L(j\omega)|$ is large.

> **What the exam may change.** The ODE coefficients and initial conditions in (a), the specific zero/pole placements in (b), or a different first- or second-order loop $L(s)$ in (c).

---

### Problem #4: Routh-Hurwitz Boundaries, Quartic Sign Changes, and Non-Gain Parameter Locus

*Source: FPE, 8th ed., §§3.6.3, 4.2, 5.6 (7th ed., §§3.6.3, 4.2, 5.6).*

**(a)** A unity-feedback loop has plant $G(s)=\dfrac{1}{s(s+4)^2}$ and proportional controller $D_c(s)=K>0$. Write the closed-loop characteristic polynomial and the Routh array, and find the exact range of $K>0$ for asymptotic stability. At the upper stability limit $K_u$, form the auxiliary polynomial to find the exact oscillation frequency $\omega_u$, and verify your result by factoring the characteristic polynomial at $K=K_u$.

**(b)** *For this part, suppose instead that a fourth-order closed loop has the characteristic polynomial*

$$
p(s)=s^4+4s^3+7s^2+12s+K,\qquad K>0.
$$

Construct the Routh array as a function of $K$ and determine the exact range of $K>0$ for asymptotic stability. At the upper boundary $K_u$, find the exact imaginary-axis roots using the auxiliary polynomial and factor $p(s)$ completely. Finally, determine the exact number of right-half-plane poles when $K>K_u$.

**(c)** *For this part, consider instead the plant $G(s)=\dfrac{1}{s(s+2)}$ in unity negative feedback with a PD controller $D_c(s)=4+K_Ds$, where the proportional gain is fixed at $4$ and the derivative gain $K_D\ge0$ is varied.*
1. Write the closed-loop characteristic equation and isolate $K_D$ into Evans form $1+K_DL_{0,K_D}(s)=0$. Identify the poles and finite zero of the auxiliary function $L_{0,K_D}(s)$, and explain how they differ physically from the open-loop poles of $G(s)$.
2. Using the root-locus rules for $K_D\ge0$, find the real-axis segment, the asymptote, the exact departure angle from the upper auxiliary pole, and the exact real-axis break-in point (with its value of $K_D$). Sketch the complete parameter locus with arrows showing increasing $K_D$.
3. Give the system type with respect to a reference input and find the velocity constant $K_v$ as a function of $K_D$. Does increasing $K_D$ change the steady-state ramp error here? Explain why or why not.

> **What the exam may change.** The plant and polynomial coefficients in (a) and (b). In (c), the plant and the varied parameter may differ, and that parameter may sit in the controller, the plant, or the sensor. Whatever the structure, derive the characteristic equation directly, and compute steady-state errors from $1-\mathcal{T}(s)$ whenever the feedback is not unity.

---

### Problem #5: Full Five-Rule Root-Locus Construction (Complex Poles), Trial-Point Check, and PD Zero Placement

*Source: FPE, 8th ed., §§5.1–5.4 (7th ed., §§5.1–5.4); course [Root Locus I](../../book-notes/root-locus-construction_student.md) and [Root Locus III](../../book-notes/root-locus-lead-pd_student.md).*

**(a)** Consider the unity-feedback loop $L(s)=KL_0(s)$ with $K>0$ and

$$
L_0(s)=\frac{1}{s(s^2+4s+8)}.
$$

Perform a **complete five-rule root-locus construction** by hand, showing every calculation in order:
1. **Rule 1 (starts, ends, symmetry):** List all open-loop poles and finite zeros, branch count, and symmetry.
2. **Rule 2 (real axis):** Identify every real-axis segment belonging to the locus.
3. **Rule 3 (asymptotes):** Compute the number of asymptotes, their exact angles $\phi_l$, and the exact centroid $\sigma_a$.
4. **Rule 4 (departure angles):** Using individual pole vectors, compute the exact departure angle from the upper complex pole (measured counterclockwise from the positive real axis), and state the departure angle from the lower pole by symmetry.
5. **Rule 5 (multiple-root check):** Form $K(s)=-1/L_0(s)$ and use $dK/ds=0$ to prove whether any real-axis breakaway or break-in points exist.
6. **Imaginary-axis crossing & sketch:** Use Routh's criterion (or $s=j\omega$) to find the exact stability boundary $K_u$, exact crossing frequencies $\pm j\omega_u$, and the third real pole at $K=K_u$. Draw a clearly labeled hand sketch of the complete root locus with arrows for increasing $K$.

**(b)** *For this part, consider instead the loop $L(s)=KL_0(s)$ with $K>0$ and*

$$
L_0(s)=\frac{1}{(s+1)(s+2)(s+4)}.
$$

Test whether the candidate point $s_0=-1+j\sqrt{3}$ lies on the positive root locus by computing each individual pole-vector angle explicitly. If it lies on the locus, use the magnitude condition to find the exact gain $K$, and use the sum-of-roots invariant to locate the third closed-loop pole without factoring a cubic.

**(c)** *For this part, consider instead the plant $G(s)=\dfrac{1}{s(s+2)}$ in unity negative feedback. We want dominant closed-loop poles at $s_d=-2+j2\sqrt{3}$.*
1. Compute $\arg G(s_d)$ using individual pole vectors to show that proportional control alone cannot place poles at $s_d$, and report the exact angle deficiency.
2. Place a PD controller $D_c(s)=K(s+z)$ ($z>0,K>0$) so that $s_d$ lies on the root locus. Find the exact zero location $z$ from the angle condition and the exact gain $K$ from the magnitude condition.
3. In one sentence, state how the closed-loop zero at $-z$ alters the step-response overshoot relative to the zero-free second-order formula for $\zeta=1/2$.

> **What the exam may change.** Different open-loop poles (and possibly zeros) in (a), which can change the real-axis segments, the sign of the departure angles, and whether breakaway points exist; a different $L_0(s)$ and candidate point in (b), possibly with follow-up quantities evaluated at the resulting gain; or a different plant and target pole $s_d$ in (c).

---

### Problem #6: Full Five-Rule Root-Locus Construction (Breakaway and Break-in) and Lead Compensation

*Source: FPE, 8th ed., §§5.2–5.4 (7th ed., §§5.2–5.4); Nise, 7th ed., §8.5.*

**(a)** Consider the unity-feedback loop $L(s)=KL_0(s)$ with $K>0$ and

$$
L_0(s)=\frac{s+3}{(s+1)^2}.
$$

Carry out a complete five-rule root-locus construction by hand:
1. Identify branch starts (with multiplicity), finite endpoint, real-axis segment, and the single asymptote.
2. Compute the departure angles from the double pole at $s=-1$ using Rule 4 (or Rule 5).
3. Form $K(s)=-1/L_0(s)$ and solve $dK/ds=0$ to find all real-axis multiple-root points, verify which satisfy Rule 2 and $K\ge0$, report $K$ at each accepted point, and specify the incoming and outgoing Rule 5 ray directions.
4. Draw a clearly labeled hand sketch of the complete locus with arrows for increasing $K$, and state the range of $K>0$ for asymptotic stability.

**(b)** *For this part, consider instead the double-integrator spacecraft plant $G(s)=\dfrac{1}{s^2}$ in unity negative feedback with a lead compensator*

$$
D_c(s)=K\frac{s+1}{s+p},\qquad p>1,\ K>0.
$$

Choose exact values of $p$ and $K$ so that two of the closed-loop poles sit at $s_d=-2\pm2j$, and find the exact location of the third closed-loop pole. Verify that your design is a valid lead compensator ($p>z$). *(Hint: match the closed-loop characteristic polynomial to $(s+a)(s^2+4s+8)$.)*

**(c)** Compare the high-frequency magnitude $|D_c(j\omega)|$ as $\omega\to\infty$ of your lead compensator from (b) with that of an ideal PD controller $D_{\text{PD}}(s)=K(s+1)$. Explain in two sentences why the pole at $-p$ is critical when the feedback sensor contains high-frequency measurement noise, and what happens to the closed-loop poles if $p$ is chosen too close to $z$.

> **What the exam may change.** Different pole and zero locations in (a), possibly with a different breakaway/break-in pattern or a $j\omega$-axis crossing; a different plant, target pole pair, or choice of which compensator parameter is fixed in (b).

---

### Problem #7: Lag and PI Compensation on the Root Locus

*Source: adapted from FPE, 8th ed., §5.4.2 (7th ed., §5.4.2), and course [Root Locus IV](../../book-notes/root-locus-lag-pi_student.md).*

**(a)** A unity-feedback loop has $G(s)=\dfrac{1}{s(s+4)}$ and baseline proportional gain $K=8$.
1. Verify that the baseline closed-loop poles are $s_d=-2\pm2j$, and compute the baseline velocity constant $K_v$ and unit-ramp steady-state error.
2. We wish to increase $K_v$ to $20\ \mathrm{s}^{-1}$ without appreciably moving the dominant poles at $-2\pm2j$ by cascading a lag compensator $D_{\text{lag}}(s)=\dfrac{s+z}{s+p}$ ($0<p<z$). State the required ratio $z/p$, propose concrete values for $z$ and $p$ (for example, choosing $z$ at least an order of magnitude smaller than $|s_d|$), and explain using the angle and magnitude conditions why placing both $z$ and $p$ near the origin leaves the dominant poles nearly unchanged.

**(b)** *For this part, suppose instead that a lag-compensated closed loop has a slow pole at $s=-p$ paired closely with a zero at $s=-z$, where $p=z+\epsilon$ and $0<\epsilon\ll z\ll 2$, giving*

$$
\frac{Y(s)}{R(s)}=\frac{8(p/z)(s+z)}{(s+p)(s^2+4s+8)}
\qquad\text{and}\qquad
\frac{Y(s)}{W(s)}=\frac{c}{(s+p)(s^2+4s+8)}
$$

for a unit-step reference $R(s)=1/s$ (with $W=0$) and a unit-step input disturbance $W(s)=1/s$ (with $R=0$), where $c>0$ is constant. Using the cover-up method, compute the exact symbolic residue of the slow pole $s=-p$ in $Y_r(s)=\frac{Y}{R}\frac{1}{s}$ and in $Y_w(s)=\frac{Y}{W}\frac{1}{s}$. Explain why the slow exponential tail $e^{-pt}$ is small in the step tracking response yet prominent in the disturbance response.

**(c)** *For this part, consider instead replacing the lag compensator by a PI controller $D_c(s)=K\dfrac{s+z}{s}$ ($K>0,z>0$) on the Type 0 plant $G(s)=\dfrac{1}{(s+1)(s+3)}$.*
1. Derive the closed-loop characteristic polynomial and use Routh's criterion to find the exact symbolic condition on $(K,z)$ for asymptotic stability. For what range of $z>0$ is the closed loop stable for *every* $K>0$?
2. Compare the steady-state step and ramp tracking errors of this PI design with those of a lag compensator on the same plant.

> **What the exam may change.** The baseline plant and $K_v$ multiplier in (a), the denominator polynomial in (b), or a different Type 0 plant in (c).

---

### Problem #8: Bode Plots, Low-Frequency Steady-State Errors, and Nonminimum-Phase Loops

*Source: FPE, 8th ed., §§6.1, 6.5 (7th ed., §§6.1, 6.5); course [Bode Plots](../../book-notes/frequency-response-bode_student.md) and [Steady-State Errors](../../book-notes/frequency-response-steady-state-errors_student.md).*

**(a)** Sketch by hand the asymptotic Bode magnitude (dB) and phase (degrees) plots over $0.01\le\omega\le1000\ \mathrm{rad/s}$ for

$$
L(s)=\frac{10(1+s/10)}{s(1+s)(1+s/100)}.
$$

Label every corner frequency, every magnitude slope (in dB/decade), the magnitude in dB at $\omega=0.1,1,10,100\ \mathrm{rad/s}$, and the low- and high-frequency phase limits. At $\omega=1\ \mathrm{rad/s}$, state the magnitude correction (in dB) from the simple pole corner and mark the approximate actual magnitude on your sketch.

**(b)** *For this part, consider instead the three low-frequency Bode magnitude asymptotes shown below, belonging to three different stable unity-feedback loops with positive low-frequency gains.*

![Three low-frequency Bode magnitude asymptotes labeled A, B, and C over 0.01 to 0.2 rad/s.](figures/sg8-lowfreq.svg)

For each trace (**A**, **B**, and **C**):
1. Read the slope (dB/decade) and identify the system type.
2. Use the exact dB value at $\omega=0.1\ \mathrm{rad/s}$ to find the finite, nonzero error constant ($K_p$, $K_v$, or $K_a$).
3. Give the exact steady-state error to a unit step $1(t)$, a unit ramp $t$, and a unit parabola $t^2/2$ (write "unbounded" where the error grows without limit).

**(c)** *For this part, compare the two unity-feedback loops*

$$
L_1(s)=\frac{1+s/10}{s(1+s)}
\qquad\text{and}\qquad
L_2(s)=\frac{1-s/10}{s(1+s)}.
$$

1. Prove algebraically that $|L_1(j\omega)|=|L_2(j\omega)|$ for every $\omega>0$.
2. Derive an exact formula for the phase difference $\Delta\phi(\omega)=\arg L_1(j\omega)-\arg L_2(j\omega)$, and evaluate $\Delta\phi$ at $\omega=10\ \mathrm{rad/s}$ and as $\omega\to\infty$.
3. Explain, referencing Bode's gain–phase relationship, why the $-20\text{ dB/decade}$ magnitude slope at high frequency accurately predicts the phase of $L_1$ but fails for $L_2$, and state what this penalty means for closed-loop stability.

> **What the exam may change.** The gain and corner frequencies in (a); the dB levels and slopes in (b); or the pole and zero locations in (c).

---

### Problem #9: Neutral Stability and the Nyquist Stability Criterion

*Source: FPE, 8th ed., §§6.2–6.3 (7th ed., §§6.2–6.3); course [Neutral Stability](../../book-notes/frequency-response-neutral-stability_student.md) and [Nyquist Plots](../../book-notes/frequency-response-nyquist_student.md).*

**(a)** Consider the open-loop unstable plant $G(s)=\dfrac{1}{(s-1)(s+2)}$ in unity negative feedback with controller $D_c(s)=K>0$.
1. Compute $\Re G(j\omega)$ and $\Im G(j\omega)$ symbolically for $\omega\ge0$, and show that for every $\omega>0$ the positive-frequency branch stays strictly in the third quadrant ($\Re<0, \Im<0$).
2. Evaluate $G(j\omega)$ at $\omega=0$, $\omega=1$, and $\omega\to\infty$, and sketch the complete Nyquist plot of $G(j\omega)$ (including negative frequencies and arrows for increasing $\omega$).
3. State $P$, count the net clockwise encirclements $N$ of $-1/K$ for each range of $K>0$, and use $Z=P+N$ to find the exact range of $K>0$ for closed-loop stability. Confirm with Routh's criterion.

**(b)** *For this part, suppose instead that an open-loop plant $G(s)$ has $P=1$ pole in the open right half-plane (and no poles on the imaginary axis), and its complete Nyquist plot for $L(s)=KG(s)$ at $K=1$ is shown below, with negative-real-axis crossings at $-1/2$ ($\omega=0$) and $-1/10$ ($\omega=3\ \mathrm{rad/s}$).*

![Complete Nyquist plot of G(j omega) on the left and a zoomed view near the origin on the right, with negative-real-axis crossings marked at -1/2 and -1/10.](figures/sg9-nyquist.svg)

1. Identify all distinct intervals of $K>0$ determined by where $-1/K$ lies relative to $-1/2$ and $-1/10$.
2. For *each* interval, report the net clockwise encirclement count $N$, compute $Z=P+N$, and classify closed-loop stability.
3. Explain in one or two sentences why this loop is *conditionally stable*—specifically, what happens if an actuator gain sags too low as well as if it rises too high.

**(c)** *For this part, consider instead the stable open-loop plant in $L(s)=\dfrac{K}{(s+1)^2(s+4)}$ with $K>0$.* Without constructing a Routh array, substitute $s=j\omega$ directly into $1+L(s)=0$ (separating real and imaginary parts) to find the exact phase-crossover frequency $\omega_{pc}$ and critical gain $K_u$. Then compute the exact gain margin (both as a linear factor and in dB) when the operating gain is set to $K=25$.

> **What the exam may change.** A different first- or second-order open-loop transfer function in (a); a different $P$ or crossing coordinates in (b); or a different integer-crossing cubic plant in (c).

---

### Problem #10: Stability Margins, Bode Reading and Gain–Phase Shaping, and Closed-Loop Bandwidth

*Source: FPE, 8th ed., §§6.1.2, 6.4–6.6 (7th ed., §§6.1.2, 6.4–6.6); course [Stability Margins](../../book-notes/frequency-response-stability-margins_student.md) and [Bode's Gain–Phase Relationship](../../book-notes/frequency-response-gain-phase_student.md).*

**(a)** A unity-feedback loop has the open-loop transfer function

$$
L(s)=\frac{2}{s(s+\sqrt{3})}.
$$

1. Solve $|L(j\omega_c)|=1$ analytically to find the exact gain-crossover frequency $\omega_c$.
2. Compute the exact phase margin $PM$ (in both degrees and radians) and explain why the gain margin is infinite ($GM=\infty$).
3. Suppose a digital vision pipeline introduces a pure time delay $e^{-s\tau}$ ($\tau>0$) into the loop. Explain why the delay leaves $\omega_c$ unchanged, and derive the exact maximum delay $\tau_{\max}$ (in seconds, as an exact multiple of $\pi$) the loop can tolerate before reaching neutral stability.

**(b)** *For this part, consider instead a stable unity-feedback loop $L(s)=KG(s)$, where the Bode plot of $G(s)$ (i.e., at $K=1$) is shown below.*

![Bode magnitude and phase plots of G(j omega) at K = 1 over 0.1 to 100 rad/s.](figures/sg10-bode.svg)

1. From the low-frequency magnitude asymptote, identify the system type and the velocity constant $K_v$ at $K=1$, and state the resulting steady-state error to a unit ramp.
2. Read the gain crossover $\omega_c$, phase margin $PM$, phase crossover $\omega_{pc}$, and gain margin $GM$ (both in dB and as a linear factor) at $K=1$.
3. What gain adjustment (in dB and as a clean linear multiplier $K$) achieves a phase margin of approximately $45^\circ$? State the new gain margin (in dB and linear) and the new $K_v$ after that gain adjustment.
4. Using Bode's gain–phase relationship, explain why lowering $K$ moved $\omega_c$ into a flatter magnitude-slope region and why that improved the phase margin.

**(c)** *For this part, consider instead a unity-feedback loop with $L(s)=\dfrac{\omega_n^2}{s(s+\sqrt{2}\,\omega_n)}$ ($\omega_n>0$).*
1. Derive the closed-loop transfer functions $\mathcal{T}(s)=Y/R$ and $S(s)=E/R$ symbolically, and identify $\zeta$ for $\mathcal{T}(s)$.
2. Using $\mathcal{T}=LS$, prove in two lines that $|\mathcal{T}(j\omega_c)|=|S(j\omega_c)|$ at the open-loop gain crossover $\omega_c$ of *any* unity-feedback loop.
3. Compute $|\mathcal{T}(j\omega)|^2$ symbolically and solve $|\mathcal{T}(j\omega_{BW})|=|\mathcal{T}(0)|/\sqrt{2}$ to obtain the exact closed-loop tracking bandwidth $\omega_{BW}$ in terms of $\omega_n$.
4. Find the exact resonant peak $M_r$ of $|\mathcal{T}(j\omega)|$, evaluate $|S(j\omega_n)|$ exactly, and compare $M_r$ with the unit-step overshoot $M_p$ from the formula sheet. Explain in one or two sentences why increasing $\omega_n$ improves tracking speed yet worsens high-frequency sensor-noise transmission.

> **What the exam may change.** A different loop with special-angle values in (a); a different printed Bode plot and target phase margin in (b); or a different damping ratio in (c). Be ready for either case on the formula sheet: $\zeta\ge1/\sqrt{2}$ (no resonant peak, $M_r=1$) or $\zeta<1/\sqrt{2}$ (finite $\omega_r$ and $M_r>1$).
