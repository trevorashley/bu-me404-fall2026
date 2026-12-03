# Root locus: read, predict, and check (complete answer key)

**ME404 | 105-minute individual activity | Unpublished instructor copy**

Use this key to review each 2-minute checkpoint and prepare the MATLAB demonstrations. The first 45 PDF pages match the student worksheet. Complete derivations follow the facilitation notes so that the reasoning and intermediate calculations are available during lecture.

Companion student page: [Root locus: read, predict, and check](root-locus-gain-design.md). MATLAB helper: [root_locus_check.m](root_locus_check.m). This key is stored beside the activity but is not listed in `book/src/SUMMARY.md`. Its figures and verification scripts are in `root-locus-gain-design-answers-assets/`. Building with `bash scripts/build_book.sh` excludes the unlisted answer and strips its supporting assets from `docs/`. To release the solution, add a Solutions entry to `SUMMARY.md` and rebuild. Keep the answer and its assets uncommitted until release is intended.

## Facilitation and coverage

Use one 105-minute lecture. Students work individually on landscape worksheets, and the instructor runs MATLAB. Open with 5 minutes to preview the schedule, notation, and toolkit.

Each of the six rounds opens with a 1-minute introduction to its context, tasks, and learning objectives. Students then complete four 2-minute individual checkpoints. Review the first three for 1 minute each, and review the fourth during the 2-minute MATLAB demonstration. Close the round with a 1-minute regroup that explains the results and their connection to another concept or application. The introduction and regroup pages contain no written-response prompts. Finish with four 2-minute exit responses and 2 minutes of final review:

$$5+6[1+3(2+1)+2+2+1]+4(2)+2=105\text{ minutes}.$$

**Table A.1.** Lecture timing and worksheet pages.

| Elapsed time | Round | Worksheet / answer-panel pages |
|---|---|---|
| 0–5 min | Opening and toolkit | 1–2 |
| 5–20 min | 1. Controller zero | 3–9 |
| 20–35 min | 2. Added controller pole | 10–16 |
| 35–50 min | 3. Flexible modes | 17–23 |
| 50–65 min | 4. Complex repeated roots | 24–30 |
| 65–80 min | 5. Motor performance | 31–37 |
| 80–95 min | 6. Cubic design and tracking | 38–44 |
| 95–105 min | Four exit responses and final review | 45 |

During the first three reviews, ask for one answer and its reason, reveal the matching answer panel, and let students correct in a second color. Keep each review to 1 minute. At the start of the demonstration, briefly reveal the checkpoint 4 answer, then show the prepared MATLAB results. Students record observations and corrections on the demonstration page. Use the regroup page to explain the takeaway without assigning another written response.

The next checkpoint page includes the preceding steps' corrected plot, so students add only the current step. The supplied derivatives, angle arithmetic, substitutions, and local results replace lengthy derivations in the timed student work. Complete derivations remain below. Optional extensions are outside the lecture schedule. Preserve all six core rounds and the final synthesis.

Before class, add the activity folder to the MATLAB path, confirm that Control System Toolbox is available, and prepare the figures and pole tables. Prepare the checkpoint 4 answer and demonstration figures together so that the combined review and check fits within 2 minutes. During each introduction, highlight the purpose and objectives rather than reading every task aloud. Use the matching answer panels as a fallback if MATLAB is unavailable. Each student keeps a named worksheet with observations, corrections, and four exit responses.

**Table A.2.** Prepared MATLAB calls and demonstration focus.

| Round | Prepared instructor call | Focus during the 2-minute check |
|---|---|---|
| 1 | `root_locus_check(1,1)` | Same poles, different numerators and overshoot |
| 2 | `root_locus_check(2,27)` | Three shapes on equal scales; the triple root |
| 3 | `root_locus_check(3)` | Flexible-mode zooms; all five poles at 100 and 200 |
| 4 | `root_locus_check(4,4)` and `root_locus_check(4,25/4)` | Both events and exact multiplicities |
| 5 | `root_locus_check(5,1)` | Fixed real part; increased overshoot at gain 5 |
| 6 | `result = root_locus_check(6,224/27)`, then `pole(feedback(40*result.L0,1))` | Actual pair versus complete response; all poles at the accuracy gain |

The first 45 pages of the student and answer PDFs correspond page for page. The answer PDF then appends this complete reference. The separate [projection panels](root-locus-gain-design-answers-assets/root-locus-gain-design-answers-panels.pdf) contain only those 45 pages. Edit shared introductions, checkpoint prompts, concise answers, and regroup content in `worksheet_content.py`, the progressive plots in `worksheet_plots.py`, and layout and website generation in `build_materials.py`. Edit full derivations in this file. The builder keeps the website and worksheets consistent.

**Table A.3.** Connections between each round and the course notes.

| Round | Correspondence to lecture II | Main discussion point |
|---|---|---|
| 1 | §1; FPE Example 5.3 and proportional baseline | A zero supplies damping but changes the numerator too |
| 2 | §2; FPE Examples 5.4–5.7 | Moving the lead pole changes locus topology |
| 3 | §3; FPE Examples 5.8–5.9 | Nearby zeros reverse flexible-mode departure |
| 4 | §4; FPE Example 5.10 | Repeated roots need not be real |
| 5 | §§5–6; normalized motor from FPE Example 5.1 | One gain cannot move a fixed-real-part branch left |
| 6 | §§7–9; course cubic | Damping, full response, and tracking are separate checks |

Assume negative unity feedback, normalized signals, zero initial conditions for forced responses, seconds, and positive operating gains. All characteristic polynomials below retain the full order before cancellations. At zero gain the original integrator modes remain, so zero gain is not an asymptotically stable operating point. Use 10–90% rise time and the 1% settling band.

Sources checked: Franklin, Powell, and Emami-Naeini (FPE), *Feedback Control of Dynamic Systems*, 8th edition, §5.3, Examples 5.3–5.10, against the 7th edition, §5.3, pp. 252–264; Nise, *Control Systems Engineering*, 7th edition, §§8.6–8.7, especially the warning on p. 407 about applying second-order formulas to higher-order systems with zeros. The motor and cubic match the course's lecture-II notation. Connections to later lectures follow the current proportional-derivative (PD), lead, lag, and proportional-integral (PI) notes. This activity identifies the need for compensation without requiring a new compensator design. No reference PDF is distributed with the activity.

## 1. A zero supplies damping

### Proportional baseline

With $G=1/s^2$ and $D_c=K$,

$$
1+\frac K{s^2}=0\quad\Longrightarrow\quad P=s^2+K,
\qquad s=\pm j\sqrt K.
$$

Two branches start at the double origin. There are no finite zeros or real-axis portions. The two asymptotes have centroid zero and directions $\pm90^\circ$. In this example, they coincide with the locus. Arrows point upward and downward as $K$ increases. For every positive gain, simple imaginary-axis poles give undamped motion, not asymptotic stability. The forced transfer function $K/(s^2+K)$ is not bounded-input, bounded-output (BIBO) stable. The gain changes frequency without producing decay.

### PD construction and gain selection

For $D_c=K(s+1)$,

$$
P=s^2+Ks+K,\qquad
K(s)=-\frac{s^2}{s+1},\qquad
\frac{dK}{ds}=-\frac{s(s+2)}{(s+1)^2}.
$$

The controller acts on the tracking error according to $u=K(r-y)+K(\dot r-\dot y)$. The two coefficients are numerically equal under the stated normalization, but derivative gain has an extra unit of time relative to proportional gain. The ideal reference step produces an impulse in $u$ through $\dot r$, although the output remains continuous. Round 2's proper controller avoids this ideal impulse.

There are two branches from the double origin, one finite endpoint at $-1$, and one endpoint at infinity along the negative real axis. The real-axis locus is $s<-1$. The single asymptote's centroid is $[0+0-(-1)]/1=1$. This reference point does not imply an unstable root at large gain. The escaping root satisfies $s\sim-K+1$.

Near zero, $s^2+K\simeq0$, so the departure rays are $\pm90^\circ$. The nontrivial stationary-gain point is $s=-2$, on the real-axis locus, where $K=4$ and $P=(s+2)^2$. For $0<K<4$ the roots are

$$
s=-\frac K2\pm j\sqrt{K-\frac{K^2}{4}}.
$$

They leave zero, curve left, and meet vertically at $-2$. For $K>4$, both roots are real: one moves right toward $-1$, the other left to $-\infty$. Positive coefficients in this quadratic give asymptotic stability for every $K>0$.

Match $s^2+2\zeta\omega_ns+\omega_n^2$:

$$
\omega_n=\sqrt K,\qquad \zeta=\frac{\sqrt K}{2}.
$$

Thus $\zeta=1/2$ requires $K=1$ and gives $s=-1/2\pm j\sqrt3/2$. The standard no-zero model predicts $M_p=e^{-\pi/\sqrt3}=0.16303$, but the complete transfer function has a zero:

$$
\mathcal T_{\rm PD}=\frac{s+1}{s^2+s+1},\qquad
\mathcal T_2=\frac1{s^2+s+1}.
$$

Although the poles and DC gains agree, the zero changes the step response. Partial fractions give

$$
\frac{\mathcal T_{\rm PD}}s=\frac1s-\frac{s}{s^2+s+1},
$$

$$
y_{\rm PD}(t)=1-e^{-t/2}\left[
\cos\frac{\sqrt3t}{2}-\frac1{\sqrt3}\sin\frac{\sqrt3t}{2}\right].
$$

Differentiating,

$$
\dot y_{\rm PD}=e^{-t/2}\left[
\cos\frac{\sqrt3t}{2}+\frac1{\sqrt3}\sin\frac{\sqrt3t}{2}\right].
$$

The first maximum has $\sqrt3t_p/2=2\pi/3$, hence $t_p=4\pi/(3\sqrt3)$ and

$$
M_{p,\rm PD}=e^{-2\pi/(3\sqrt3)}\approx0.29844.
$$

Actual overshoot is 29.84%, versus 16.30% for the no-zero pair. The zero changes the modal amplitudes and the initial slope, which is 1 for the PD response and 0 for the no-zero response.

If a student instead uses measured-velocity feedback, $u=K(r-y)-K\dot y$, the plant equation gives $s^2Y=KR-KY-KsY$, hence $Y/R=K/(s^2+Ks+K)$. This has the same characteristic polynomial but a different numerator. At $K=1$ it is exactly the comparison model $\mathcal T_2$. Thus the 29.84% result applies specifically to PD acting on the tracking error. Derivative feedback on measured velocity gives a different reference response.

### Optional derivation of the circular locus

Set $s=x+jy$, $y\ne0$. The imaginary part of $s^2+Ks+K=0$ is $y(2x+K)=0$, so $K=-2x$. The real part then gives

$$
x^2-y^2-2x^2-2x=0
\quad\Longrightarrow\quad (x+1)^2+y^2=1.
$$

The complex locus is the circle of radius 1 centered at $-1$, with the upper and lower arcs running from 0 to $-2$. The real branches after break-in complete the locus. Check with `root_locus_check(1,1)`.

**Listen for:** "A zero always improves the response." It moves this locus left, but the full numerator changes overshoot and control effort too.

![Figure A.1. Proportional and PD double-integrator root loci.](root-locus-gain-design-answers-assets/figures/round-1-1.png)

**Figure A.1.** Proportional and PD double-integrator root loci.

![Figure A.2. Complete PD response compared with the no-zero system having the same poles.](root-locus-gain-design-answers-assets/figures/round-1-2.png)

**Figure A.2.** Complete PD response compared with the no-zero system having the same poles.

## 2. An added lead pole

The loop and characteristic polynomial are

$$
L=K\frac{s+1}{s^2(s+p)},\qquad
P=s^3+ps^2+Ks+K,\qquad
K(s)=-\frac{s^2(s+p)}{s+1}.
$$

For each fixed $p>1$, three branches start at $0,0,-p$. One ends at $-1$ and two go to infinity. The only real-axis portion is $-p<s<-1$. The two asymptotes have

$$
\sigma_a=\frac{-p-(-1)}2=\frac{1-p}{2},\qquad \theta=\pm90^\circ.
$$

Near zero, $ps^2+K\simeq0$, so the departures are $\pm90^\circ$. The branch from $-p$ initially moves right along the real axis.

Differentiate without dropping the quotient denominator:

$$
\frac{dK}{ds}
=-\frac{(3s^2+2ps)(s+1)-(s^3+ps^2)}{(s+1)^2}
=-\frac{s[2s^2+(p+3)s+2p]}{(s+1)^2}.
$$

Exclude the starting root $s=0$ at $K=0$. The remaining candidates are

$$
s_b=\frac{-(p+3)\pm\sqrt{(p-1)(p-9)}}4.
$$

**Table A.4.** Lead-controller meeting points, gains, and centroids.

| $p$ | Candidates and gains | Interpretation | Centroid |
|---|---|---|---|
| 12 | $(-15+\sqrt{33})/4=-2.31386$, $K=39.47079$; $(-15-\sqrt{33})/4=-5.18614$, $K=43.77921$ | First a vertical break-in, then a real-axis breakaway | $-5.5$ |
| 9 | $s=-3$, $K=27$ | A triple-root transition | $-4$ |
| 4 | No real nonzero candidates | No positive-gain real-axis meeting | $-1.5$ |

For $p=12$, both points lie between $-12$ and $-1$, and both gains are positive. At the lower gain, the pair from zero meets at $-2.31386$. One root then moves right toward the zero, and the other moves left. It meets the root moving right from $-12$ at $-5.18614$. That pair leaves vertically and heads toward the two asymptotes. Arrows must reflect this order in gain, not order along the real axis.

For $p=4$, the pair from zero stays complex and approaches the vertical asymptotes. The real branch moves from $-4$ to $-1$.

For $p=9$,

$$
P(s,27)=s^3+9s^2+27s+27=(s+3)^3.
$$

All three roots meet at $-3$. To recover local directions, set $s=-3+\delta$, $K=27+\varepsilon$:

$$
P=\delta^3+\varepsilon(\delta-2)=0
\quad\Longrightarrow\quad \delta^3\simeq2\varepsilon.
$$

Before the event, $\varepsilon<0$, the rays from the repeated point toward the approaching roots are $180^\circ,\pm60^\circ$. Their directions of motion into the point are $0^\circ,\pm120^\circ$. After the event, $\varepsilon>0$, outgoing rays are $0^\circ,\pm120^\circ$. One root moves toward the zero, while the upper and lower members of the conjugate pair move northwest and southwest, respectively. Clearly distinguish a ray pointing *from* the event toward an incoming branch from the velocity pointing *into* the event.

### Optional derivation of the transition and stability condition

The discriminant is $(p+3)^2-16p=(p-1)(p-9)$. For $p>1$, real candidates exist only for $p\ge9$. At $p=9$ they merge. For $1<p<9$, no real meeting occurs. The other algebraic boundary $p=1$ is a pole-zero cancellation, outside the three designs compared.

For the cubic, the Routh first column is

$$
1,\quad p,\quad\frac{pK-K}{p}=\frac{K(p-1)}p,\quad K.
$$

All entries are positive for $p>1$ and $K>0$. Thus all three supplied designs are stable at every positive gain, although their damping and topology differ. A pole moving closer from the far left can push the relevant branches right without crossing into the right half-plane (RHP). The lead and ideal PD controllers use different gain normalizations because $K_{\rm lead}/p$ approximates $K_{\rm PD}$ at low frequency. Compare shapes or account for this factor when comparing numerical gains.

Run `root_locus_check(2)` to compare the loci, or use `root_locus_check(2,27)` to inspect the roots at a common gain. This covers the purpose of FPE Example 5.7. The seventh edition uses `rltool`, and the eighth uses `sisotool`. The supplied helper performs the comparison without either interactive tool.

![Figure A.3. Lead loci for p equal to 12, 9, and 4 on common axis scales.](root-locus-gain-design-answers-assets/figures/round-2-1.png)

**Figure A.3.** Lead loci for p equal to 12, 9, and 4 on common axis scales.

## 3. Flexible-mode zeros and departure direction

Both loops have five branches starting at $0,0,-12,-0.1\pm6.6j$. Their real-axis portion is $-12<s<-1$.

For the collocated loop, three branches end at finite zeros $-1,-0.1\pm6j$, leaving two asymptotes:

$$
\sigma_a=\frac{-12.2-(-1.2)}{5-3}=-5.5,
\qquad \theta=\pm90^\circ.
$$

For the noncollocated loop, one branch ends at $-1$, leaving four asymptotes:

$$
\sigma_a=\frac{-12.2-(-1)}4=-2.8,
\qquad\theta=45^\circ,135^\circ,225^\circ,315^\circ.
$$

At $p_f=-0.1+6.6j$, the exact vector angles are:

**Table A.5.** Vector angles at the upper flexible pole.

| Other location | Vector to $p_f$ | Angle |
|---|---|---|
| Zero $-1$ | $0.9+6.6j$ | $82.23483^\circ$ |
| Each origin pole | $-0.1+6.6j$ | $90.86805^\circ$ each |
| Pole $-12$ | $11.9+6.6j$ | $29.01371^\circ$ |
| Conjugate flexible pole | $13.2j$ | $90^\circ$ |
| Zero $-0.1+6j$, collocated only | $0.6j$ | $90^\circ$ |
| Zero $-0.1-6j$, collocated only | $12.6j$ | $90^\circ$ |

Thus the noncollocated departure is

$$
\phi_n=180+82.23483-[2(90.86805)+29.01371+90]
=-38.51498^\circ.
$$

The collocated zeros add $180^\circ$:

$$
\phi_c=-38.51498^\circ+180^\circ=141.48502^\circ.
$$

The upper branch initially moves up and left in the collocated model, but down and right in the noncollocated model. Reflect across the real axis for the lower branches. The exact numbers differ slightly from FPE's figure-based $142.6^\circ$ and $-37.4^\circ$, which approximate several angles by $90^\circ$. The qualitative conclusions agree in both editions. Use the exact vector coordinates rather than reproduce their rounding.

The noncollocated branch begins at real part $-0.1$, so moving right does not imply instability at every positive gain. A finite gain is needed to reach the imaginary axis. An initially leftward departure also gives only local information, so inspect the entire locus and all roots at the proposed gain. Both collocated cases checked below are stable. Those checks apply to the stated model and gains.

The supplied plants also have different low-frequency scaling. In these normalized models,

$$
G_c(s)\sim\frac{36.01}{43.57s^2},\qquad
G_n(s)\sim\frac1{43.57s^2},\qquad
D_c(s)\sim\frac K{12}.
$$

Thus matching the low-frequency loop coefficients would require $K_n=36.01K_c$. Table A.6 checks the stated models at equal numerical gains. Their different low-frequency scalings prevent interpreting this as a comparison at equal bandwidth or actuator effort. Multiplying either plant by a positive constant rescales $K$ in $A+KB=0$ while leaving the locus and departure directions unchanged. The reversal of departure direction therefore comes from the zeros, not this scale factor.

`root_locus_check(3)` compares full loci, flexible-mode zooms, and all poles at $K=100,200$. Both collocated settings are stable. The noncollocated model is stable at 100 and unstable at 200. A rigid-body $1/s^2$ approximation omits the flexible pole pair and cannot expose this limit.

**Table A.6.** All closed-loop poles and stability at the specified gains.

| Model and gain | All five poles, rounded | Stable? |
|---|---|---|
| Collocated, 100 | $-1.18183$; $-4.72164\pm7.59510j$; $-0.78744\pm6.12183j$ | Yes |
| Collocated, 200 | $-1.07620$; $-5.17347\pm12.81177j$; $-0.38843\pm5.90790j$ | Yes |
| Noncollocated, 100 | $-11.95839$; $-0.08922\pm0.43253j$; $-0.03158\pm6.54778j$ | Yes |
| Noncollocated, 200 | $-11.91606$; $-0.18248\pm0.60353j$; $+0.04051\pm6.49746j$ | No |

For an optional quantitative check, the noncollocated polynomial is

$$
P=s^5+12.2s^4+45.97s^3+522.84s^2+Ks+K.
$$

At $s=j\omega$, the real and imaginary parts give, for $\omega>0$,

$$
12.2\omega^4-522.84\omega^2+K=0,
\qquad \omega^4-45.97\omega^2+K=0.
$$

Eliminate $K$:

$$
11.2\omega^4-476.87\omega^2=0
\quad\Longrightarrow\quad
\omega^2=\frac{47687}{1120},
$$

$$
\omega\approx6.52516,\qquad
K=45.97\omega^2-\omega^4\approx144.43717.
$$

This is the only positive-gain nonzero imaginary crossing. At small positive gain the origin pair has $s\simeq\pm j\sqrt{K/522.84}+cK$, where

$$
c=\frac{45.97-522.84}{2(522.84)^2}<0.
$$

The other three roots start strictly in the left half-plane (LHP), so the system is initially stable. With no other positive-gain crossing, its stable interval is $0<K<144.43717\ldots$. At the boundary, the flexible pair lies on the imaginary axis. Above it, that pair is unstable. No settling metric should be reported for those unstable cases.

**Listen for:** counting only the servo pair or treating the initial departure direction as a complete stability proof.

![Figure A.4. Full collocated and noncollocated loci, with local views showing the opposite flexible-mode departure directions.](root-locus-gain-design-answers-assets/figures/round-3-1.png)

**Figure A.4.** Full collocated and noncollocated loci, with local views showing the opposite flexible-mode departure directions.

## 4. Complex multiple roots

Here

$$
P=s(s+2)[(s+1)^2+4]+K=s^4+4s^3+9s^2+10s+K.
$$

Four branches start at $0,-2,-1\pm2j$, and all end at infinity. The real-axis segment is $-2<s<0$. The centroid is $-1$, and the asymptote directions are $\pm45^\circ,\pm135^\circ$.

At $-1+2j$, the vectors from $0,-2,-1-2j$ have angles $116.56505^\circ,63.43495^\circ,90^\circ$. Hence

$$
\phi_{\rm dep}=180-(116.56505+63.43495+90)=-90^\circ.
$$

The upper branch leaves downward, and the lower branch leaves upward.

Set $q=(s+1)^2$. Since $s(s+2)=q-1$,

$$
P=(q-1)(q+4)+K=q^2+3q-4+K,
\qquad P_s=2(s+1)(2q+3).
$$

There are two cases for $P_s=0$:

1. $s=-1$ gives $q=0$, so $P=K-4=0$ and $K=4$. At this gain,
   $$
   P=q(q+3)=(s+1)^2[(s+1)^2+3].
   $$
   The root $-1$ is double, and the other two roots are $-1\pm j\sqrt3$, each simple.
2. $q=-3/2$ gives $P=K-25/4=0$, so $K=25/4$ and
   $$
   s=-1\pm j\sqrt{3/2}.
   $$
   At that gain,
   $$
   P=(q+3/2)^2=(s^2+2s+5/2)^2.
   $$
   Each conjugate location is a double root. The two double roots account for all four roots.

To trace the branches, solve for $q$:

$$
q_\pm=\frac{-3\pm\sqrt{25-4K}}2.
$$

At $K=0$, $q_+=1$ gives $s=0,-2$, while $q_-=-4$ gives $s=-1\pm2j$. For $0<K<4$, $q_+>0$ and the real pair approaches $-1$. At 4 it meets, then for $4<K<25/4$ both $q$ values are negative. Thus all four roots lie on $\Re s=-1$: the inner pair moves outward vertically while the outer pair moves inward. At $25/4$ they meet at the two complex points. Above that gain, $q_\pm$ become conjugate complex numbers and the roots split left/right toward the asymptotes.

The outgoing directions at either complex event are horizontal. For example, at $s_0=-1+j\sqrt{3/2}$, $q+3/2\simeq2(s_0+1)\delta$, so for $K=25/4+\varepsilon$,

$$
P\simeq-6\delta^2+\varepsilon=0
\quad\Longrightarrow\quad \delta^2\simeq\varepsilon/6.
$$

For negative $\varepsilon$, the roots approach vertically. For positive $\varepsilon$, they initially separate horizontally. At the real event, $P\simeq3\delta^2+\varepsilon$, which gives real arrivals and vertical departures as $K$ increases through 4.

Horizontal departure describes the tangent at the complex double root. For $K>25/4$, $\Re q_\pm=-3/2$. Writing $s=x+jy$ gives

$$
q=(x+1)^2-y^2+2j(x+1)y,
\qquad y^2-(x+1)^2=\frac32.
$$

The four outgoing branches therefore follow this hyperbola toward the oblique asymptotes. Its vertices are the two complex double roots, and implicit differentiation gives $dy/dx=(x+1)/y=0$ there, confirming the tangent directions.

Check with `root_locus_check(4,4)` and `root_locus_check(4,25/4)`. Use the exact factorization to interpret small numerical differences between the repeated roots.

![Figure A.5. Quartic root locus with the conjugate double roots marked at gain 25/4.](root-locus-gain-design-answers-assets/figures/round-4-1.png)

**Figure A.5.** Quartic root locus with the conjugate double roots marked at gain 25/4.

## 5. Motor gain and feasibility

For $G=1/[s(s+1)]$,

$$
P=s^2+s+K,\qquad
\mathcal T=\frac K{s^2+s+K},\qquad
s=\frac{-1\pm\sqrt{1-4K}}2.
$$

Two branches start at 0 and $-1$. The real-axis locus is $-1<s<0$. They meet at $s=-1/2$ when $K=1/4$, then travel vertically with fixed real part $-1/2$. There are no finite zeros. The asymptotes have centroid $-1/2$ and angles $\pm90^\circ$. The system is asymptotically stable for every $K>0$.

For $K>1/4$,

$$
\omega_n=\sqrt K,\qquad
\zeta=\frac1{2\sqrt K},\qquad
\sigma=\zeta\omega_n=\frac12.
$$

For at most 10% overshoot,

$$
\zeta\ge\frac{-\ln0.1}{\sqrt{\pi^2+(\ln0.1)^2}}
=0.591155\ldots.
$$

The admissible complex-pole wedge lies within $\cos^{-1}(0.591155)\approx53.76^\circ$ of the negative real axis. This bounds underdamped gains by

$$
\frac14<K\le\frac1{4\zeta_{\min}^2}\approx0.71538.
$$

The nonoscillatory gains $0<K\le1/4$ also meet the overshoot bound. Using the course settling estimate, $t_s\le2$ suggests $\sigma\ge4.6/2=2.3$, or $\Re s\le-2.3$. The complex locus never gets there. On the real portion, the slower pole lies between 0 and $-1/2$, so that portion offers no faster dominant decay either.

The pole-region test rejects the approximate design target, but the $4.6/\sigma$ rule does not determine the exact last entry into the settling band. For the core activity, accept that distinction and the observation that the real-pole portion offers no faster dominant decay. The following optional instructor derivation proves that the exact requirement of 2 s also fails for every gain, without relying on that approximation:

- For overdamped poles $-a,-b$ with $0<a<b$ and $a+b=1$, the step error is $e(t)=[be^{-at}-ae^{-bt}]/(b-a)\ge e^{-at}$. Since $a<1/2$, $e(2)>e^{-1}$. At critical damping $e(2)=2/e$. Both exceed 1%.
- For underdamped poles, set $w=\sqrt{K-1/4}>0$. Then $e(t)=e^{-t/2}[\cos wt+\sin(wt)/(2w)]$. If $w<\pi/4$, at $t=2$ let $x=2w<\pi/2$: $e(2)=e^{-1}[\cos x+\sin x/x]\ge2/(\pi e)>0.23$. If $w\ge\pi/4$, consecutive extrema occur at $t_n=n\pi/w$ with spacing at most 4 s and $|e(t_n)|=e^{-t_n/2}$. There is an extremum after 2 s and no later than 6 s, whose error is at least $e^{-3}>0.049$. Thus no underdamped gain stays in the 1% band from 2 s onward.

For the separate damping target $\zeta=1/2$, $K=1$ and

$$
s=-\frac12\pm j\frac{\sqrt3}2,\qquad
M_p=e^{-\pi/\sqrt3}=16.30\%,\qquad
t_s\approx\frac{4.6}{1/2}=9.2\text{ s}.
$$

The actual 1% settling time is about 8.781 s. There is no numerator zero, so the standard second-order overshoot formula is exact here.

At the requested $s_d=-2+2j$,

$$
s_d(s_d+1)=(-2+2j)(-1+2j)=-2-6j,
\qquad K=-s_d(s_d+1)=2+6j.
$$

This is not a real positive gain, so the angle condition fails. Taking only the magnitude $\sqrt{40}$ cannot fix the phase.

`root_locus_check(5,1)` compares $K=1$ with 5. At $K=5$, the poles are $-0.5\pm2.17945j$, $\zeta=1/(2\sqrt5)=0.223607$, and overshoot is about 48.64%. Larger gain increases oscillation frequency while leaving the real part unchanged. A PD zero or lead controller can change the locus shape. Root Locus III develops that controller design.

![Figure A.6. Motor root locus with complex branches on real part minus one-half.](root-locus-gain-design-answers-assets/figures/round-5-1.png)

**Figure A.6.** Motor root locus with complex branches on real part minus one-half.

![Figure A.7. Motor step responses at gains 1 and 5, showing the increased overshoot.](root-locus-gain-design-answers-assets/figures/round-5-2.png)

**Figure A.7.** Motor step responses at gains 1 and 5, showing the increased overshoot.

## 6. Cubic gain selection and complete verification

### Intersect the damping ray

The characteristic polynomial is

$$
P=s(s+2)(s+4)+K=s^3+6s^2+8s+K.
$$

At $\zeta=1/2$, put $s=-\alpha+j\sqrt3\alpha$, $\alpha>0$. Then

$$
s^2=-2\alpha^2-2j\sqrt3\alpha^2,\qquad s^3=8\alpha^3,
$$

$$
P=8\alpha^3-12\alpha^2-8\alpha+K
+j\sqrt3\alpha(8-12\alpha).
$$

The imaginary part vanishes when $\alpha=2/3$ (exclude zero). From the real part,

$$
K=-8\alpha^3+12\alpha^2+8\alpha
=-\frac{64}{27}+\frac{144}{27}+\frac{144}{27}
=\boxed{\frac{224}{27}=8.296296\ldots}.
$$

The selected pair is $s_{1,2}=-2/3\pm j\,2\sqrt3/3$. Requiring $K$ to be real enforces the angle condition. The magnitude condition independently gives $|s(s+2)(s+4)|=224/27$.

### Every pole and stability

The roots sum to $-6$, so

$$
s_3=-6-(-4/3)=-14/3.
$$

Multiplication verifies

$$
P=\left(s+\frac{14}{3}\right)
\left(s^2+\frac43s+\frac{16}{9}\right).
$$

The Routh array is

$$
\begin{array}{c|cc}
s^3&1&8\\
s^2&6&K\\
s^1&(48-K)/6&0\\
s^0&K&0
\end{array}.
$$

Thus $0<K<48$ is the stable interval. At 48,

$$
P=(s+6)(s^2+8),
$$

so the poles at $\pm j\sqrt8$ lie on the imaginary axis and the endpoint is not asymptotically stable. The selected gain is inside the interval. Its real pole's decay rate $14/3$ is seven times the pair's $2/3$, with no finite zeros, so a dominant-pair approximation is plausible. The full response remains the validation.

### Predicted and actual responses

For the pair, $\omega_n=4/3$ and $\zeta=1/2$. Therefore

$$
M_p=e^{-\pi/\sqrt3}=16.30\%,\qquad
t_r\approx\frac{1.8}{4/3}=1.35\text{ s},\qquad
t_s\approx\frac{4.6}{2/3}=6.9\text{ s}.
$$

The complete and approximate models are

$$
\mathcal T=\frac{224/27}{(s+14/3)(s^2+4s/3+16/9)}
=\underbrace{\frac{16/9}{s^2+4s/3+16/9}}_{\mathcal T_2}
\frac{14/3}{s+14/3}.
$$

Both have unit DC gain. The additional factor is a lag, so the complete response differs from the standard pair even though the dominant poles agree.

For an exact time-domain check, partial fractions give

$$
\frac{\mathcal T}s=\frac1s-\frac{4/39}{s+14/3}
-\frac{(35/39)s+196/117}{s^2+4s/3+16/9},
$$

$$
y(t)=1-\frac4{39}e^{-14t/3}
-e^{-2t/3}\left[
\frac{35}{39}\cos\frac{2\sqrt3t}{3}
+\frac{21}{13\sqrt3}\sin\frac{2\sqrt3t}{3}\right].
$$

For the pair alone,

$$
y_2(t)=1-e^{-2t/3}\left[
\cos\frac{2\sqrt3t}{3}+\frac1{\sqrt3}\sin\frac{2\sqrt3t}{3}\right].
$$

On the common 0.001-second grid, with known final value 1:

**Table A.7.** Simulated pair and complete-cubic response metrics.

| Measure | No-zero pair $\mathcal T_2$ | Complete cubic $\mathcal T$ |
|---|---:|---:|
| Overshoot | 16.30% | 15.54% |
| 10–90% rise time | 1.228 s | 1.296 s |
| 1% settling time | 6.586 s | 6.803 s |

Minor last-digit differences can arise from interpolation. Compare the simulated pair and cubic responses to identify the extra pole's effect. Separately, compare the formula estimates with the simulated pair response. Run `root_locus_check(6,224/27)`.

The helper defaults to 30 seconds and withholds a response's metrics (`NaN`) if its final observation window is not entirely inside the 1% band. For a slower stable gain, supply a longer duration, such as `root_locus_check(6,40,120)`. The weak damping at this gain produces oscillations that outlast the default simulation duration. This finite-window check detects visibly incomplete responses but cannot rule out every later departure from the settling band.

![Figure A.8. Cubic root locus.](root-locus-gain-design-answers-assets/figures/round-6-1.png)

**Figure A.8.** Cubic root locus.

![Figure A.9. Complete cubic response and its unit-DC-gain pair approximation, with the one-percent band shown.](root-locus-gain-design-answers-assets/figures/round-6-2.png)

**Figure A.9.** Complete cubic response and its unit-DC-gain pair approximation, with the one-percent band shown.

### Tracking accuracy and the conflict

For this Type 1 loop,

$$
K_v=\lim_{s\to0}\frac K{(s+2)(s+4)}=\frac K8,
\qquad e_{ss,\rm step}=0,
\qquad e_{ss,\rm ramp}=\frac8K.
$$

At the damping gain,

$$
K_v=\frac{28}{27}\ \mathrm{s}^{-1},\qquad
e_{ss,\rm ramp}=\frac{27}{28}\approx0.964286.
$$

The requirement $e_{ss}\le0.2$ needs $K\ge40$. The gain 40 is stable, but the selected gain is much smaller. At $K=40$, the poles are $-5.80832$ and $-0.09584\pm2.62250j$. The pair has $\zeta\approx0.03652$, which is much less damping than the selected pair. Verify all three poles with MATLAB.

Even if the damping requirement is relaxed to $\zeta\ge1/2$ rather than equality, proportional gain cannot meet both requirements. To show this, write a stable complex pair $-a\pm jw$ and third root $-b$. Matching coefficients in

$$
(s+b)(s^2+2as+\omega_n^2),\qquad\omega_n^2=a^2+w^2,
$$

gives

$$
b=6-2a,\qquad
\omega_n^2=8-12a+4a^2,\qquad
K=(6-2a)(8-12a+4a^2).
$$

The stable complex-pair branch has $0<a<2-2/\sqrt3$. The damping condition $a/\omega_n\ge1/2$ reduces to $a\ge2/3$. On this branch,

$$
\frac{dK}{da}=-24a^2+96a-88=-8[3(a-2)^2-1]<0.
$$

Thus $\zeta\ge1/2$ permits at most $K(2/3)=224/27$, far below 40. The initial all-real-root segment has still smaller gains. The two requirements conflict.

For stretch error $0.1$, $8/K\le0.1$ needs $K\ge80$, outside $0<K<48$. The final-value formula cannot be used to claim finite steady error at an unstable operating point. Proportional control cannot achieve this stably, even before imposing a damping bound.

A lag compensator can raise low-frequency gain while approximately preserving the dominant-pair geometry. PI adds an integrator and can eliminate ramp steady error if the resulting Type 2 loop is stable. Both add a mode, so inspect all poles, slow tails, reference and disturbance paths, and the complete transient. Root Locus IV develops these designs and the checks needed to determine whether they meet the specifications.

## Synthesis: suggested exit answers

1. The PD zero moves the double-integrator locus left, and the flexible-mode zeros reverse the upper flexible branch's departure. In the PD example the zero also increases overshoot relative to a no-zero system with the same poles.
2. The magnitude condition returns a gain only after the phase condition has passed. The motor's trial point requires $2+6j$, so no real positive multiplier can reach it.
3. One gain determines every root, not just the intended pair. Other modes and zeros set modal amplitudes and can change stability, overshoot, or settling. A dominant-pair approximation must be checked against the complete response.
4. PD/lead addresses unreachable or inadequately damped transient poles. Lag/PI addresses low-frequency tracking or disturbance rejection. Verify stability, all modes, full responses, tracking error, and practical effort/noise effects after changing the controller.

## Verification record

The companion `root-locus-gain-design-answers-assets/verify_root_locus_activity.py` uses SymPy to verify derivatives, repeated-root factorizations, the quartic's outgoing hyperbola, the flexible plants' low-frequency scaling, the cubic damping-ray substitution, and exact step-response transforms and uses NumPy and simple-pole partial fractions for the tabulated poles and transient metrics. Run it with the repository virtual environment:

```sh
.venv/bin/python book/src/content/class-activities/root-locus-gain-design-answers-assets/verify_root_locus_activity.py
```

The MATLAB helper supplies independent Control System Toolbox checks. All six rounds were also executed in MATLAB, including both Round 4 event gains. Until the solution is released, neither this key nor its supporting assets belong in the public build.

To rerun the MATLAB checks and regenerate the private figures, run `verify_root_locus_activity_matlab` from this key's answer-assets directory in MATLAB. The routine restores the original path and default figure visibility and closes only figures it creates.
