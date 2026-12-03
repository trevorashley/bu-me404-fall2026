"""Shared round introductions, prompts, answers, and regroup pages."""

B = r"$\underline{\hspace{0.8in}}$"
W = r"$\underline{\hspace{2.1in}}$"
ROUNDS = []


def round_(title, model, formula):
    ROUNDS.append(dict(title=title, model=model, formula=formula, steps=[]))


def step(title, student, answer, **kwargs):
    ROUNDS[-1]['steps'].append(dict(title=title, student=student, answer=answer, **kwargs))


round_("Can a controller zero supply damping?", r"""Compare proportional and proportional-derivative (PD) control of a normalized rigid satellite or frictionless joint with $G(s)=1/s^2$.

The controllers are $D_c=K$ and $D_c=K(s+1)$.

Both PD terms act on the tracking error $e=r-y$, so $u=Ke+K\dot e$.

Their numerical coefficients agree, but their physical units differ.

Round 2 replaces ideal differentiation with a proper controller, whose numerator degree does not exceed its denominator degree.""", r"G=1/s^2")
step("Write the two characteristic equations", r"""Use $1+D_cG=0$ and clear the denominator.

| Controller | Characteristic polynomial $P(s)$ |
|---|---|
| Proportional, $D_c=K$ | $s^2+$ ___ |
| PD, $D_c=K(s+1)$ | $s^2+$ ___ $s+$ ___ |

For proportional control, $s^2=-K$, so $s=\pm$ ___ for $K>0$.

Draw its locus and increasing-$K$ arrows on the upper axes.

Does any $K>0$ make motion decay?

**Yes / No**.""", r"""$$P_{\rm P}=s^2+K,\qquad P_{\rm PD}=s^2+Ks+K.$$

Proportional poles: $s=\pm j\sqrt K$.

They move up and down the imaginary axis as $K$ increases.

No. The imaginary poles give undamped motion.

Gain changes frequency without creating decay.

These poles are not asymptotically stable.

Keep the PD polynomial for the next three checkpoints.""")
step("Mark the PD landmarks and initial directions", r"""For $L_0=(s+1)/s^2$:

- Poles, with multiplicity: ___, ___; zero: ___.
- Branches: ___; finite endpoints: ___; infinite endpoints: ___.
- Real-axis test: left of $-1$, the count to the right is ___; between $-1$ and $0$, it is ___.\
  Shade the accepted interval.

Near the double pole at the origin, use the supplied approximation $s^2+K\approx0$.

Initial directions: ___ degrees and ___ degrees.

Mark the poles, zero, and short departure arrows on the lower axes.""", r"""The poles are $0,0$, and the zero is $-1$.

One branch ends at the zero, and the other goes to infinity.

The counts are three and two, respectively.

Only $s<-1$ is on the real-axis locus.

No poles or zeros lie to the right of $s>0$.

Near zero, $s\approx\pm j\sqrt K$, so the departure angles are $+90^\circ$ and $-90^\circ$.

The single asymptote points left.

Its centroid is $+1$.

The centroid is a reference point for the asymptote and need not lie on the locus.""")
step("Find where the PD roots meet", r"""Use the supplied expressions:

$$K(s)=-\frac{s^2}{s+1},\qquad K'(s)=-\frac{s(s+2)}{(s+1)^2}.$$

1. Apart from the start $s=0$, $K'=0$ gives $s=$ ___ and $K=$ ___.
2. Substitute this gain: $P(s)=(s+$ ___ $)^2$.
3. Circle **break-in / breakaway**.\
   After the meeting, one root moves toward ___, and the other moves toward ___.

**Supplied shape:** the curved branches follow $(x+1)^2+y^2=1$, where $s=x+jy$.

Complete the sketch with increasing-$K$ arrows.""", r"""The roots meet at $s=-2$ when $K=4$, giving

$$P=s^2+4s+4=(s+2)^2.$$

This is a break-in.

The branches leave the origin vertically, curve left along the circle, and meet at $-2$.

For $K>4$, one root moves right toward $-1$, and the other moves left toward $-\infty$.

The instructor appendix derives the circular locus.""")
step("Select damping and predict the zero's effect", r"""Match the PD denominator to $s^2+2\zeta\omega_ns+\omega_n^2$:

$$\omega_n^2=K,\qquad 2\zeta\omega_n=K.$$

Thus $\omega_n=$ ___ and $\zeta=$ ___.

For $\zeta=1/2$, $K=$ ___ and both poles are ___ .

Mark the pair.

At this gain, compare

$$\mathcal T_{\rm PD}=\frac{s+1}{s^2+s+1},\qquad
\mathcal T_2=\frac1{s^2+s+1}.$$

The two models have the same poles and zero-frequency (DC) gain, $\mathcal T(0)$.

Must they have the same overshoot?

**Yes / No**.

The feature that may change the response is ___ .""", r"""$$\omega_n=\sqrt K,\qquad \zeta=\frac{\sqrt K}{2}.$$

For $\zeta=1/2$, $K=1$ and

$$s=-\frac12\pm j\frac{\sqrt3}{2}.$$

No. The PD transfer function has a zero at $-1$.

The standard second-order model without a zero predicts $16.30\%$ overshoot.

That formula does not account for the PD zero.

The comparison assumes differentiation of the tracking error, including the reference.""")
step("Observe, compare, and correct", r"""Watch the instructor's 2-minute MATLAB demonstration.

Record the measured overshoot:

| Model | Overshoot |
|---|---|
| Complete PD | ___% |
| Same poles, no zero | ___% |

The zero supplies damping relative to proportional control, but it also changes ___ .

Correct your prediction using the demonstrated response.""", r"""Run `root_locus_check(1,1)`.

| Model | Overshoot |
|---|---|
| Complete PD | $29.84\%$ |
| Same poles, no zero | $16.30\%$ |

The zero changes the response amplitudes and overshoot even when the poles agree.

Briefly confirm the checkpoint 4 gain and poles, then show the two responses.

Ask students to identify the changed numerator.

Use the next page for the 1-minute regroup.""", demo=True, response=1)

round_("How does a controller pole change the locus?", r"""Adding a pole makes the PD controller proper and changes the locus.

Keep $G(s)=1/s^2$ and use the lead controller

$$D_c(s)=K\frac{s+1}{s+p},\qquad p\in\{12,9,4\}.$$

Hold $p$ fixed while varying $K$.

A positive $p$ places the controller pole at $-p$.""", r"L_0=(s+1)/[s^2(s+p)]")
step("Identify the common geometry", r"""Use the characteristic polynomial $P=s^3+ps^2+Ks+K$.

Poles: ___, ___, ___; finite zero: ___.

There are ___ branches, of which ___ go to infinity.

The accepted real-axis interval is ___ .

For $p>1$, calculate the asymptote centroid and angles:

$$\sigma_a=\frac{-p-(-1)}{2}=\underline{\qquad},\qquad
\theta=\pm\underline{\qquad}^{\circ}.$$

Mark the poles, zero, and asymptotes for $p=12,9,4$.

The two branches from the origin depart at $\pm90^\circ$, and the branch from $-p$ departs right.""", r"""There are three poles, $0,0,-p$, and one zero, $-1$.

Of the three branches, one ends at the zero and two go to infinity.

Real-axis interval: $-p<s<-1$.

$$\sigma_a=(1-p)/2,\qquad\theta=\pm90^\circ.$$

| $p$ | Centroid |
|---|---|
| 12 | $-5.5$ |
| 9 | $-4$ |
| 4 | $-1.5$ |

Use the same axis scales when comparing shapes.""")
step("Order the two events for p = 12", r"""Use $K(s)=-s^2(s+p)/(s+1)$.

Excluding the zero-gain start, $K'=0$ reduces to

$$2s^2+(p+3)s+2p=0.$$

Table 2.2 gives the candidate locations and gains for $p=12$.

| Location | Gain | First or second? |
|---|---|---|
| $-2.31386$ | $39.47079$ | ___ |
| $-5.18614$ | $43.77921$ | ___ |

Both lie on the accepted interval and have positive gain.

The pair from the origin reaches the first event: **break-in / breakaway**.

At the second event two real roots leave the axis: **break-in / breakaway**.

Add both events and arrows.""", r"""The first event is a break-in at $K=39.47079$, where the pair from the origin meets at $-2.31386$.

One root then moves toward $-1$.

The other moves left and meets the root coming right from $-12$.

The second event is a breakaway at $K=43.77921$, where those two real roots meet at $-5.18614$.

Order the events by increasing gain.

The pair that leaves the real axis approaches the asymptotes at real part $-5.5$.""")
step("Recognize the transition at p = 9", r"""At $p=9$, the stationary equation is $2(s+3)^2=0$.

Meeting location $s=$ ___ .

With $K=-s^2(s+9)/(s+1)$, gain $K=$ ___ .

Complete the factorization:

$$s^3+9s^2+27s+27=(s+\underline{\qquad})^{\underline{\qquad}}.$$

How many roots coincide? ___ .

**Supplied local result:** after this event, one root departs right and two depart at $\pm120^\circ$.

Mark the repeated point and these short arrows.""", r"""$$s=-3,\qquad K=27,\qquad P=(s+3)^3.$$

All three roots coincide.

This is a triple-root transition, so the perpendicular arrival and departure rule for double roots does not apply.

Set $s=-3+\delta$, $K=27+\varepsilon$:

$$\delta^3+\varepsilon(\delta-2)=0,
\qquad\delta^3\approx2\varepsilon.$$

For increasing gain just after the event, the outgoing rays are $0^\circ,120^\circ,240^\circ$.""")
step("Compare p = 4 and check stability", r"""The stationary equation's discriminant is supplied:

$$\Delta=(p-1)(p-9).$$

At $p=4$, $\Delta=$ ___ .

Nonzero real meeting candidates: **none / two**.

For all three controllers the Routh first column is

$$1,\quad p,\quad \frac{K(p-1)}p,\quad K.$$

For $K>0$, are all three designs stable?

**Yes / No**.

The centroid moves **left / right** as $p$ decreases from 12 to 4.

Does stability alone guarantee useful damping?

**Yes / No**.""", r"""At $p=4$, $\Delta=3(-5)=-15$.

There are no nonzero real meeting candidates.

All four Routh entries are positive for $p>1$ and $K>0$, so all three designs are stable at every positive gain.

The centroid moves right, from $-5.5$ to $-1.5$.

Stability alone does not guarantee useful damping.

The $p=4$ pair remains complex while the real branch runs from $-4$ to $-1$.""")
step("Observe, compare, and correct", r"""Watch the instructor's 2-minute demonstration.

Match each plot to its behavior:

| $p$ | Two meetings / triple meeting / no real meeting |
|---|---|
| 12 | ___ |
| 9 | ___ |
| 4 | ___ |

Moving the controller pole closer to the zero can reduce the available ___ .

For $|s|\ll p$, $D_c\approx(K/p)(s+1)$.

Equal numerical gains here and in Round 1 do not give equal effective PD gains.

Correct your comparison using the demonstrated loci.""", r"""Run `root_locus_check(2,27)` and keep all three plots on equal scales.

- $p=12$: two real-axis meetings.
- $p=9$: a triple meeting at $-3$, $K=27$.
- $p=4$: no positive-gain real-axis meeting.

Moving the controller pole closer can reduce the available damping.

Compare shapes first.

The low-frequency effective PD gain is $K/p$, so gain labels cannot be copied directly from Round 1.""", demo=True)

round_("Can sensor location change the stability risk?", r"""A flexible mode adds a lightly damped pole pair to the rigid-body model.

Compare the two supplied plants using $D_c=K(s+1)/(s+12)$.

A collocated sensor and actuator are on the same rigid body.

In the noncollocated model, they are on different bodies connected by a flexible element.

These models illustrate how nearby zeros affect the locus.

Their conclusions apply to the stated plants.""", r"D_c=K(s+1)/(s+12)")
FLEX_MODELS = r"""**Supplied plants**

$$G_c=\frac{(s+0.1)^2+6^2}{s^2[(s+0.1)^2+6.6^2]},$$

$$G_n=\frac1{s^2[(s+0.1)^2+6.6^2]}.$$

**Shared poles:** $0,0,-12,-0.1\pm6.6j$.

**Collocated zeros:** $-1,-0.1\pm6j$.

**Noncollocated zero:** $-1$.

The common real-axis segment is $-12<s<-1$.

The low-frequency plant gains differ by a factor of $36.01$. Equal numerical $K$ does not mean equal low-frequency loop gain. A positive rescaling changes gain labels, but not locus shapes or departure angles."""
step("Count the branches and locate the asymptotes", r"""Use the supplied pole and zero lists, counting repeated locations separately.

| Model | Branches $n$ | Zeros $m$ | $n-m$ |
|---|---|---|---|
| Collocated | ___ | ___ | ___ |
| Noncollocated | ___ | ___ | ___ |

The pole sum is $-12.2$.

The zero sums are $-1.2$ and $-1$, respectively.

Using $\sigma_a=(\sum p_i-\sum z_i)/(n-m)$, find the two centroids: ___ and ___ .

The two-asymptote angles are $\pm90^\circ$; the four-asymptote angles are $45^\circ,135^\circ,225^\circ,315^\circ$.""", r"""| Model | $n$ | $m$ | $n-m$ |
|---|---|---|---|
| Collocated | 5 | 3 | 2 |
| Noncollocated | 5 | 1 | 4 |

$$\sigma_{a,c}=\frac{-12.2+1.2}{2}=-5.5,$$

$$\sigma_{a,n}=\frac{-12.2+1}{4}=-2.8.$$

Both models have five modes to check.

The collocated pair of zeros changes both the endpoints and the asymptotes.""", right_student=FLEX_MODELS)
step("Calculate the noncollocated departure", r"""At $p_f=-0.1+6.6j$, use vectors from each other landmark to $p_f$.

Their angles are supplied:

| Landmark | Angle |
|---|---|
| Zero $-1$ | $82.23483^\circ$ |
| Each origin pole (count twice) | $90.86805^\circ$ |
| Pole $-12$ | $29.01371^\circ$ |
| Lower flexible pole | $90^\circ$ |

$$\phi_n=180+82.23483-[2(90.86805)+29.01371+90].$$

Departure $\phi_n=$ ___ degrees.

Initially **left / right**?

Add an arrow at the upper pole on the noncollocated plot.""", r"""The other-pole angle sum is

$$2(90.86805)+29.01371+90=300.74981^\circ.$$

Hence

$$\phi_n=180+82.23483-300.74981=-38.51498^\circ.$$

The upper branch leaves down and right.

Count both poles at the origin.

These vector-based angles avoid the coarse geometric approximations in the reference figures.""")
step("Add the collocated zeros", r"""Each additional zero contributes $90^\circ$ at the upper flexible pole:

$$p_f-(-0.1+6j)=0.6j,$$
$$p_f-(-0.1-6j)=12.6j.$$

Using your corrected $\phi_n$,

$$\phi_c=\phi_n+90^\circ+90^\circ=\underline{\qquad}^{\circ}.$$

The upper collocated branch moves **left / right**.

Add its departure arrow.

By conjugate symmetry, the lower branch moves **up-left / down-left / up-right / down-right**.""", r"""$$\phi_c=-38.51498^\circ+180^\circ=141.48502^\circ.$$

The upper collocated branch moves up-left.

The lower branch moves down-left.

The noncollocated lower branch moves up-right.

The zeros reverse these local departure directions.

A positive gain rescaling leaves the departure angles unchanged.""")
step("Separate direction from stability", r"""The flexible poles start at real part $-0.1$.

1. A branch moving right is immediately unstable for every $K>0$: **True / False**.
2. A branch initially moving left proves stability at every gain: **True / False**.
3. At a proposed gain, check **two / five** poles and require their real parts to be ___ .

Prediction: the model more likely to expose a flexible-mode instability as gain grows is ___ .

A rigid-body $1/s^2$ model omits ___ .""", r"""1. False. The branch starts in the left half-plane and reaches the imaginary axis only after a finite increase in gain.
2. False. The initial direction describes only the branch near its starting pole.
3. Check all five poles.\
   All real parts must be negative for asymptotic stability.

The noncollocated model is the predicted risk here.

A rigid-body model omits the flexible pole pair and its possible crossing.""")
step("Observe all five poles", r"""Watch the instructor's 2-minute demonstration.

Record the largest real part among all five poles, then classify stability.

| Model | $K$ | Largest real part | Stable? |
|---|---|---|---|
| Collocated | 100 | ___ | ___ |
| Collocated | 200 | ___ | ___ |
| Noncollocated | 100 | ___ | ___ |
| Noncollocated | 200 | ___ | ___ |

The instability missed by a rigid-body model comes from ___ .

These checks apply to the stated models and gains.

Correct your stability prediction using all five poles.""", r"""Run `root_locus_check(3)`.

Show local loci and all five poles before summarizing:

| Model | $K$ | Largest real part | Stable? |
|---|---|---|---|
| Collocated | 100 | $-0.78744$ | Yes |
| Collocated | 200 | $-0.38843$ | Yes |
| Noncollocated | 100 | $-0.03158$ | Yes |
| Noncollocated | 200 | $+0.04051$ | No |

The noncollocated flexible pair crosses right.

The different low-frequency scalings limit what a same-gain comparison can establish about performance.""", demo=True)

round_("Can two roots meet off the real axis?", r"""Rounds 1 and 2 had repeated roots on the real axis.

Check where roots meet in the fourth-order loop

$$L_0(s)=\frac1{s(s+2)[(s+1)^2+4]},\qquad L=KL_0.$$

The supplied substitution $q=(s+1)^2$ reduces the repeated-root calculation to two cases.""", r"L_0=1/\{s(s+2)[(s+1)^2+4]\}")
step("Mark the starting geometry", r"""Starting poles: ___, ___, ___, ___ .

Finite zeros: ___ .

The real-axis segment is $(-2,0)$.

The centroid is supplied: $\sigma_a=-1$.

Draw the four asymptotes at $45^\circ,135^\circ,225^\circ,315^\circ$.

For the upper pole, supplied other-pole angles give

$$\phi=180^\circ-(116.56505^\circ+63.43495^\circ+90^\circ).$$

Departure $\phi=$ ___ .

Draw it and reflect for the lower pole.

Draw the real branches toward each other.""", r"""The poles are $0,-2,-1+2j,-1-2j$, and there are no finite zeros.

Four branches go to infinity.

The centroid is

$$\sigma_a=(0-2-1-1)/4=-1.$$

The upper pole's departure angle is $-90^\circ$, so its branch moves down.

The lower pole departs up.

The real branches move toward each other within $-2<s<0$.""")
step("Find the real-axis meeting", r"""Set $q=(s+1)^2$.

The algebra is supplied:

$$P=q^2+3q-4+K,\qquad P_s=2(s+1)(2q+3).$$

A repeated root requires both $P=0$ and $P_s=0$, where $P_s=\partial P/\partial s$.

First use $s+1=0$.

Then $s=$ ___, $q=$ ___, and $K=$ ___ .

At this gain,

$$P=(s+1)^2[(s+1)^2+3].$$

List all four roots, counting repeats: ___ .

Mark the double root and both other roots with a common gain label.""", r"""$$s=-1,\quad q=0,\quad K=4.$$

$$P=(s+1)^2[(s+1)^2+3].$$

All roots: $-1$ twice, and $-1\pm j\sqrt3$ once each.

The real pair has a breakaway at $-1$.

Just above $K=4$, it moves vertically.

The original complex branches continue moving inward.

At this gain, only the real pair coincides.""")
step("Find the complex meetings", r"""Use the other factor of $P_s$: $2q+3=0$.

Then $q=$ ___ and

$$P=\frac94-\frac92-4+K=0\quad\Rightarrow\quad K=\underline{\qquad}.$$

Solve $(s+1)^2=-3/2$: $s=$ ___ .

At this gain, the factorization is supplied:

$$P=(s^2+2s+5/2)^2.$$

Each complex location has multiplicity ___, giving a total of ___ roots.

Mark the two meeting locations.""", r"""$$q=-\frac32,\qquad K=\frac{25}{4}=6.25,$$

$$s=-1\pm j\sqrt{\frac32}\approx-1\pm1.22474j.$$

Each location is a double root.

Together they account for all four roots.

$$P=(s^2+2s+5/2)^2.$$

Neither location is a triple root.

Real coefficients require the conjugate repeated root too.""")
step("Predict the sequence between events", r"""Use the supplied quadratic solution:

$$q_\pm=\frac{-3\pm\sqrt{25-4K}}2,\qquad s=-1\pm\sqrt q.$$

| Gain interval | Complete the motion |
|---|---|
| $0<K<4$ | Real pair approaches ___ |
| $4<K<6.25$ | All four roots lie on $\Re s=$ ___ |
| $K>6.25$ | Roots initially split **left/right / up/down** |

For the last row, let $\delta=s-s_0$ be the displacement from either complex meeting point $s_0$.

Use the supplied result $\delta^2\approx(K-6.25)/6$.

Add increasing-$K$ arrows.

A horizontal departure gives the local tangent direction, and the branch can curve afterward.""", r"""The real pair approaches $-1$.

For $4<K<6.25$, both $q$ values are negative, so all four roots lie on $\Re s=-1$.

The inner pair moves outward vertically while the outer pair moves inward.

At $K=6.25$ they meet.

Above that gain, the roots initially split left/right.

The outgoing curves satisfy

$$y^2-(x+1)^2=3/2.$$

They curve toward the oblique asymptotes.

Horizontal departure is only the local tangent.""")
step("Observe both repeated-root events", r"""Watch the instructor's 2-minute demonstration.

| Gain | Repeated locations | Multiplicity at each |
|---|---|---|
| $4$ | ___ | ___ |
| $25/4$ | ___ | ___ |

Does the numerical plot agree with the event order and the arrows?

**Yes / No**.

Correction, if needed: ___ .

Use the exact factorization to interpret small numerical differences between repeated roots.

Compare the observed branch directions with your checkpoint 4 prediction.""", r"""Show the prepared results of `root_locus_check(4,4)` and `root_locus_check(4,25/4)`.

| Gain | Repeated locations | Multiplicity at each |
|---|---|---|
| $4$ | $-1$ | 2 |
| $25/4$ | $-1\pm j\sqrt{3/2}$ | 2 |

A repeated root can be nonreal.

Use the exact factors to interpret numerical splitting.

Point out real-axis meeting, vertical motion, complex meetings, and horizontal departure followed by curvature.""", demo=True)

round_("Can motor gain meet the target?", r"""Use the locus to assess whether gain alone can meet a transient-response requirement.

The normalized motor-position plant is $G(s)=1/[s(s+1)]$, with proportional control $D_c=K$.

The requirements are at most 10% overshoot and a 1% settling time of at most 2 s.""", r"L_0=1/[s(s+1)]")
step("Locate the poles as gain changes", r"""Complete the closed-loop model:

$$P=s^2+s+\underline{\qquad},\qquad
\mathcal T=\frac{\underline{\qquad}}{s^2+s+K}.$$

The supplied roots are $s=(-1\pm\sqrt{1-4K})/2$.

Set the square-root argument to zero: meeting gain $K=$ ___, location $s=$ ___ .

For $K>1/4$, every complex pole has real part ___ .

Sketch the locus and increasing-$K$ arrows.

For $0<K<1/4$, the slower pole lies between ___ and ___ .""", r"""$$P=s^2+s+K,\qquad\mathcal T=\frac K{s^2+s+K}.$$

The poles meet at $s=-1/2$, $K=1/4$ and then move vertically.

Every complex pole has real part $-1/2$.

On the real-pole portion, the slower pole lies between $-1/2$ and $0$.

Increasing proportional gain cannot move the underdamped branches farther left.""")
step("Translate the specifications into a pole region", r"""The overshoot calculation is supplied:

$$\zeta_{\min}=\frac{-\ln0.1}{\sqrt{\pi^2+(\ln0.1)^2}}=0.5912.$$

The damping wedge lies within $53.76^\circ$ of the negative real axis.

Shade that wedge on the plot.

Using the approximate 1% rule $t_s\approx4.6/\sigma$, a limit of 2 s requires $\sigma\ge$ ___ .

Draw the line $\Re s=$ ___ and shade left.

Does either locus portion offer the requested dominant decay rate?

**Yes / No**.

This pole-region test uses an **estimate / exact settling-time formula**.""", r"""$$\sigma\ge4.6/2=2.3,\qquad\Re s\le-2.3.$$

No. The complex branches have real part $-0.5$.

On the real portion, the slower pole is even closer to zero.

The locus does not reach the intersection of the damping wedge and the approximate settling region.

This estimate screens the pole locations but does not determine the exact last entry into the settling band.

The appendix provides an optional proof that the exact requirement also fails.""")
step("Select a damping gain and predict the response", r"""For this second-order system without finite zeros, coefficient matching gives

$$\omega_n=\sqrt K,\qquad\zeta=\frac1{2\sqrt K}.$$

For $\zeta=1/2$, gain $K=$ ___ .

Both poles: ___ .

Mark them.

Use $e^{-\pi/\sqrt3}=0.1630$:

- Predicted overshoot: ___%.
- Estimated 1% settling time: $4.6/(1/2)=$ ___ s.

Does this choice meet the original specifications?

**Yes / No**.

If $K$ increases, $\zeta$ **increases / decreases** while the real part stays ___ .""", r"""$$K=1,\qquad s=-\frac12\pm j\frac{\sqrt3}{2}.$$

Overshoot is $16.30\%$ and the settling estimate is $9.2$ s.

This choice fails the requested specifications.

The overshoot formula is exact for this model, whereas the settling-time rule is approximate.

Larger gain decreases damping while real part remains $-1/2$.""")
step("Reject an off-locus pole request", r"""A proposed pole is $s_d=-2+2j$.

The product is supplied:

$$s_d(s_d+1)=(-2+2j)(-1+2j)=-2-6j.$$

The signed gain required by $P(s_d)=0$ is

$$K=-s_d(s_d+1)=\underline{\qquad}.$$

Is this a real positive gain?

**Yes / No**.

Magnitude alone returns $|-2-6j|=\sqrt{40}$.

Does that put $s_d$ on the positive-gain locus?

**Yes / No**.

The condition that must pass before magnitude is the ___ condition.""", r"""$$K=2+6j.$$

This is not a real positive gain.

The point fails the angle condition.

The positive magnitude $\sqrt{40}$ cannot repair that failure.

For a real gain $K=\sqrt{40}$,

$$P(s_d)=(-2+\sqrt{40})-6j\ne0.$$

Gain selects a point on the existing locus.

Changing the controller can change the locus itself.""")
step("Observe what larger gain changes", r"""Watch the instructor's 2-minute demonstration.

| Gain | Complex poles' real part | Overshoot |
|---|---|---|
| 1 | ___ | ___% |
| 5 | ___ | ___% |

At $K=1$, the measured 1% settling time is ___ s.

Compare this result with your estimate of ___ s.

Increasing gain changed frequency and overshoot, but did not move the poles ___ .

Correct your response prediction using the measured values.""", r"""Run `root_locus_check(5,1)`.

| Gain | Real part | Overshoot |
|---|---|---|
| 1 | $-0.5$ | $16.30\%$ |
| 5 | $-0.5$ | $48.64\%$ |

Measured 1% settling at $K=1$ is about $8.781$ s, versus the $9.2$ s estimate.

Larger gain did not move the poles left.

PD or lead control can reshape the locus.

Check the resulting poles and complete response against the requirements.""", demo=True, response=5)

round_("Can one gain meet damping and tracking requirements?", r"""A gain selected for damping also sets the tracking error.

Use $G(s)=1/[s(s+2)(s+4)]$ with $D_c=K$ to check both requirements.

First select a gain for a complex pair with $\zeta=1/2$.

Then test the unit-ramp steady-state error requirement $e_{ss}\le0.2$.""", r"L_0=1/[s(s+2)(s+4)]")
step("Intersect the damping ray", r"""The polynomial is $P=s^3+6s^2+8s+K$.

On the upper $\zeta=1/2$ ray, set $s=-\alpha+j\sqrt3\alpha$, $\alpha>0$.

The substitution is supplied:

$$\Im P=\sqrt3\alpha(8-12\alpha),$$
$$\Re P=8\alpha^3-12\alpha^2-8\alpha+K.$$

Set $\Im P=0$, excluding $\alpha=0$: $\alpha=$ ___ .

Set $\Re P=0$: $K=-8\alpha^3+12\alpha^2+8\alpha=$ ___ .

Both selected poles are ___ .

Mark them on the supplied locus.

The imaginary-part test enforces a real gain.""", r"""$$\alpha=\frac23,\qquad
K=-\frac{64}{27}+\frac{144}{27}+\frac{144}{27}
=\frac{224}{27}\approx8.29630.$$

The pair is

$$s=-\frac23\pm j\frac{2\sqrt3}{3}.$$

Setting the imaginary part to zero enforces the angle condition.

The magnitude condition gives the same gain.

This gain also determines the third pole.""")
step("Find every pole and check stability", r"""Use the corrected pair $-2/3\pm j2\sqrt3/3$ and $K=224/27$.

The sum of all roots is $-6$:

$$s_3=-6-(-4/3)=\underline{\qquad}.$$

Complete $P=(s+$ ___ $)(s^2+4s/3+16/9)$ and mark the third root.

The Routh first column is supplied:

$$1,\quad6,\quad(48-K)/6,\quad K.$$

Stable interval: ___ $<K<$ ___ .

Does the selected gain satisfy it?

**Yes / No**.

Third-pole decay rate / pair decay rate $=(14/3)/(2/3)=$ ___ .""", r"""$$s_3=-14/3,\qquad
P=(s+14/3)(s^2+4s/3+16/9).$$

Stability requires $0<K<48$.

The chosen gain passes.

The mode associated with the third pole decays seven times as fast as the complex pair.

With no finite zeros, a dominant-pair approximation is plausible.

Keep all three modes in the MATLAB check to verify the approximation.""")
step("Predict the response of the pair", r"""For the pair, $\sigma=2/3$, $\zeta=1/2$, and $\omega_n=\sigma/\zeta=$ ___ .

Use $e^{-\pi/\sqrt3}=0.1630$ and fill in:

| Pair prediction | Value |
|---|---|
| Overshoot | ___% |
| Approximate rise, $1.8/\omega_n$ | ___ s |
| Approximate 1% settling, $4.6/\sigma$ | ___ s |

The models are supplied on the right.

Both have DC gain ___ .

Which model must be checked before accepting the design?

**Pair / Complete cubic**.""", r"""$$\omega_n=4/3.$$

| Pair prediction | Value |
|---|---|
| Overshoot | $16.30\%$ |
| Approximate rise | $1.35$ s |
| Approximate 1% settling | $6.9$ s |

Both models have DC gain $1$.

Verify the complete cubic.

Distinguish formula estimates from simulated pair metrics, and then compare the simulated pair with the complete model.""", right_student=r"""**Keep the complete model**

$$\mathcal T(s)=\frac{224/27}{(s+14/3)(s^2+4s/3+16/9)}.$$

**Compare a unit-DC-gain pair**

$$\mathcal T_2(s)=\frac{16/9}{s^2+4s/3+16/9}.$$

Their relation makes the omitted mode explicit:

$$\mathcal T(s)=\mathcal T_2(s)\frac{14/3}{s+14/3}.$$

The extra pole can change the response even though the dominant pair agrees.

**Space for your calculation and prediction:**""")
step("Check the tracking requirement", r"""For this stable Type 1 loop, the supplied formulas are

$$K_v=K/8,\qquad e_{ss,\rm ramp}=8/K.$$

At $K=224/27$, $K_v=$ ___ and $e_{ss}=$ ___ .

Does it meet $e_{ss}\le0.2$?

**Yes / No**.

Solve $8/K\le0.2$: $K\ge$ ___ .

Is this boundary gain inside $0<K<48$?

**Yes / No**.

**Predict:** meeting the tracking bound by increasing gain may worsen ___ .

MATLAB must check the full pole set at the new gain.

Zero step steady-state error does not guarantee that the ramp-error requirement is met.""", r"""At the damping gain,

$$K_v=28/27,\qquad e_{ss}=27/28\approx0.96429.$$

It does not meet the $0.2$ bound.

Accuracy requires $K\ge40$.

At $K=40$, the system is stable but has much weaker damping.

A lag or proportional-integral (PI) controller can improve tracking accuracy.

Check its added modes and complete transient response before accepting the design.

Do not use final-value formulas at unstable gains.

An error bound of $0.1$ would require $K\ge80$, outside the stable interval.""")
step("Observe the response and the accuracy tradeoff", r"""Watch the instructor's 2-minute demonstration.

| Simulated metric | Pair | Complete cubic |
|---|---|---|
| Overshoot (%) | ___ | ___ |
| 10–90% rise (s) | ___ | ___ |
| 1% settling (s) | ___ | ___ |

At $K=40$, the instructor shows all three poles.

The complex pair's real part is ___ and damping ratio is ___ .

Does it retain $\zeta=1/2$?

**Yes / No**.

Compare these poles with the tracking prediction from checkpoint 4.""", r"""Run `result = root_locus_check(6,224/27)`.

| Metric | Pair | Complete cubic |
|---|---|---|
| Overshoot (%) | 16.30 | 15.54 |
| Rise (s) | 1.228 | 1.296 |
| 1% settling (s) | 6.586 | 6.803 |

Show `pole(feedback(40*result.L0,1))`:

$$-5.80832,\quad-0.09584\pm2.62250j.$$

No. The pair has $\zeta\approx0.03652$.

Check added modes and complete responses, including slow tails, after compensation.""", demo=True, response=6)

assert len(ROUNDS) == 6 and all(len(r['steps']) == 5 for r in ROUNDS)

# Introduction and regroup pages are identical in the student and instructor PDFs.
# Keep their conclusions here so the website and projection copy stay consistent.
ROUND_GUIDES = [
    dict(
        tasks=[
            'Write the characteristic equations for proportional and PD control.',
            'Sketch the PD locus and locate its real-axis meeting.',
            'Select a gain for a damping ratio of $1/2$.',
            'Compare two step responses with the same poles in the instructor demonstration.',
        ],
        objectives=[
            'Explain how a controller zero can change the damping of a double-integrator plant.',
            'Use pole locations to select a gain, then explain why the numerator still matters for the response.',
        ],
        accomplishments=[
            'Proportional control leaves the poles on the imaginary axis.\nIncreasing gain changes the oscillation frequency without creating decay.',
            'The PD zero bends the locus into the left half-plane.\nAt $K=1$, the poles have damping ratio $1/2$.',
            'With those same poles, the complete PD response has 29.84% overshoot, compared with 16.30% for the model without a zero.',
        ],
        connection=r'''For a rigid satellite or frictionless joint, position feedback acts like a restoring spring.

The derivative term adds a damping term to the closed-loop equation.

Here, PD acts on the tracking error, so differentiation also acts on the reference.

That choice changes the numerator and helps explain why matching poles does not guarantee matching step responses.''',
        bridge='The next round adds a controller pole to replace ideal differentiation and examines how that pole changes the locus.',
    ),
    dict(
        tasks=[
            'Locate the common poles, zero, real-axis segment, and asymptotes.',
            'Compare the repeated-root events for controller-pole parameters $p=12$, $9$, and $4$.',
            'Check stability with the supplied Routh first column.',
            'Compare the three loci on equal scales in the instructor demonstration.',
        ],
        objectives=[
            'Predict how an added controller pole changes branch geometry and repeated-root behavior.',
            'Distinguish stability from useful damping and account for the gain scaling when comparing with PD control.',
        ],
        accomplishments=[
            'The added pole creates a third branch.\nIts location changes the asymptote centroid and the available damping.',
            'The $p=12$ locus has two real-axis meetings.\nAt $p=9$, three roots meet at $-3$.\nAt $p=4$, there is no positive-gain real-axis meeting.',
            'All three models are stable for every positive gain, but their pole configurations differ.',
        ],
        connection=r'''The controller pole is part of the dynamics that must be designed.

Unlike ideal PD control, this proper lead controller has a finite high-frequency gain.

At low frequency, $D_c\approx(K/p)(s+1)$.

Changing $p$ therefore changes both the locus geometry and the effective PD gain.

Copying a numerical gain from Round 1 does not preserve the same loop behavior.''',
        bridge='The next round keeps this lead controller and adds structural flexibility, including the effect of sensor location.',
    ),
    dict(
        tasks=[
            'Count branches and asymptotes for both flexible models.',
            'Calculate departure from the upper flexible pole without the nearby zeros.',
            'Add the nearby zeros and compare the departure direction.',
            'Check all five closed-loop poles at the demonstrated gains.',
        ],
        objectives=[
            'Explain how zeros associated with sensor location can change flexible-mode motion.',
            'Distinguish an initial departure direction from a stability conclusion at a finite gain.',
        ],
        accomplishments=[
            'The nearby zeros reverse the initial departure of the upper flexible branch in the supplied models.',
            'At $K=100$, both models are stable.\nAt $K=200$, the noncollocated model has an unstable flexible pair, while the collocated model remains stable.',
            'Initial direction alone does not establish stability.\nAll five poles must be checked at the selected gain.',
        ],
        connection=r'''A flexible robot arm can move at both the driven joint and a remote measurement point.

The sensor location affects which motion the feedback loop measures, so a rigid-body model can miss a flexible-mode instability.

These results apply to the supplied plants.

Their low-frequency gains differ, so equal numerical gains do not establish an equal-performance comparison or a general rule for every sensor arrangement.''',
        bridge='The next round follows several interacting branches and checks repeated roots that occur away from the real axis.',
    ),
    dict(
        tasks=[
            'Sketch the starting geometry of a fourth-order locus.',
            'Use the supplied substitution to find the real repeated root.',
            'Find the conjugate complex repeated roots and count their multiplicities.',
            'Predict and check the branch motion between the two events.',
        ],
        objectives=[
            'Use $P=0$ and $P_s=0$ to identify repeated roots, including nonreal roots.',
            'Distinguish multiplicity, local departure direction, and the later shape of a branch.',
        ],
        accomplishments=[
            'At $K=4$, the real roots meet at $s=-1$, forming one double root.',
            'At $K=25/4$, roots meet at $s=-1\\pm j\\sqrt{3/2}$.\nEach location is a double root, accounting for all four roots.',
            'Between the events, all four roots lie on the line with real part $-1$.\nAfter the complex meetings, the branches initially split left and right, then curve.',
        ],
        connection=r'''Repeated transfer-function poles connect this locus to the critically damped oscillator studied earlier.

In the time response, a repeated pole can introduce a factor of $t$ multiplying an exponential.

Repeated complex poles can similarly produce $t$ times a damped oscillation.

Near a repeated root, a numerical solver may display slightly separated roots.

Exact factorization distinguishes the true multiplicity from numerical splitting.

The local tangent describes only the initial motion after the meeting.''',
        bridge='The next round uses locus geometry to decide whether proportional gain can meet a motor-position performance target.',
    ),
    dict(
        tasks=[
            'Locate the motor poles as proportional gain changes.',
            'Translate overshoot and settling requirements into a target pole region.',
            'Select a damping gain and check a proposed off-locus pole.',
            'Compare the step responses at two gains in the instructor demonstration.',
        ],
        objectives=[
            'Use a locus to assess whether gain alone can reach a performance target.',
            'Apply the angle condition before the magnitude condition and distinguish response estimates from measured metrics.',
        ],
        accomplishments=[
            'Once the motor poles become complex, their real part remains $-1/2$.\nIncreasing gain cannot move these branches farther left.',
            'At $K=1$, overshoot is 16.30% and the measured 1% settling time is about 8.781 s.\nThis choice fails the original requirements.',
            'The proposed pole $-2+2j$ requires $K=2+6j$, which fails the requirement for a real positive gain.\nTaking its magnitude cannot make the point reachable.',
        ],
        connection=r'''For a motor-position servo, increasing proportional gain changes the balance between oscillation frequency and damping.

In this model, larger gain increases overshoot without increasing the complex poles' decay rate.

A PD or lead controller can change the locus itself.

After choosing that structure, check the complete response against the actual specifications because the pole-region settling rule is an estimate.''',
        bridge='The next round adds a third plant pole and a tracking requirement, so the gain must be assessed against both transient behavior and steady-state error.',
    ),
    dict(
        tasks=[
            'Intersect the cubic locus with the ray for a damping ratio of $1/2$.',
            'Find the third pole and check the stable gain interval.',
            'Predict the dominant-pair response and calculate unit-ramp error.',
            'Compare the complete response and inspect the poles at the gain required for tracking.',
        ],
        objectives=[
            'Verify a dominant-pair approximation against all poles and the complete response.',
            'Explain why a gain that meets a tracking bound can conflict with a damping target.',
        ],
        accomplishments=[
            'The damping choice $K=224/27$ gives the selected pair and a third pole at $-14/3$.\nThe complete response is close to, but differs from, the pair response.',
            'At this gain, unit-ramp error is $27/28$, exceeding the $0.2$ bound.\nMeeting that bound requires $K\\ge40$.',
            'At $K=40$, the loop is stable, but the pair has damping ratio about $0.03652$.\nThe tracking requirement and the original damping target are not both met.',
        ],
        connection=r'''A robot joint following a constant-speed reference receives a ramp position command.

Zero steady-state error to a fixed position does not guarantee a small error while the target keeps moving.

Lag or proportional-integral (PI) control can improve low-frequency tracking.

Either change requires another check of stability, added modes, and the complete transient response, including any slow tail.''',
        bridge='The exit responses connect these examples: zeros affect the response, phase limits reachable poles, and one gain determines every closed-loop mode.',
    ),
]

for round_data, guide in zip(ROUNDS, ROUND_GUIDES, strict=True):
    round_data.update(guide)
