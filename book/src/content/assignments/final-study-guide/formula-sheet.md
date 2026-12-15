# ME404 Final Exam Formula Sheet (FPE Chapters 1–6.6)

This sheet is handed out with the final exam. It contains formulas and exact reference values only (no calculator is permitted). [Download the printable PDF](formula-sheet.pdf), which is the exact sheet attached to the exam. Notation: $D_c(s)$ controller, $G(s)$ plant, $H(s)$ sensor, $L=D_cG$ (or $D_cGH$) loop transfer function, $\mathcal{T}=Y/R$ complementary sensitivity, $S=1/(1+L)$ sensitivity, $E=R-Y$ system error, $W$ disturbance, $V$ sensor noise, $1(t)$ unit step.

## 1. Laplace transform

$$
F(s)=\int_{0^-}^{\infty}f(t)e^{-st}\,dt
$$

| $f(t)$, $t\ge0$ | $F(s)$ | $f(t)$, $t\ge0$ | $F(s)$ |
|---|---|---|---|
| $\delta(t)$ | $1$ | $e^{-at}$ | $\dfrac{1}{s+a}$ |
| $1(t)$ | $\dfrac1s$ | $te^{-at}$ | $\dfrac{1}{(s+a)^2}$ |
| $t$ | $\dfrac1{s^2}$ | $\sin\omega t$ | $\dfrac{\omega}{s^2+\omega^2}$ |
| $\dfrac{t^n}{n!}$ | $\dfrac{1}{s^{n+1}}$ | $\cos\omega t$ | $\dfrac{s}{s^2+\omega^2}$ |
| $e^{-\sigma t}\sin\omega t$ | $\dfrac{\omega}{(s+\sigma)^2+\omega^2}$ | $e^{-\sigma t}\cos\omega t$ | $\dfrac{s+\sigma}{(s+\sigma)^2+\omega^2}$ |

| Property | Time domain | Transform |
|---|---|---|
| Linearity | $\alpha f+\beta g$ | $\alpha F+\beta G$ |
| Derivative | $\dot f$ | $sF(s)-f(0^-)$ |
| Second derivative | $\ddot f$ | $s^2F(s)-sf(0^-)-\dot f(0^-)$ |
| Integral | $\int_{0}^{t}f(\tau)\,d\tau$ | $F(s)/s$ |
| Time delay | $f(t-\tau)1(t-\tau)$ | $e^{-s\tau}F(s)$ |
| Convolution | $\int_0^t h(t-\tau)u(\tau)\,d\tau$ | $H(s)U(s)$ |
| Exponential weight | $e^{-at}f(t)$ | $F(s+a)$ |
| Final Value Theorem | if **every pole of $sF(s)$ is strictly in the open LHP**: $\lim_{t\to\infty}f(t)=\lim_{s\to0}sF(s)$ | |
| Initial Value Theorem | $f(0^+)=\lim_{s\to\infty}sF(s)$ ($F$ strictly proper) | |

**Partial fractions.** For a simple pole $p_i$ of $F(s)$, the residue is $C_i=\left[(s-p_i)F(s)\right]_{s=p_i}$ (cover-up). Repeated poles and complex pairs: match coefficients or complete the square.

## 2. Frequency response and Fourier series

For a **stable** $G(s)$ driven by $u=A\cos\omega t$, the steady-state output is

$$
y_{ss}(t)=A\,|G(j\omega)|\cos\bigl(\omega t+\angle G(j\omega)\bigr).
$$

Periodic $u(t)$ with period $T$, $\omega_0=2\pi/T$: $u(t)=\sum_{k=-\infty}^{\infty}c_ke^{jk\omega_0t}$, $c_k=\dfrac1T\int_{t_0}^{t_0+T}u(t)e^{-jk\omega_0t}\,dt$, $c_{-k}=\overline{c_k}$ (real $u$), and $d_k=G(jk\omega_0)c_k$.

## 3. Block diagrams

Series $G_1G_2$; parallel $G_1+G_2$; negative feedback with forward $G$ and return $H$:

$$
\frac{Y}{R}=\frac{G}{1+GH}.
$$

Pickoff moved past $G$: insert $1/G$ on the moved branch. Summing junction moved past $G$: insert $G$ on the moved input. Reverse moves use the reciprocal. Or write the signal equation at each junction and eliminate internal signals.

## 4. Second-order and first-order time response

$$
\frac{\omega_n^2}{s^2+2\zeta\omega_ns+\omega_n^2},
\qquad
s=-\sigma\pm j\omega_d,
\qquad
\sigma=\zeta\omega_n,\quad
\omega_d=\omega_n\sqrt{1-\zeta^2},\quad
\zeta=\sin\theta
$$

where $\theta$ is the angle of the pole from the imaginary axis. Unit-step response for $0<\zeta<1$:

$$
y(t)=1-e^{-\sigma t}\left(\cos\omega_dt+\frac{\sigma}{\omega_d}\sin\omega_dt\right).
$$

| Specification | Formula | Notes |
|---|---|---|
| Rise time (10–90%) | $t_r\simeq\dfrac{1.8}{\omega_n}$ | fit near $\zeta\approx0.6$; $\omega_nt_r\approx1.1,\,1.6,\,2.1,\,3.4$ at $\zeta=0.1,\,0.5,\,0.7,\,1$ |
| Peak time | $t_p=\dfrac{\pi}{\omega_d}$ | exact, no zeros |
| Overshoot | $M_p=e^{-\pi\zeta/\sqrt{1-\zeta^2}}$ | exact, no zeros; $M_p=0$ for $\zeta\ge1$ |
| Settling time (1%) | $t_s\simeq\dfrac{4.6}{\sigma}$ | from the envelope; critically damped: $t_s\approx6.6/\omega_n$ |

| $\zeta$ | 0.4 | 0.5 | 0.6 | 0.7 | $1/\sqrt{2}\approx0.707$ | 0.8 |
|---|---|---|---|---|---|---|
| $M_p$ | 25% | 16% | 9.5% | 4.6% | 4.3% ($e^{-\pi}$) | 1.5% |

**First order** $\dfrac{\sigma}{s+\sigma}$: $y=1-e^{-\sigma t}$, $M_p=0$, $t_r=\dfrac{\ln9}{\sigma}\approx\dfrac{2.2}{\sigma}$, $t_s=\dfrac{\ln100}{\sigma}\approx\dfrac{4.6}{\sigma}$.

**Zeros and extra poles** ($z>0$, $y_0$ step response of zero-free $H_0$). LHP zero at $-z$: $H=\left(1+\dfrac sz\right)H_0$, $y=y_0+\dfrac1z\dot y_0$ (faster rise, larger overshoot). RHP zero at $+z$: $H=\left(1-\dfrac sz\right)H_0$, $y=y_0-\dfrac1z\dot y_0$ (initial undershoot). Extra LHP poles slow the rise.

## 5. Routh's criterion

$a(s)=a_ns^n+\dots+a_0$ with $a_n>0$. All roots in the open LHP **only if** every $a_i>0$, and **if and only if** every entry of the first column is strictly positive. The number of sign changes in the first column equals the number of open-RHP roots.

$$
\begin{array}{c|ccc}
s^n & a_n & a_{n-2} & a_{n-4}\\
s^{n-1} & a_{n-1} & a_{n-3} & a_{n-5}\\
s^{n-2} & b_1 & b_2 & \cdots\\
s^{n-3} & c_1 & c_2 & \cdots\\
\vdots
\end{array}
\qquad
b_1=\frac{a_{n-1}a_{n-2}-a_na_{n-3}}{a_{n-1}},\quad
b_2=\frac{a_{n-1}a_{n-4}-a_na_{n-5}}{a_{n-1}},\quad
c_1=\frac{b_1a_{n-3}-a_{n-1}b_2}{b_1}.
$$

Cubic $s^3+a_2s^2+a_1s+a_0$: stable iff $a_2,a_1,a_0>0$ and $a_2a_1>a_0$. If an entire row vanishes, form the **auxiliary polynomial** from the row above; its roots are roots of $a(s)$, and the zero row is replaced by its derivative.

## 6. Feedback properties and sensitivity

$$
S=\frac{1}{1+L},\qquad
\mathcal{T}=\frac{L}{1+L},\qquad
S+\mathcal{T}=1,\qquad
\mathcal{T}=LS\quad(\text{unity feedback}).
$$

Unity feedback with input disturbance $W_{\text{in}}$, output disturbance $W_{\text{out}}$, and sensor noise $V$:

$$
Y=\mathcal{T}R+GS\,W_{\text{in}}+S\,W_{\text{out}}-\mathcal{T}V,
\qquad
E=R-Y=S\,R-GS\,W_{\text{in}}-S\,W_{\text{out}}+\mathcal{T}V.
$$

Sensitivity of $\mathcal{T}$ to parameter $K$: $S^{\mathcal{T}}_K=\dfrac{K}{\mathcal{T}}\dfrac{d\mathcal{T}}{dK}$. Open loop: $S^{\mathcal{T}}_G=1$. Unity feedback: $S^{\mathcal{T}}_G=S=\dfrac{1}{1+L}$.

## 7. System type and steady-state error

Unity feedback, reference $r=t^k/k!$, stable closed loop. Write $L(s)=\dfrac{L_o(s)}{s^n}$ with $L_o(0)\ne0$: **Type $n$**.

| Type | step error | ramp error | parabola error | constant |
|---|---|---|---|---|
| 0 | $\dfrac{1}{1+K_p}$ | $\infty$ | $\infty$ | $K_p=\lim_{s\to0}L$ |
| 1 | $0$ | $\dfrac{1}{K_v}$ | $\infty$ | $K_v=\lim_{s\to0}sL$ |
| 2 | $0$ | $0$ | $\dfrac{1}{K_a}$ | $K_a=\lim_{s\to0}s^2L$ |

General structure (non-unity sensor $H$, feedforward, etc.): $e_{ss}=\lim_{s\to0}\dfrac{1-\mathcal{T}(s)}{s^k}$ for $r=t^k/k!$; Type $k$ when this limit is a nonzero constant. For a disturbance ($R=0$), $T_w=\dfrac{E}{W}=-\dfrac{Y}{W}=s^nT_{o,w}$ ($T_{o,w}(0)\ne0$): Type $n$ with respect to $W$; error to $w=t^k/k!$ is $0$ ($n>k$), $T_{o,w}(0)$ ($n=k$), unbounded ($n<k$).

## 8. PID control

$$
D_c(s)=k_P+\frac{k_I}{s}+k_Ds=k_P\left(1+\frac{1}{T_Is}+T_Ds\right),\qquad k_I=\frac{k_P}{T_I},\quad k_D=k_PT_D.
$$

## 9. Root locus (FPE Ch. 5)

Evans form: $1+KL_0(s)=0$ with $L_0(s)=\dfrac{b(s)}{a(s)}$, monic $a,b$, $\deg a=n$, $\deg b=m$, $K>0$ (positive $180^\circ$ locus).

- **Angle condition:** $\arg L_0(s)=\sum_i\psi_i-\sum_i\phi_i=180^\circ+360^\circ k$ ($k\in\mathbb{Z}$), where $\psi_i=\angle(s-z_i)$ and $\phi_i=\angle(s-p_i)$.
- **Magnitude condition:** $K=\dfrac{1}{|L_0(s)|}=\dfrac{\prod_i|s-p_i|}{\prod_i|s-z_i|}$.

**Five construction rules (positive locus, $K>0$):**

1. **Starts and ends:** $n$ branches start ($K\to0^+$) at the poles of $L_0$; $m$ end ($K\to\infty$) at the finite zeros of $L_0$; $n-m$ go to $\infty$. Symmetric about the real axis.
2. **Real axis:** A real-axis segment lies on the locus iff the total number of real open-loop poles and zeros to its **right** is **odd**.
3. **Asymptotes ($n>m$):** $n-m$ rays from the real-axis centroid $\sigma_a$ at angles $\phi_l$:
   $$
   \sigma_a=\frac{\sum p_i-\sum z_i}{n-m},
   \qquad
   \phi_l=\frac{180^\circ+360^\circ(l-1)}{n-m},\quad l=1,\dots,n-m.
   $$
4. **Departure / arrival angles** (multiplicity $q$):
   $$
   q\,\phi_{l,\text{dep}}=\sum\psi_i-\sum_{i\ne\text{dep}}\phi_i-180^\circ-360^\circ(l-1),
   \qquad
   q\,\psi_{l,\text{arr}}=\sum\phi_i-\sum_{i\ne\text{arr}}\psi_i+180^\circ+360^\circ(l-1).
   $$
5. **Multiple roots:** Branches arrive at and depart from a root of multiplicity $q$ along $2q$ equally spaced rays separated by $180^\circ/q$. Real-axis breakaway/break-in candidates satisfy $\dfrac{dK}{ds}=0$ where $K(s)=-1/L_0(s)$ (accept only points on a Rule 2 segment with $K\ge0$).

**Sum-of-roots invariant:** When $n-m\ge2$, the sum of all closed-loop poles equals $\sum p_i$, independent of $K$.

**Compensators:** PD $D_c=K(s+z)$; Lead $D_c=K\dfrac{s+z}{s+p}$ ($0<z<p$); Lag $D_c=\dfrac{s+z}{s+p}$ ($0<p<z$); PI $D_c=K\dfrac{s+z}{s}$.

## 10. Frequency response, stability margins, and closed-loop bandwidth (FPE §§6.1–6.6)

- **Decibels:** $M=20\log_{10}|L(j\omega)|$, $|L(j\omega)|=10^{M/20}$.
- **Bode building blocks ($\omega_0>0$):**
  - Integrator $1/s^n$: slope $-20n\text{ dB/dec}$, constant phase $-90n^\circ$.
  - Simple LHP pole $\dfrac{1}{1+s/\omega_0}$: $0\text{ dB}$ for $\omega<\omega_0$, $-20\text{ dB/dec}$ for $\omega>\omega_0$ (exact $-3\text{ dB}$ at $\omega_0$); phase transitions linearly in $\log\omega$ from $0^\circ$ at $0.1\omega_0$ through $-45^\circ$ at $\omega_0$ to $-90^\circ$ at $10\omega_0$.
  - Simple LHP zero $(1+s/\omega_0)$: opposite signs ($+20\text{ dB/dec}$, $+45^\circ$ at $\omega_0$, $+90^\circ$ at $10\omega_0$).
  - Simple RHP zero $(1-s/\omega_0)$: **same magnitude** as $(1+s/\omega_0)$, **opposite phase** ($\arg(1-j\omega/\omega_0)=-\tan^{-1}(\omega/\omega_0)$, $-45^\circ$ at $\omega_0$, $-90^\circ$ at high $\omega$).
- **Low-frequency Bode asymptotes (stable unity feedback):** Type 0 $\to |L|\approx K_p$ ($0\text{ dB/dec}$); Type 1 $\to |L|\approx K_v/\omega$ ($-20\text{ dB/dec}$); Type 2 $\to |L|\approx K_a/\omega^2$ ($-40\text{ dB/dec}$).
- **Neutral stability:** $1+L(j\omega)=0 \iff |L(j\omega)|=1$ ($0\text{ dB}$) and $\arg L(j\omega)=-180^\circ\pmod{360^\circ}$.
- **Nyquist criterion:** $Z=P+N$, where $P$ = open-loop poles strictly in open RHP, $N$ = net **clockwise** encirclements of $-1$ (for $L$) or $-1/K$ (for $G$), $Z$ = closed-loop poles in open RHP (asymptotic stability requires $Z=0$ and no $j\omega$-axis roots). Indenting rightward around $1/s^m$ at $s=0$ maps to a large CW arc sweeping $m\pi$ radians.
- **Stability margins (nominal closed loop stable):**
  - Gain crossover $\omega_c$: $|L(j\omega_c)|=1$ ($0\text{ dB}$). **Phase margin:** $PM=180^\circ+\arg L(j\omega_c)$.
  - Phase crossover $\omega_{pc}$: $\arg L(j\omega_{pc})=-180^\circ$. **Gain margin:** $GM=\dfrac{1}{|L(j\omega_{pc})|}$, $GM_{\text{dB}}=-20\log_{10}|L(j\omega_{pc})|$.
  - **Vector margin:** $d_v=\min_\omega|1+L(j\omega)|$.
  - **Pure time delay** $e^{-s\tau}$: $|e^{-j\omega\tau}|=1$, $\arg(e^{-j\omega\tau})=-\omega\tau\text{ rad}$. Max tolerable delay: $\tau_{\max}=\dfrac{PM_{\text{rad}}}{\omega_c}$.
- **Bode's gain–phase relationship** (stable, minimum-phase, positive DC gain): $\arg G(j\omega)\approx n\cdot90^\circ$, where $n=\dfrac{d\ln|G|}{d\ln\omega}$ is the local log–log slope ($-20\text{ dB/dec}\iff n=-1\implies\approx-90^\circ$). Design rule: maintain $\approx-20\text{ dB/dec}$ over a decade around $\omega_c$.
- **Closed-loop frequency response & bandwidth:**
  - **Tracking bandwidth** $\omega_{BW}$: first descending crossing of $|\mathcal{T}(j\omega_{BW})|=\dfrac{|\mathcal{T}(0)|}{\sqrt{2}}$ ($-3\text{ dB}$).
  - **Disturbance-rejection bandwidth** $\omega_{DRB}$: crossing where $|S(j\omega_{DRB})|=\dfrac{1}{\sqrt{2}}$.
  - At loop crossover $\omega_c$: $|L(j\omega_c)|=1 \implies |\mathcal{T}(j\omega_c)|=|S(j\omega_c)|$.
  - Zero-free second-order resonant peak: $M_r=\dfrac{1}{2\zeta\sqrt{1-\zeta^2}}$ at $\omega_r=\omega_n\sqrt{1-2\zeta^2}$ for $0<\zeta<1/\sqrt{2}$; $M_r=1$ for $\zeta\ge1/\sqrt{2}$.
  - Rough damping estimate (no-zero second-order, $PM\lesssim70^\circ$): $\zeta\approx\dfrac{PM}{100}$ ($PM$ in degrees).

## 11. Exact reference values (no calculator)

| $\theta$ | $0^\circ\;(0)$ | $30^\circ\;(\pi/6)$ | $45^\circ\;(\pi/4)$ | $60^\circ\;(\pi/3)$ | $90^\circ\;(\pi/2)$ |
|---|---|---|---|---|---|
| $\sin\theta$ | $0$ | $1/2$ | $1/\sqrt{2}$ | $\sqrt{3}/2$ | $1$ |
| $\cos\theta$ | $1$ | $\sqrt{3}/2$ | $1/\sqrt{2}$ | $1/2$ | $0$ |
| $\tan\theta$ | $0$ | $1/\sqrt{3}$ | $1$ | $\sqrt{3}$ | $\infty$ |

| Linear ratio $r$ | $1$ | $\sqrt{2}$ | $2$ | $4$ | $5=10/2$ | $8$ | $10$ | $100$ |
|---|---|---|---|---|---|---|---|---|
| $20\log_{10}r$ (dB) | $0$ | $3\;(3.01)$ | $6\;(6.02)$ | $12\;(12.04)$ | $14\;(13.98)$ | $18\;(18.06)$ | $20$ | $40$ |

*(Multiplying ratios adds dB; inverting a ratio negates dB: e.g., $1/2\leftrightarrow-6\text{ dB}$, $1/5\leftrightarrow-14\text{ dB}$.)*

**Constants:** $\ln2\approx0.693$, $\ln9\approx2.20$, $\ln100\approx4.61$, $\pi\approx3.14$, $e^{-\pi}\approx0.0432$, $1/\sqrt{2}\approx0.707$, $\sqrt{2}\approx1.414$, $\sqrt{3}\approx1.732$.
