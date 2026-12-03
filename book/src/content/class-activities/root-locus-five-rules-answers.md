# Root Locus, One Rule at a Time: Complete Answer Key

**ME404 | Instructor copy**

Student activity: [Root Locus, One Rule at a Time](root-locus-five-rules.md).

Open the [51 matching answer pages](root-locus-five-rules-answers-assets/root-locus-five-rules-answers-panels.pdf) for projection. They match the worksheet's page numbers, including the six completed reviews, opening, snapshot discussion, meeting 2 retrieval check, P/PD comparison, exit questions, and optional extensions. The [full instructor PDF](root-locus-five-rules-answers.pdf) has the same first 51 pages, followed by complete derivations and facilitation notes in an appendix.

## Facilitation

Plan two meetings, about 70 minutes through Problem 3 and 75 afterward. The 145-minute budget is 8 opening minutes, 66 construction minutes, 18 Step 6 minutes, 36 review minutes, 6 MATLAB minutes, 5 exit minutes, a 3-minute retrieval attempt, its 1-minute review, and 2 flexible minutes. The snapshot and PD discussions use existing review time.

Students work individually for each 2- or 3-minute interval. Before selected answer reveals, ask for a brief justification: “What did you count to the right?” or “Which rule excludes this candidate?” Then show the matching answer page and have students correct their work in a second color and explain one correction. Preserve immediate feedback. The extra PDF pages organize the existing work; completed reviews use the existing feedback intervals, and optional extensions are outside the core timing.

Treat the intervals as targets. The first arrival-angle explanation and the repeated/complex departures may need longer reviews; reclaim time from later repetitions of branch counts. If needed, preserve Problems 1-3 and 5 as the path to the earlier PD problem and defer Problem 4 or 6 as an extension. Project the supplied vector geometry during Problem 6.

Use only supplied real Step 6 choices during the core interval. Complex and student-chosen points are extensions after review. Show both real choices where useful: Problems 2, 3, and 5 deliberately give the same gain and full pole set from either point. In Problems 1, 4, and 6 the real choices give different gains; use the key or the selected-gain MATLAB call to show each full set. The main panel's plot marks the first reference gain.

The magnitude condition comes from $KL_0(s_d)=-1$, so $K=1/|L_0(s_d)|$. For a monic factored loop, this is the product of pole distances divided by the product of zero distances. Repeated poles contribute repeated distances; an empty zero product is 1. Magnitude alone does not verify phase: in Problem 2, $s=+1$ gives a magnitude of 3 but a signed gain $-3$, so it is not on the positive-gain locus.

Begin with the gain table for $L_0=1/(s+1)$. Plot and label $s=-1,-2,-4$ at $K=0,1,3$. Reinforce that gain varies while the axes remain real and imaginary parts of $s$. The deliverable is six corrected worksheets, the retrieval attempt, and three exit responses.

## Assumptions and calculations

Use negative unity feedback, $L=KB/A$, $K\geq0$, and the full characteristic polynomial $P=A+KB$. The supplied $A,B$ are coprime and monic. At zero gain use $P=A$, even though the zero-gain input-output transfer function simplifies to zero; that cancellation does not erase starting modes.

Real-axis parity counts real poles and zeros, including multiplicity. The centroid is $(\sum p_i-\sum z_i)/(n-m)$, a guide rather than a guaranteed locus point. Departure directions are local.

At a simple pole, $\phi=180^\circ+\sum\arg(p-z)-\sum_{r\ne p}\arg(p-r)$. All vectors run from the other location to the pole. At a repeated starting pole, retain the leading local terms instead.

At a repeated root with $B\ne0$, $P=P_s=0$. Eliminating $K$ gives $A'B-AB'=0$, equivalently $d(-A/B)/ds=0$. Check real candidates against Rule 2 and $K>0$. The positive-gain double-root events here have perpendicular arrival and departure directions.


## Problem 1. One moving pole

$$L_0=\frac1{s+1},\qquad P=K + s + 1.$$

### Rule 1. Mark starts and count endpoints

Poles: $-1$. Finite zeros: $\text{none}$. Count $n=1$, $m=0$. Branches: **1**; finite endpoints: **0**; endpoints at infinity: **1**. Mark every starting pole at $K=0$.

### Rule 2. Test the real-axis intervals

| Interval | Test $s$ | Poles right | Zeros right | Total | Odd/even | On? |
|---|---|---|---|---|---|---|
| $(-\infty,-1)$ | $-2$ | 1 | 0 | 1 | Odd | Yes |
| $(-1,\infty)$ | $0$ | 0 | 0 | 0 | Even | No |

Count real poles **and** real zeros to the right. Only odd totals give allowed intervals.

### Rule 3. Draw the far-away guides

$\sum p_i=-1$, $\sum z_i=0$, and $N=1$.

$$\sigma_a=-1,\qquad \theta_\ell=180^\circ.$$

Draw the dashed guides through the centroid.

### Rule 4. Draw departure and arrival directions

| Starting pole | Left or right? | Angle |
|---|---|---|
| $-1$ | Left | $180^\circ$ |

### Rule 5. Check whether roots meet

The derivative never vanishes. There is no meeting: only one pole moves, from $-1$ toward negative infinity.

### Derivation of the meeting test

$$K(s)=-\frac{A}{B}=-(s+1),\qquad
\frac{dK}{ds}=-\frac{A'B-AB'}{B^2}=-1.$$

Here $A'B-AB'=1$.

The constant derivative is never zero; the single root $s=-1-K$ moves left for increasing gain.

![Completed construction for Problem 1.](root-locus-five-rules-answers-assets/figures/problem-1-rule-5.svg)

### Step 6. Choose a point and find its gain

From $KL_0(s_d)=-1$, $K|L_0(s_d)|=1$. Multiply pole distances and divide by zero distances; first confirm phase or Rule 2.

Use the supplied real choices during the core interval. Complex or student-chosen points are extensions after review. Mark every root of $A+KB$ at the selected gain.

**Choice $s_d=-2$.** The signed check $-A(s_d)/B(s_d)=1>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(1\right)}{1}=1,\\
P(s)&=s + 2,\\
\text{All poles: }&\left\{-2\right\}.
\end{aligned}$$


**Choice $s_d=-3$.** The signed check $-A(s_d)/B(s_d)=2>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(2\right)}{1}=2,\\
P(s)&=s + 3,\\
\text{All poles: }&\left\{-3\right\}.
\end{aligned}$$


One gain fixes the full root set. Different points can correspond to the same gain; several supplied choices deliberately show this.

![All closed-loop poles at the first reference gain for Problem 1.](root-locus-five-rules-answers-assets/figures/problem-1-rule-6.svg)

## Problem 2. Two poles meet

$$L_0=\frac1{s(s+2)},\qquad P=K + s^{2} + 2 s.$$

### Rule 1. Mark starts and count endpoints

Poles: $0, -2$. Finite zeros: $\text{none}$. Count $n=2$, $m=0$. Branches: **2**; finite endpoints: **0**; endpoints at infinity: **2**. Mark every starting pole at $K=0$.

### Rule 2. Test the real-axis intervals

| Interval | Test $s$ | Poles right | Zeros right | Total | Odd/even | On? |
|---|---|---|---|---|---|---|
| $(-\infty,-2)$ | $-3$ | 2 | 0 | 2 | Even | No |
| $(-2,0)$ | $-1$ | 1 | 0 | 1 | Odd | Yes |
| $(0,\infty)$ | $1$ | 0 | 0 | 0 | Even | No |

Count real poles **and** real zeros to the right. Only odd totals give allowed intervals.

### Rule 3. Draw the far-away guides

$\sum p_i=-2$, $\sum z_i=0$, and $N=2$.

$$\sigma_a=-1,\qquad \theta_\ell=90^\circ, 270^\circ.$$

Draw the dashed guides through the centroid.

### Rule 4. Draw departure and arrival directions

| Starting pole | Left or right? | Angle |
|---|---|---|
| $-2$ | Right | $0^\circ$ |
| $0$ | Left | $180^\circ$ |

### Rule 5. Check whether roots meet

At $s=-1$, the point is in $(-2,0)$ and $K=1>0$. This is a breakaway: horizontal arrivals and vertical departures. At $K=1$, $P=(s+1)^2$.

### Derivation of the meeting test

$$K(s)=-\frac{A}{B}=-s(s+2),\qquad
\frac{dK}{ds}=-\frac{A'B-AB'}{B^2}=- 2 \left(s + 1\right).$$

Here $A'B-AB'=2 s + 2$.

At $K=1$, $P=s^2+2s+1=(s+1)^2$. Write $s=-1+\delta$, $K=1+\varepsilon$: $P=\delta^2+\varepsilon$. Negative $\varepsilon$ gives real arrivals; positive $\varepsilon$ gives vertical departures.

### Review: simultaneous pole snapshots

The feedback equation gives $P=s(s+2)+K=s^2+2s+K=0$. Completing the square gives $(s+1)^2=1-K$, hence $s=-1\pm\sqrt{1-K}$.

| Gain $K$ | Both roots to mark together |
|---|---|
| $0$ | $0,-2$ |
| $3/4$ | $-1/2,-3/2$ |
| $1$ | $-1,-1$ (double root) |
| $2$ | $-1+j,-1-j$ |

Use one shared gain label or color for both roots in each row. **The mixed pair is impossible:** $-1/2$ belongs to $K=3/4$, while $-1+j$ belongs to $K=2$. At $K=1$, two roots occupy one location; label it double root. For $K>1$, $1-K<0$, so the pair leaves the real axis.

Ask for the mixed-pair decision before revealing its explanation. This review adapts Nise, 7th edition, §8.2, Table 8.1 and Figure 8.5, to the existing plant.

![Four simultaneous pole snapshots for Problem 2.](root-locus-five-rules-answers-assets/figures/problem-2-snapshots.svg)


![Completed construction for Problem 2.](root-locus-five-rules-answers-assets/figures/problem-2-rule-5.svg)

### Step 6. Choose a point and find its gain

From $KL_0(s_d)=-1$, $K|L_0(s_d)|=1$. Multiply pole distances and divide by zero distances; first confirm phase or Rule 2.

Use the supplied real choices during the core interval. Complex or student-chosen points are extensions after review. Mark every root of $A+KB$ at the selected gain.

**Choice $s_d=- \frac{1}{2}$.** The signed check $-A(s_d)/B(s_d)=\frac{3}{4}>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(\frac{1}{2}\right)\cdot\left(\frac{3}{2}\right)}{1}=\frac{3}{4},\\
P(s)&=\frac{\left(2 s + 1\right) \left(2 s + 3\right)}{4},\\
\text{All poles: }&\left\{- \frac{3}{2},\quad - \frac{1}{2}\right\}.
\end{aligned}$$


**Choice $s_d=- \frac{3}{2}$.** The signed check $-A(s_d)/B(s_d)=\frac{3}{4}>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(\frac{3}{2}\right)\cdot\left(\frac{1}{2}\right)}{1}=\frac{3}{4},\\
P(s)&=\frac{\left(2 s + 1\right) \left(2 s + 3\right)}{4},\\
\text{All poles: }&\left\{- \frac{3}{2},\quad - \frac{1}{2}\right\}.
\end{aligned}$$


**Choice $s_d=-1 + j$.** The signed check $-A(s_d)/B(s_d)=2>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(\sqrt{2}\right)\cdot\left(\sqrt{2}\right)}{1}=2,\\
P(s)&=s^{2} + 2 s + 2,\\
\text{All poles: }&\left\{-1\pm j\,1\right\}.
\end{aligned}$$


One gain fixes the full root set. Different points can correspond to the same gain; several supplied choices deliberately show this.

**Magnitude-only decision: no.** Any one explanation suffices. Rule 2 gives zero poles or zeros to the right of $+1$, so it is off the positive-gain locus. The signed gain is $K(1)=-1(1+2)=-3$. At the claimed positive gain $K=3$, $P(1)=1+2+3=6\ne0$. Magnitude alone does not establish locus membership.

![All closed-loop poles at the first reference gain for Problem 2.](root-locus-five-rules-answers-assets/figures/problem-2-rule-6.svg)

## Problem 3. A finite zero is an endpoint

$$L_0=\frac{s+2}{(s+1)(s+3)},\qquad P=K s + 2 K + s^{2} + 4 s + 3.$$

### Rule 1. Mark starts and count endpoints

Poles: $-1, -3$. Finite zeros: $-2$. Count $n=2$, $m=1$. Branches: **2**; finite endpoints: **1**; endpoints at infinity: **1**. Mark every starting pole at $K=0$.

### Rule 2. Test the real-axis intervals

| Interval | Test $s$ | Poles right | Zeros right | Total | Odd/even | On? |
|---|---|---|---|---|---|---|
| $(-\infty,-3)$ | $-4$ | 2 | 1 | 3 | Odd | Yes |
| $(-3,-2)$ | $-2.5$ | 1 | 1 | 2 | Even | No |
| $(-2,-1)$ | $-1.5$ | 1 | 0 | 1 | Odd | Yes |
| $(-1,\infty)$ | $0$ | 0 | 0 | 0 | Even | No |

Count real poles **and** real zeros to the right. Only odd totals give allowed intervals.

### Rule 3. Draw the far-away guides

$\sum p_i=-4$, $\sum z_i=-2$, and $N=1$.

$$\sigma_a=-2,\qquad \theta_\ell=180^\circ.$$

Draw the dashed guides through the centroid.

### Rule 4. Draw departure and arrival directions

| Starting pole | Left or right? | Angle |
|---|---|---|
| $-3$ | Left | $180^\circ$ |
| $-1$ | Left | $180^\circ$ |

At the simple zero $z=-2$, use the arrival-angle formula

$$\psi=180^\circ+\Theta_p-\Theta_{z,\mathrm{other}}.$$

For arrival, the vectors run from the poles and other zeros **to $z$**. The pole at $-1$ gives the vector $-1$, at $180^\circ$; the pole at $-3$ gives $+1$, at $0^\circ$. There are no other zeros. Thus

$$\psi=180^\circ+(180^\circ+0^\circ)-0^\circ
=360^\circ\equiv0^\circ.$$

The arrival ray runs **rightward from the zero to nearby branch points**. The branch approaches from the right along $(-2,-1)$, and its increasing-$K$ motion arrow points **leftward toward the zero**, at $180^\circ$. These two directions are opposite.

To derive the formula, the loop phase near a simple zero is $\psi+\Theta_{z,\mathrm{other}}-\Theta_p=180^\circ$ modulo $360^\circ$. Solving for $\psi$ gives the stated formula. Equivalently, write $s=-2+\delta$. The exact characteristic polynomial becomes $\delta^2+K\delta-1=0$. The branch tending to the zero has

$$\delta=\frac{-K+\sqrt{K^2+4}}{2}>0,\qquad
\delta\sim\frac1K\quad(K\to\infty).$$

It stays to the right of the zero and moves left toward it. This independently confirms both the $0^\circ$ arrival ray and the leftward gain arrow.

### Rule 5. Check whether roots meet

The numerator $(s+2)^2+1$ is strictly positive on the real axis. There is no real-axis meeting. One branch goes from $-1$ toward the zero at $-2$; the other goes from $-3$ to negative infinity.

### Derivation of the meeting test

$$K(s)=-\frac{A}{B}=-\frac{(s+1)(s+3)}{s+2},\qquad
\frac{dK}{ds}=-\frac{A'B-AB'}{B^2}=- \frac{s^{2} + 4 s + 5}{\left(s + 2\right)^{2}}.$$

Here $A'B-AB'=s^{2} + 4 s + 5$.

Long division gives $K=-(s+2)+1/(s+2)$, so $dK/ds=-1-1/(s+2)^2<0$ for real $s\ne-2$. No meeting occurs. The zero at $-2$ is approached from the right.

![Completed construction for Problem 3.](root-locus-five-rules-answers-assets/figures/problem-3-rule-5.svg)

### Step 6. Choose a point and find its gain

From $KL_0(s_d)=-1$, $K|L_0(s_d)|=1$. Multiply pole distances and divide by zero distances; first confirm phase or Rule 2.

Use the supplied real choices during the core interval. Complex or student-chosen points are extensions after review. Mark every root of $A+KB$ at the selected gain.

**Choice $s_d=- \frac{3}{2}$.** The signed check $-A(s_d)/B(s_d)=\frac{3}{2}>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(\frac{1}{2}\right)\cdot\left(\frac{3}{2}\right)}{\left(\frac{1}{2}\right)}=\frac{3}{2},\\
P(s)&=\frac{\left(s + 4\right) \left(2 s + 3\right)}{2},\\
\text{All poles: }&\left\{-4,\quad - \frac{3}{2}\right\}.
\end{aligned}$$


**Choice $s_d=-4$.** The signed check $-A(s_d)/B(s_d)=\frac{3}{2}>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(3\right)\cdot\left(1\right)}{\left(2\right)}=\frac{3}{2},\\
P(s)&=\frac{\left(s + 4\right) \left(2 s + 3\right)}{2},\\
\text{All poles: }&\left\{-4,\quad - \frac{3}{2}\right\}.
\end{aligned}$$


One gain fixes the full root set. Different points can correspond to the same gain; several supplied choices deliberately show this.

![All closed-loop poles at the first reference gain for Problem 3.](root-locus-five-rules-answers-assets/figures/problem-3-rule-6.svg)

## Start meeting 2: retrieval answer

The starts are $0,-4$; only $(-4,0)$ passes Rule 2. Both real branches move inward. With $A=s(s+4)$ and $B=1$,

$$K(s)=-s(s+4),\qquad -2s-4=0\ \Longrightarrow\ s=-2,\qquad K=4.$$

At the event $P=s^2+4s+4=(s+2)^2$: a breakaway. Setting $s=-2+\delta$, $K=4+\varepsilon$ gives $\delta^2+\varepsilon=0$, so the roots leave vertically as gain increases. Optional: $\sigma_a=-2$ and angles $90^\circ,270^\circ$.

Ask one student which rule supplied their first step before revealing the answer. Review immediately; distinguish a sign error from difficulty initiating the construction.

![Retrieval construction and double root at gain 4.](root-locus-five-rules-answers-assets/figures/retrieval-answer.svg)


## Problem 4. Three poles and a candidate check

$$L_0=\frac1{s(s+2)(s+4)},\qquad P=K + s^{3} + 6 s^{2} + 8 s.$$

### Rule 1. Mark starts and count endpoints

Poles: $0, -2, -4$. Finite zeros: $\text{none}$. Count $n=3$, $m=0$. Branches: **3**; finite endpoints: **0**; endpoints at infinity: **3**. Mark every starting pole at $K=0$.

### Rule 2. Test the real-axis intervals

| Interval | Test $s$ | Poles right | Zeros right | Total | Odd/even | On? |
|---|---|---|---|---|---|---|
| $(-\infty,-4)$ | $-5$ | 3 | 0 | 3 | Odd | Yes |
| $(-4,-2)$ | $-3$ | 2 | 0 | 2 | Even | No |
| $(-2,0)$ | $-1$ | 1 | 0 | 1 | Odd | Yes |
| $(0,\infty)$ | $1$ | 0 | 0 | 0 | Even | No |

Count real poles **and** real zeros to the right. Only odd totals give allowed intervals.

### Rule 3. Draw the far-away guides

$\sum p_i=-6$, $\sum z_i=0$, and $N=3$.

$$\sigma_a=-2,\qquad \theta_\ell=60^\circ, 180^\circ, 300^\circ.$$

Draw the dashed guides through the centroid.

### Rule 4. Draw departure and arrival directions

| Starting pole | Left or right? | Angle |
|---|---|---|
| $-4$ | Left | $180^\circ$ |
| $-2$ | Right | $0^\circ$ |
| $0$ | Left | $180^\circ$ |

### Rule 5. Check whether roots meet

Keep $s=-0.8453$, in $(-2,0)$ with $K\approx3.0792>0$: a breakaway. Reject $s=-3.1547$, in the forbidden interval $(-4,-2)$ with negative gain.

### Derivation of the meeting test

$$K(s)=-\frac{A}{B}=-s(s+2)(s+4),\qquad
\frac{dK}{ds}=-\frac{A'B-AB'}{B^2}=- 3 s^{2} - 12 s - 8.$$

Here $A'B-AB'=3 s^{2} + 12 s + 8$.

The stationary equation is $3s^2+12s+8=0$. Thus $s_\pm=-2\pm2\sqrt3/3$ and $K_\pm=\pm16\sqrt3/9$. Retain $s_+$; reject $s_-$. At the accepted gain,

$$P=\left(s+2-\frac{2\sqrt3}{3}\right)^2\left(s+2+\frac{4\sqrt3}{3}\right).$$

The third pole is $-2-4\sqrt3/3$. At $s=s_++\delta$, $K=K_++\varepsilon$,

$$P=2\sqrt3\,\delta^2+\delta^3+\varepsilon,\qquad
\delta^2\approx-\frac{\varepsilon}{2\sqrt3}.$$

This gives real arrivals and vertical departures.

![Completed construction for Problem 4.](root-locus-five-rules-answers-assets/figures/problem-4-rule-5.svg)

### Step 6. Choose a point and find its gain

From $KL_0(s_d)=-1$, $K|L_0(s_d)|=1$. Multiply pole distances and divide by zero distances; first confirm phase or Rule 2.

Use the supplied real choices during the core interval. Complex or student-chosen points are extensions after review. Mark every root of $A+KB$ at the selected gain.

**Choice $s_d=- \frac{1}{2}$.** The signed check $-A(s_d)/B(s_d)=\frac{21}{8}>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(\frac{1}{2}\right)\cdot\left(\frac{3}{2}\right)\cdot\left(\frac{7}{2}\right)}{1}=\frac{21}{8},\\
P(s)&=\frac{\left(2 s + 1\right) \left(4 s^{2} + 22 s + 21\right)}{8},\\
\text{All poles: }&\left\{- \frac{11}{4} - \frac{\sqrt{37}}{4},\quad - \frac{11}{4} + \frac{\sqrt{37}}{4},\quad - \frac{1}{2}\right\}.
\end{aligned}$$

Numerically, the full pole set is $\left\{-4.2707,\quad -1.2293,\quad -0.5\right\}$.

**Choice $s_d=-5$.** The signed check $-A(s_d)/B(s_d)=15>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(5\right)\cdot\left(3\right)\cdot\left(1\right)}{1}=15,\\
P(s)&=\left(s + 5\right) \left(s^{2} + s + 3\right),\\
\text{All poles: }&\left\{-5,\quad - \frac{1}{2}\pm j\,\frac{\sqrt{11}}{2}\right\}.
\end{aligned}$$

Numerically, the full pole set is $\left\{-5,\quad -0.5\pm j\,1.6583\right\}$.

One gain fixes the full root set. Different points can correspond to the same gain; several supplied choices deliberately show this.

![All closed-loop poles at the first reference gain for Problem 4.](root-locus-five-rules-answers-assets/figures/problem-4-rule-6.svg)

## Problem 5. Two branches start at the same pole

$$L_0=\frac{s+1}{s^2},\qquad P=K s + K + s^{2}.$$

### Rule 1. Mark starts and count endpoints

Poles: $0, 0$. Finite zeros: $-1$. Count $n=2$, $m=1$. Branches: **2**; finite endpoints: **1**; endpoints at infinity: **1**. Mark every starting pole at $K=0$. Annotate the origin cross with multiplicity 2.

### Rule 2. Test the real-axis intervals

| Interval | Test $s$ | Poles right | Zeros right | Total | Odd/even | On? |
|---|---|---|---|---|---|---|
| $(-\infty,-1)$ | $-2$ | 2 | 1 | 3 | Odd | Yes |
| $(-1,0)$ | $-0.5$ | 2 | 0 | 2 | Even | No |
| $(0,\infty)$ | $1$ | 0 | 0 | 0 | Even | No |

Count real poles **and** real zeros to the right. Only odd totals give allowed intervals.

### Rule 3. Draw the far-away guides

$\sum p_i=0$, $\sum z_i=-1$, and $N=1$.

$$\sigma_a=1,\qquad \theta_\ell=180^\circ.$$

Draw the dashed guides through the centroid. **Centroid decision: no.** At $s=+1$, there are zero real poles and zeros to the right, an even count. Rule 2 excludes this point. The centroid locates the asymptote, not a closed-loop pole.

### Rule 4. Draw departure and arrival directions

A departure angle is the initial direction of a closed-loop branch as positive gain increases from zero. For a starting pole $p$ of multiplicity $q$,

$$\phi_\ell=\frac{180^\circ+\Theta_z-\Theta_p+360^\circ\ell}{q},
\qquad \ell=0,\ldots,q-1.$$

The vector angles are measured from each zero or other pole to $p$. Sum zero angles in $\Theta_z$ and other-pole angles in $\Theta_p$; exclude every copy of the pole being examined. The unknown departure angle appears $q$ times in the phase condition, giving $q\phi=180^\circ+\Theta_z-\Theta_p+360^\circ\ell$.

Here $p=0$, $q=2$. The vector from the zero at $-1$ to the double pole at $s=0$ is $+1$, directed right, so $\Theta_z=0^\circ$. Excluding both copies of the origin pole leaves no other poles, hence $\Theta_p=0^\circ$. Therefore

$$\phi_0=\frac{180^\circ}{2}=90^\circ,\qquad
\phi_1=\frac{180^\circ+360^\circ}{2}=270^\circ=-90^\circ.$$

Draw one initial arrow upward and one downward. Two branches start at the same point but leave in different directions, separated by $360^\circ/q=180^\circ$. Their tangent directions do not imply that the full branches stay vertical.

An independent local check comes from $s^2+K(s+1)=0$: near the origin, $s+1\approx1$, so $s^2\approx-K$. Thus $s\approx\pm j\sqrt K$, confirming the up/down tangents.

### Rule 5. Check whether roots meet

The point $s=0$ gives $K=0$, the repeated start, not a positive-gain meeting. At $s=-2$, $K=4$ and $P=(s+2)^2$: a break-in. One branch then moves toward $-1$, the other toward negative infinity.

### Derivation of the meeting test

$$K(s)=-\frac{A}{B}=-\frac{s^2}{s+1},\qquad
\frac{dK}{ds}=-\frac{A'B-AB'}{B^2}=- \frac{s \left(s + 2\right)}{\left(s + 1\right)^{2}}.$$

Here $A'B-AB'=s^{2} + 2 s$.

At $K=4$, $P=s^2+4s+4=(s+2)^2$. With $s=-2+\delta$ and $K=4+\varepsilon$,

$$P=\delta^2+\varepsilon(\delta-1)=0,\qquad\delta^2\approx\varepsilon.$$

Below this gain, the pair arrives vertically; above it, real roots separate horizontally. The earlier candidate $s=0$ is the repeated start at zero gain.

To verify the curved locus, set $s=x+jy$, $y\ne0$. The imaginary part is $y(2x+K)=0$, hence $K=-2x$. The real part is $x^2-y^2+Kx+K=0$. Substitution gives $-x^2-y^2-2x=0$, or $(x+1)^2+y^2=1$. The two arcs run from zero to $-2$; the subsequent real branches approach $-1$ and negative infinity. This derivation supports the instructor's sketch and is not a student task.

![Completed construction for Problem 5.](root-locus-five-rules-answers-assets/figures/problem-5-rule-5.svg)

### Step 6. Choose a point and find its gain

From $KL_0(s_d)=-1$, $K|L_0(s_d)|=1$. Multiply pole distances and divide by zero distances; first confirm phase or Rule 2.

Use the supplied real choices during the core interval. Complex or student-chosen points are extensions after review. Mark every root of $A+KB$ at the selected gain.

**Choice $s_d=-3$.** The signed check $-A(s_d)/B(s_d)=\frac{9}{2}>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(3\right)\cdot\left(3\right)}{\left(2\right)}=\frac{9}{2},\\
P(s)&=\frac{\left(s + 3\right) \left(2 s + 3\right)}{2},\\
\text{All poles: }&\left\{-3,\quad - \frac{3}{2}\right\}.
\end{aligned}$$


**Choice $s_d=- \frac{3}{2}$.** The signed check $-A(s_d)/B(s_d)=\frac{9}{2}>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(\frac{3}{2}\right)\cdot\left(\frac{3}{2}\right)}{\left(\frac{1}{2}\right)}=\frac{9}{2},\\
P(s)&=\frac{\left(s + 3\right) \left(2 s + 3\right)}{2},\\
\text{All poles: }&\left\{-3,\quad - \frac{3}{2}\right\}.
\end{aligned}$$


**Choice $s_d=-1 + j$.** The signed check $-A(s_d)/B(s_d)=2>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(\sqrt{2}\right)\cdot\left(\sqrt{2}\right)}{\left(1\right)}=2,\\
P(s)&=s^{2} + 2 s + 2,\\
\text{All poles: }&\left\{-1\pm j\,1\right\}.
\end{aligned}$$


One gain fixes the full root set. Different points can correspond to the same gain; several supplied choices deliberately show this.

![All closed-loop poles at the first reference gain for Problem 5.](root-locus-five-rules-answers-assets/figures/problem-5-rule-6.svg)

### Return to gain design: proportional versus PD

At $K=2$, proportional control gives $P_{\rm P}=s^2+2$, so $s=\pm j\sqrt2$. The PD loop gives $P_{\rm PD}=s^2+2s+2=(s+1)^2+1$, so $s=-1\pm j$.

A mode at $s=\sigma\pm j\omega$ has the real form $e^{\sigma t}(c_1\cos\omega t+c_2\sin\omega t)$. Thus the proportional case has undamped free oscillations ($\sigma=0$); the PD case has decaying free oscillations ($\sigma=-1$). It is the negative real part that supplies decay.

Use this short comparison before resuming the older activity's damping-ratio or overshoot design. Ask students for the coordinate before revealing the explanation.

![Proportional and PD pole sets at the same gain 2.](root-locus-five-rules-answers-assets/figures/pd-comparison.svg)


## Problem 6. A complex starting pair

$$L_0=\frac1{s[(s+2)^2+4]},\qquad P=K + s^{3} + 4 s^{2} + 8 s.$$

### Rule 1. Mark starts and count endpoints

Poles: $0, -2+2j, -2-2j$. Finite zeros: $\text{none}$. Count $n=3$, $m=0$. Branches: **3**; finite endpoints: **0**; endpoints at infinity: **3**. Mark every starting pole at $K=0$.

### Rule 2. Test the real-axis intervals

| Interval | Test $s$ | Poles right | Zeros right | Total | Odd/even | On? |
|---|---|---|---|---|---|---|
| $(-\infty,0)$ | $-1$ | 1 | 0 | 1 | Odd | Yes |
| $(0,\infty)$ | $1$ | 0 | 0 | 0 | Even | No |

Count real poles **and** real zeros to the right. Only odd totals give allowed intervals.

### Rule 3. Draw the far-away guides

$\sum p_i=-4$, $\sum z_i=0$, and $N=3$.

$$\sigma_a=- \frac{4}{3},\qquad \theta_\ell=60^\circ, 180^\circ, 300^\circ.$$

Draw the dashed guides through the centroid.

### Rule 4. Draw departure and arrival directions

Use the same formula as in Problem 5:

$$\phi_\ell=\frac{180^\circ+\Theta_z-\Theta_p+360^\circ\ell}{q}.$$

Each pole is simple, so $q=1$ and only $\ell=0$ is needed at each pole. All vectors run from zeros or other poles to the pole $p$ being examined. There are no finite zeros, hence $\Theta_z=0^\circ$.

At $p=-2+2j$, the vector from the conjugate pole is $4j$, at $90^\circ$; the vector from the pole at $s=0$ is $-2+2j$, at $135^\circ$. Therefore $\Theta_p=225^\circ$, and

$$\phi_0=\frac{180^\circ+0^\circ-225^\circ+360^\circ(0)}{1}
=-45^\circ=315^\circ.$$

The upper branch initially moves **down-right**. By conjugate symmetry, the lower branch leaves at $+45^\circ$, **up-right**. Negative angles are measured clockwise from the positive real axis.

At the real pole $p=0$, the vectors from the complex poles are $2-2j$ and $2+2j$, at $-45^\circ$ and $45^\circ$. Their angles sum to zero, so the formula gives $\phi_0=180^\circ$: leftward, agreeing with Rule 2.

### Rule 5. Check whether roots meet

The derivative is strictly negative for real $s$: no real-axis meeting. The real branch runs left from the origin. The upper complex branch initially moves down-right, and the lower branch initially moves up-right.

### Derivation of the meeting test

$$K(s)=-\frac{A}{B}=-s[(s+2)^2+4],\qquad
\frac{dK}{ds}=-\frac{A'B-AB'}{B^2}=- 3 s^{2} - 8 s - 8.$$

Here $A'B-AB'=3 s^{2} + 8 s + 8$.

Expand $K=-s^3-4s^2-8s$. Then

$$\frac{dK}{ds}=-(3s^2+8s+8)
=-\left[3\left(s+\frac43\right)^2+\frac83\right]<0.$$

There is no real-axis meeting. The upper-pole vector from the pole at $s=0$ is $-2+2j$, at $135^\circ$; the vector from the conjugate pole is $4j$, at $90^\circ$. The simple-pole formula gives $-45^\circ$; reflect it for the lower branch.

![Completed construction for Problem 6.](root-locus-five-rules-answers-assets/figures/problem-6-rule-5.svg)

### Step 6. Choose a point and find its gain

From $KL_0(s_d)=-1$, $K|L_0(s_d)|=1$. Multiply pole distances and divide by zero distances; first confirm phase or Rule 2.

Use the supplied real choices during the core interval. Complex or student-chosen points are extensions after review. Mark every root of $A+KB$ at the selected gain.

**Choice $s_d=-1$.** The signed check $-A(s_d)/B(s_d)=5>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(1\right)\cdot\left(\sqrt{5}\right)\cdot\left(\sqrt{5}\right)}{1}=5,\\
P(s)&=\left(s + 1\right) \left(s^{2} + 3 s + 5\right),\\
\text{All poles: }&\left\{- \frac{3}{2}\pm j\,\frac{\sqrt{11}}{2},\quad -1\right\}.
\end{aligned}$$

Numerically, the full pole set is $\left\{-1.5\pm j\,1.6583,\quad -1\right\}$.

**Choice $s_d=-2$.** The signed check $-A(s_d)/B(s_d)=8>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(2\right)\cdot\left(2\right)\cdot\left(2\right)}{1}=8,\\
P(s)&=\left(s + 2\right) \left(s^{2} + 2 s + 4\right),\\
\text{All poles: }&\left\{-2,\quad -1\pm j\,\sqrt{3}\right\}.
\end{aligned}$$

Numerically, the full pole set is $\left\{-2,\quad -1\pm j\,1.7321\right\}$.

**Choice $s_d=-1 + \sqrt{3} j$.** The signed check $-A(s_d)/B(s_d)=8>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{aligned}
K&=\frac{\left(2\right)\cdot\left(- \sqrt{2} + \sqrt{6}\right)\cdot\left(\sqrt{2} + \sqrt{6}\right)}{1}=8,\\
P(s)&=\left(s + 2\right) \left(s^{2} + 2 s + 4\right),\\
\text{All poles: }&\left\{-2,\quad -1\pm j\,\sqrt{3}\right\}.
\end{aligned}$$

Numerically, the full pole set is $\left\{-2,\quad -1\pm j\,1.7321\right\}$.

One gain fixes the full root set. Different points can correspond to the same gain; several supplied choices deliberately show this.

![All closed-loop poles at the first reference gain for Problem 6.](root-locus-five-rules-answers-assets/figures/problem-6-rule-6.svg)

## Exit answers

1. The locus collects all closed-loop pole locations as gain varies. At one fixed gain, there is one full set of pole locations, rather than every point along the curves.
2. At $s=-2.5$ in Problem 3, the pole at $-1$ and zero at $-2$ are to the right. The count is two, even, so the point is off the real-axis locus.
3. For example, in Problem 2, choose $s_d=-1/2$. The gain is $K=3/4$, and the other pole is $-3/2$. Both are poles at the same gain. Accept any verified choice from Problems 2-6 and a correct companion pole.

## Optional response interpretation

During the Problem 4 or 6 MATLAB review, ask, “Does every positive gain give a stable closed loop?” No: the complex branches eventually enter the right half-plane. Use the sketch or MATLAB for this qualitative question; no new Routh calculation is part of the activity. Keep it optional if the new geometry needs more review time.

## MATLAB and reproducibility

In MATLAB, set the current folder to the answer-assets directory. After Step 6 for Problem `n`, call `five_rules_demo(n,K)` to show every closed-loop pole at the chosen positive gain `K`. For example, `five_rules_demo(2,0.75)` shows poles at $-0.5$ and $-1.5$. Call `five_rules_demo(n)` to compare several gain sets.

Run `verify_five_rules_matlab` for all six checks. It compares Control System Toolbox poles with roots of the full characteristic polynomial, verifies the magnitude and phase conditions at every supplied point, and saves six private demonstration figures. All checks passed on November 12, 2026: 34 gain sets, 15 point choices, and six chosen-gain calls, including zero-gain starts and the three positive-gain double-root events.

The full check also calls `verify_concept_checks`, which verifies the four simultaneous snapshots, the retrieval breakaway, the proportional and PD pole sets, and the magnitude counterexample. Run that function alone for a check without figure exports.

Rebuild all Markdown, plots, printable PDFs, and answer panels from the repository root:

~~~sh
MPLCONFIGDIR=/private/tmp/me404-mpl .venv/bin/python \
  ./book/src/content/class-activities/\
root-locus-five-rules-answers-assets/build_materials.py
~~~

The builder shares model data across student and instructor materials; verifies symbolic derivatives, repeated-root factorizations, all 15 point-gain choices and their full pole sets; and uses Pandoc and the installed XeLaTeX toolchain for typesetting. Public student figures contain blank axes and supplied vector geometry.

## Sources and publication

FPE, *Feedback Control of Dynamic Systems*, 8th edition, §§5.2.1-5.2.3, checked against the corresponding 7th-edition sections, including pp. 248-250; Nise, *Control Systems Engineering*, 7th edition, §§8.2-8.5. The snapshot method adapts Nise §8.2, Table 8.1 and Figure 8.5, to the existing Problem 2. Problems 1 and 3 and the retrieval check are course examples; Problem 2 rescales FPE Example 5.1; Problem 4 is the course cubic; Problem 5 uses FPE Example 5.3; Problem 6 is a course variant with pole locations halved from FPE Eq. (5.20).

This full answer is unlisted in SUMMARY.md. Build with `bash scripts/build_book.sh`, which excludes this answer and strips its PDF and answer-assets folder from public output. The student PDF intentionally includes preceding construction answers and completed core reviews; the full instructor reference and derivation appendix remain unlisted.

