# Problem Set 6 · Frequency response

**ME404 · Fall 2026**  
**Due Thursday, December 17, 2026, at 11:59 PM Boston time (electronic submission).**  
**Reading** Franklin, Powell, and Emami-Naeini, *Feedback Control of Dynamic Systems*, 8th ed., §§6.1–6.6.  
**Grading** 100 points. Show what you read from each plot. Reasonable graph estimates earn full credit.

[Printable problem set with sketch grids (PDF)](ps6.pdf)

**AI use on Problems 1–4.** You may ask AI for hints, worked steps, MATLAB commands, or feedback on an answer at any point. Draw and label the requested sketches yourself, on paper or with a stylus. Show enough of your own work that someone can tell how you got each result. MATLAB is optional.

Use continuous-time, unity negative feedback. The loop transfer function is $L(s)$, the tracking error is $e=r-y$, and frequency $\omega$ is in rad/s. Magnitude in decibels is $M=20\log_{10}|L(j\omega)|$, so $|L|=10^{M/20}$.

## 1. Sketch three Bode plots (30 points)

For each loop, sketch magnitude and phase against log frequency from $0.01$ to $100$ rad/s. Label the corner frequencies, the magnitude slope on each segment (dB/decade), and the low- and high-frequency phase limits. Straight-line magnitude asymptotes and approximate phase curves are sufficient.

*Sketching hint.* A first-order pole contributes $-45^\circ$ at its corner. Draw its phase transition from one decade below the corner to one decade above it. A left-half-plane zero contributes the opposite phase.

**(a) [8 points]** $L_A(s)=2/(1+s)$. Start with the DC gain in dB. At $\omega=1$, mark the **actual** magnitude and phase as a dot on each sketch.

**(b) [8 points]** $L_B(s)=2/[s(1+s)]$. Start from your sketch in (a). What slope and phase does the extra factor $1/s$ contribute?

**(c) [8 points]** $L_C(s)=(1+s)/(1+s/10)$. Label the low- and high-frequency magnitude plateaus. Between the two corners, does $L_C$ give a sinusoidal input a phase lead or a phase lag?

**(d) [6 points]** Suppose $L_C$ describes a sensor, and a second sensor has $(1-s)/(1+s/10)$, with the same denominator but a right-half-plane zero. At $\omega=1$, compare the magnitudes and angles of $1+j$ and $1-j$. Would a magnitude measurement alone tell you which sensor you have? Explain in one sentence.

## 2. Read tracking errors from the low-frequency end (20 points)

These are the low-frequency magnitude **asymptotes** of three different loops. Each has a stable closed loop and a positive low-frequency gain coefficient. A unit step has $r(t)=1$, a unit ramp has $r(t)=t$, and a unit parabolic input has $r(t)=t^2/2$ for $t\geq0$.

![Low-frequency asymptotes on a log axis. From 0.01 to 0.1 rad/s, X goes from 20 to 20 dB, Y from 46 to 26 dB, and Z from 80 to 40 dB.](low-frequency-slopes.svg)

**(a) [9 points]** For each trace, read the slope and identify the system type. Use the magnitude at $0.1$ rad/s to find its finite, nonzero error constant ($K_p$, $K_v$, or $K_a$). Show one conversion from dB to linear magnitude.

**(b) [9 points]** For each trace, give the steady-state error to a unit step and to a unit ramp. Write “unbounded” if the error grows without limit.

**(c) [2 points]** For trace Z, what is the steady-state error to the unit parabolic input?

*Hint.* At low frequency, the linear magnitude approaches $K_p$, $K_v/\omega$, or $K_a/\omega^2$ for Types 0, 1, and 2, respectively.

## 3. Draw the Nyquist curves (25 points)

Use equal scales on the real and imaginary axes and mark the critical point $-1+0j$. Draw the positive-frequency branch first, reflect it across the real axis for negative frequencies, and add arrows for increasing $\omega$ from $-\infty$ to $+\infty$. Each loop below has a high-frequency limit of zero.

**(a) [7 points]** Return to $L_A(s)=2/(1+s)$. At $\omega=0,1,\infty$, its positive-frequency branch passes through $2$, $1-j$, and $0$. Sketch the circle through these points and its direction of travel. Does it encircle $-1$? Is the closed loop stable?

**(b) [8 points]** Now draw $L_U(s)=2/(s-1)$ on the same axes. Its positive-frequency branch passes through $-2$, $-1-j$, and $0$ at the same three frequencies. Count the open-loop right-half-plane poles $P$ and the net **clockwise** encirclements $N$ of $-1$ (a counterclockwise turn counts as $-1$). Use $Z=P+N$ to decide closed-loop stability.

**(c) [10 points]** On fresh axes, sketch $L_K(s)=K/(1+s)^3$ at $K=4$ using the landmarks below. What does your sketch say about closed-loop stability? Now imagine increasing $K$. At what gain does the curve first pass through $-1$, and at what frequency would you see a sustained oscillation at that boundary?

| $\omega$ (rad/s) | $0$ | $1/\sqrt{3}$ | $1$ | $\sqrt{3}$ | $\omega\to\infty$ |
|:---|:---:|:---:|:---:|:---:|:---:|
| $L_4(j\omega)$ | $4$ | $-j\,2.60$ | $-1-j$ | $-0.5$ | $0$ from the upper half-plane |

*Hint.* Multiplying $K$ by a positive factor multiplies both coordinates of every Nyquist point by that factor. Each point keeps its frequency label.

## 4. Read the margins and find the tracking bandwidth (25 points)

The Bode plot shows the same $L_4(s)=4/(1+s)^3$ you drew in Problem 3(c). Use the grid to estimate the two margins.

![Two Bode panels for L4. At 1.23 rad/s the magnitude is about 0 dB and the phase about −153 degrees. At 1.73 rad/s the phase is about −180 degrees and the magnitude about −6 dB.](margin-readings.svg)

**(a) [6 points]** At the **gain crossover** ($0$ dB), read the frequency and phase. How many more degrees of phase lag would bring the loop to $-180^\circ$ there?

**(b) [6 points]** At the **phase crossover** ($-180^\circ$), read the frequency and magnitude. Give the gain margin in dB and as a gain multiplier. Use it to check the boundary gain you found in Problem 3(c).

**(c) [7 points]** Find both margins for $L_A=2/(1+s)$ using your first Bode sketch. For a more precise gain crossover, solve $2/\sqrt{1+\omega^2}=1$ and read the phase there. Explain your gain-margin answer using the phase limits.

**(d) [6 points]** A robot joint has loop transfer function $L_A$. Its command-to-position response is $T=L_A/(1+L_A)$. Find $T(s)$ and its DC gain. At what frequency does $|T(j\omega)|$ fall to $|T(0)|/\sqrt{2}$? This is the **closed-loop tracking bandwidth**. For a sinusoidal command of amplitude $3^\circ$ at that frequency, what amplitude will the joint reach after transients decay?
