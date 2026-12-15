# ME404 extra credit

**ME404 · Fall 2026**  
**Due Thursday, December 17, 2026, at 11:59 PM Boston time (electronic submission).**  
**Grading** 200 points, worth up to two problem sets of homework credit.

**AI use.** No AI allowed to directly solve the problem. It may be used to provide hints or brainstorm approaches.

Each of the 20 independent problems is worth **10 points**. Show the calculation or physical argument behind each decision. Use seconds for time and rad/s for angular frequency unless other units are given.

## Control fundamentals, modeling, and signals

### 1. What changed on the spindle? (10 points)

A spindle obeys $J\dot\omega+b\omega=\tau$, where $\tau$ is the applied torque. Before a tool change, a constant $0.60~\mathrm{N\,m}$ holds the spindle at $3.0~\mathrm{rad/s}$. When the drive torque is cut, the speed falls to $1/e$ of its initial value in $2.0~\mathrm{s}$. After the tool change, the same torque holds the same speed, but the coast-down to $1/e$ takes $4.0~\mathrm{s}$.

**(a) [5 points]** Use the two tests to identify $b$ and $J$ before and after the change. Which physical parameter accounts for the slower coast-down?

**(b) [5 points]** The drive can apply a braking torque $\tau=-k\omega$ using a speed measurement. Choose $k$ so that the loaded spindle recovers its original coast-down pole. Give the units and explain why the commanded torque has this sign.

### 2. A displacement reading that rejects one vibration (10 points)

Two pickups on a flexible beam measure displacements $x_A$ and $x_B$ caused by the same force $f$. In calibrated SI units their transfer functions are

$$
\frac{X_A}{F}=\frac{s^2+16}{D(s)},\qquad
\frac{X_B}{F}=\frac{s^2+64}{D(s)},\qquad
D(s)=(s^2+2s+36)(s^2+4s+100).
$$

The instrument reports $y=(1-w)x_A+w x_B$, with $0\le w\le 1$. A motor produces a sinusoidal force of amplitude $1.0~\mathrm N$ at $6~\mathrm{rad/s}$, while the load of interest changes slowly.

**(a) [5 points]** Choose $w$ to put a zero of $Y/F$ at $s=j6$. Show why the two pickup signals can cancel at this frequency.

**(b) [5 points]** Find the static sensitivity $Y/F$ at $s=0$ with this setting. The instrument reads zero under the sinusoidal force alone after transients decay. Find the steady displacement amplitude, in mm, that an observer measuring $x_A$ directly would see, and compare it with what the static sensitivity of $x_A$ would predict for a $1.0~\mathrm N$ force. Use the poles of $D(s)$ to explain the difference and why rejecting this frequency matters.

### 3. Synchronize two pumps (10 points)

Two identical pumps feed one line, so their flow rates add. One pump delivers a periodic flow $q(t)$ with period $T=0.60~\mathrm{s}$, mean $\bar q>0$, and nonzero first and third harmonics. The second delivers $q(t-\Delta)$. A pipe support vibrates at the third harmonic.

**(a) [6 points]** Find the smallest positive time offset $\Delta$ that removes the third harmonic from the combined flow. Write the $n$th harmonic as $c_n e^{jn\omega_0t}$, where $\omega_0=2\pi/T$, and show what multiplier the second pump's delay contributes.

**(b) [4 points]** With that offset, what are the mean flow and the first-harmonic amplitude of the two pumps together, each expressed relative to one pump? Show how the same timing choice gives both results.

## Dynamic response and stability

### 4. Did the gripper exceed its force limit? (10 points)

A gripper's force display gives more weight to recent force. Its impulse response is $h(t)=0.60~\mathrm{s}^{-1}$ for $0\le t<1~\mathrm{s}$, $0.40~\mathrm{s}^{-1}$ for $1\le t<2~\mathrm{s}$, and zero elsewhere. During a test, actual force $f(t)$ was constant at $F_1$ from $t=0$ to $1~\mathrm{s}$ and at $F_2$ from $t=1$ to $2~\mathrm{s}$. It was zero before and after these intervals. The display recorded $1.2$, $4.4$, and $2.4~\mathrm N$ at $t=1,2,3~\mathrm{s}$, respectively.

**(a) [6 points]** Express the displayed force as the sum of two weighted integrals. Use the first two readings to reconstruct the two actual forces.

**(b) [4 points]** Use the third reading as an independent check. The part can withstand $5.0~\mathrm N$. Did the gripper exceed that limit, and for how long?

### 5. Identify the wiring from a test port (10 points)

A fixture contains two blocks, $F(s)=2/(s+2)$ and $G(s)=6/(s+3)$, in series inside a unity negative-feedback loop. Both possible wirings take $e=r-y$ as input and produce $y$ at the output. In wiring A, $e$ passes through $F$ first and then $G$. In wiring B, it passes through $G$ first and then $F$. In both wirings, a test signal $d$ is **added between the blocks**. Signals are normalized.

**(a) [4 points]** An engineer proposes identifying the wiring by applying a reference step with $d=0$. Derive $Y/R$ for each wiring and decide what that experiment can establish.

**(b) [6 points]** With $r=0$, a step of $0.60$ at the test port gives a final output of $0.40$. Derive $Y/D$ for each wiring, then use the observation to identify which block follows the test port.

### 6. When can the camera start exposing? (10 points)

A positioning stage moves from $0$ to $1~\mathrm{mm}$. Its position error after the command is

$$
e(t)=(1~\mathrm{mm})\big(2e^{-2t}-e^{-t}\big),\qquad t\ge0,
$$

with $t$ in seconds. Once the camera is triggered, the stage must stay within $0.01~\mathrm{mm}$ of its final position for all remaining time. The available trigger times are $0.70$, $3.0$, and $5.0~\mathrm{s}$.

**(a) [4 points]** Find the error at $0.70~\mathrm{s}$ and the largest excursion beyond the target after that instant. Explain what those two numbers imply about the first trigger.

**(b) [6 points]** Find the actual 1% settling time and choose the earliest acceptable trigger. You may use $z=e^{-t}$ to solve the band-crossing equation. Identify which crossing governs the decision.

### 7. Is it safe to interpolate between two settings? (10 points)

A controller blends two calibrated settings using a dial $0\le q\le1$. At each fixed setting the closed-loop characteristic polynomial is

$$
p_q(s)=s^3+(2+4q)s^2+(2+4q)s+1+32q.
$$

Production testing checked only $q=0$ and $q=1$. The proposed operating procedure allows the dial to be **held** at any intermediate value.

**(a) [6 points]** Use the Routh criterion to determine all dial settings for which the fixed closed loop is asymptotically stable. Include the status of the two production settings.

**(b) [4 points]** At $q=1/2$, determine how many poles have positive real part. Based on your results, decide whether to approve the proposed operating procedure.

## Feedback and PID

### 8. Can one controller meet both vibration limits? (10 points)

A positioning loop has unity negative feedback and loop transfer function $L$. An output disturbance $d$ adds directly to the physical position $y$. Sensor noise $n$ adds to the measurement, so the controller sees $r-y-n$. Two separate tests run at the **same frequency** with $r=0$. In one, $d$ has amplitude $1.0~\mathrm{mm}$. In the other, $n$ has amplitude $0.40~\mathrm{mm}$. Each test requires physical motion of at most $0.20~\mathrm{mm}$.

**(a) [5 points]** Express the two output amplitudes in terms of $S=1/(1+L)$ and $\mathcal T=L/(1+L)$. Use $S+\mathcal T=1$ and the triangle inequality to decide whether any stable controller can meet both requirements.

**(b) [5 points]** The sensor can be replaced. Keeping the disturbance size and both motion limits fixed, find the largest sensor-noise amplitude compatible with the requirements at this frequency. Exhibit a real value of $L(j\omega)$ that attains the bound.

### 9. Recover the settings of a PID drive (10 points)

A drive computes torque from $\tau=k_Pe+k_I I+k_D\dot e$, where $e$ is angular position error and $I$ is its accumulated time integral. Three independent bench tests logged the values below. The drive operated within its torque limits.

| Test | $e$ (rad) | $I$ (rad·s) | $\dot e$ (rad/s) | $\tau$ (N·m) |
|---|---:|---:|---:|---:|
| A | 0.10 | 0 | 0.40 | 0.60 |
| B | −0.10 | 0.50 | 0 | 0.60 |
| C | 0 | 0.25 | −0.40 | 0.30 |

**(a) [6 points]** Recover all three gains, with units. A maintenance record lists $k_D=0.05~\mathrm{N\,m\,s/rad}$. Decide whether that entry is consistent with the measurements.

**(b) [4 points]** At another instant, $e=0.10~\mathrm{rad}$ and $I=-0.20~\mathrm{rad\,s}$. What range of $\dot e$ keeps $|\tau|\le0.30~\mathrm{N\,m}$? Identify which terms use up the available torque and which cancel.

### 10. Will a slower scan reduce the accumulated lag? (10 points)

A scanner has stable unity negative feedback and a Type 1 loop. In a long constant-speed test, a $6.0~\mathrm{mm/s}$ command produces a steady position lag of $0.30~\mathrm{mm}$. A production scan starts from rest at position zero, moves $40~\mathrm{mm}$, then holds the final position until all transients decay. Its quality metric is the **signed** error area $A=\int_0^\infty (r-y)\,dt$.

**(a) [4 points]** Infer the velocity-error constant $K_v$ from the constant-speed test. For the finite move let $v=\dot r$. What is $V(0)$, the Laplace transform of command velocity evaluated at $s=0$?

**(b) [6 points]** Predict $A$ in $\mathrm{mm\,s}$. The operator proposes running the same move at half speed over twice the time to halve $A$. Decide whether that will work. Use $R(s)=V(s)/s$, $E=R/(1+L)$, and the low-frequency definition of $K_v$ to justify the decision.

### 11. Why does the actuator keep pushing? (10 points)

A PI drive commands torque $\tau_c=2e+x$, where $e$ is in radians, $x$ is the stored integral torque in $\mathrm{N\,m}$, and $\dot x=2e$ in $\mathrm{N\,m/s}$. The actuator clips $\tau_c$ to the interval $[-4,4]~\mathrm{N\,m}$. Just before $t=0$, the log shows $e=+1.0~\mathrm{rad}$, commanded torque $+9.0~\mathrm{N\,m}$, and delivered torque $+4.0~\mathrm{N\,m}$. At $t=0$ the test rig changes $e$ to $-0.50~\mathrm{rad}$ and holds it there.

**(a) [6 points]** Reconstruct $x(0)$ and the subsequent commanded torque. How long after the error reverses does the delivered torque first begin to fall below its upper limit?

**(b) [4 points]** A revised controller limits integrator windup before the reversal. Find the largest $x(0)$ for which the commanded torque at $t=0^+$, just after this same reversal, does not exceed the $4.0~\mathrm{N\,m}$ limit, so the delivered torque starts to fall immediately. Explain why logging delivered torque alone would conceal how much integral torque had accumulated.

## Root locus

### 12. Restore the missing labels on a root locus (10 points)

A saved positive-gain root locus belongs to

$$
1+K\frac{s+z}{s(s+2)(s+p)}=0,\qquad p>z>0.
$$

Two labels are illegible. The surviving construction shows that the two asymptotes intersect the real axis at $-3$. A test log also records a closed-loop pole at $-1$ when $K=3$.

**(a) [6 points]** Use the asymptote centroid and the recorded pole as independent constraints. Recover the missing pole location and zero location.

**(b) [4 points]** A second log entry claims that $s=-2.5$ was a pole at a positive gain. Use the real-axis locus rule to assess that entry, then check it by calculating the gain that point would require.

### 13. Set a gain with room for calibration error (10 points)

A clamp's characteristic equation is $1+k/[(s+1)(s+7)]=0$. To avoid an oscillatory mode, both closed-loop poles must be real. The slowest pole must also satisfy $\operatorname{Re}s\le-2$. A repeated real pole is acceptable. For a dial setting $k_0>0$ and a fractional calibration tolerance $\delta$, the actual gain can take any value in $[k_0(1-\delta),\,k_0(1+\delta)]$.

**(a) [5 points]** Determine the full interval of actual positive gains that meets both pole requirements. Identify the root-locus event that limits each end of the interval.

**(b) [5 points]** Choose $k_0$ to tolerate the largest possible fractional calibration error $\delta$. Report that error as a percentage and explain why another dial setting cannot tolerate more.

### 14. How fast can the third pole be? (10 points)

A unity-feedback stage has plant $G(s)=1/[s(s+3)]$. A lead compensator $D_c(s)=K(s+z)/(s+p)$ must retain a specified closed-loop pair at $-3\pm3j$. The amplifier limits the high-frequency controller gain to $24$, and the lead network must have $0<z<p$. The design team wants the third pole $-a$ as far left as possible.

**(a) [6 points]** Write the root-locus characteristic polynomial and match it to $(s+a)[(s+3)^2+9]$. Express $p$, $K$, and $z$ in terms of $a$.

**(b) [4 points]** Find the fastest achievable third pole and the corresponding compensator. Verify the pole-zero ordering and decide whether the team could specify a third pole at $-6$ using this amplifier.

### 15. Choose a leak for a PI controller (10 points)

A belt-tension controller uses $u=2(e+x)$ with $\dot x=4e-\lambda x$, where $\lambda$ has units $\mathrm{s}^{-1}$. The plant is $G(s)=1/(s+1)$ in unity negative feedback. During a maintenance pause the error input is held at zero. The stored value $|x|$ must fall to at most 10% of its initial value within $8~\mathrm{s}$. During normal operation the final error to a unit step must be at most $0.04$. The available leak rates are $0.25$, $1/3$, and $0.50~\mathrm{s}^{-1}$.

**(a) [4 points]** Derive $D_c(s)=U/E$. Locate its pole and zero and explain how they change the starting point and finite endpoint that the controller contributes to the root locus in the controller's overall gain (nominally $2$), compared with ideal PI ($\lambda=0$).

**(b) [6 points]** Check closed-loop stability for the available rates. Use the pause and tracking requirements to choose a leak rate and show which requirement eliminates each alternative.

## Frequency response

### 16. Which component changed on the test stand? (10 points)

A vibration mount obeys $m\ddot x+c\dot x+kx=f$. The build sheet lists $m=5.0~\mathrm{kg}$, $c=80~\mathrm{N\,s/m}$, and $k=2000~\mathrm{N/m}$. A static force test gives $0.50~\mathrm{mm/N}$ of displacement. In a sinusoidal sweep the displacement lags the force by exactly $90^\circ$ at $20~\mathrm{rad/s}$, where the displacement-to-force amplitude ratio is $1.25~\mathrm{mm/N}$.

**(a) [6 points]** Starting with $X(j\omega)/F(j\omega)$, use the static reading and the phase reading to identify $k$ and $m$. Explain why $90^\circ$ singles out a frequency for this model.

**(b) [4 points]** Use the measured amplitude at that frequency to identify $c$. Which component would you inspect first, and what amplitude ratio would you expect there if the build-sheet values were restored?

### 17. How many filter sections should be installed? (10 points)

A force readout can cascade identical buffered filter sections, each with $F(s)=1/(1+s/20)$. Their transfer functions multiply. The signal at $4~\mathrm{rad/s}$ may lose at most $0.65~\mathrm{dB}$, while interference at $40~\mathrm{rad/s}$ must be attenuated by at least $19~\mathrm{dB}$. Both limits are relative to the unfiltered input.

**(a) [6 points]** Use exact Bode magnitudes to find all integer section counts that meet both requirements. Show the loss in dB contributed by one section at each frequency.

**(b) [4 points]** Find the smallest section count you would select using straight-line magnitude asymptotes. Would that design pass both actual limits? Explain why the approximation changes the decision here.

### 18. Set an acceleration limit from tracking measurements (10 points)

A positioning table has stable unity negative feedback. Its test equipment measures the complex **closed-loop** ratio $\mathcal T(j\omega)=Y/R$. Low-frequency measurements establish the limit

$$
\lim_{\omega\to0}\frac{\mathcal T(j\omega)-1}{\omega^2}=+0.040~\mathrm{s}^2.
$$

The loop is real and rational. The allowable steady lag during a sustained constant-acceleration command is $0.20~\mathrm{mm}$.

**(a) [5 points]** Recover the leading low-frequency term of $L(j\omega)$ from the measurements. Infer the system type and the acceleration-error constant $K_a=\lim_{s\to0}s^2L(s)$. Account for the sign change between $(j\omega)^2$ and $\omega^2$.

**(b) [5 points]** For $r(t)=at^2/2$ starting from rest, find the largest allowed $|a|$ in $\mathrm{mm/s^2}$. For positive $a$, explain why the table eventually trails the command even though its low-frequency sinusoidal output amplitude slightly exceeds the input amplitude.

### 19. Will loss of stability look like drift or vibration? (10 points)

A balancing fixture has unity negative feedback with $L(s)=K/[(s-1)(s+2)(s+3)]$, $K>0$. A test establishes that the closed loop is stable at $K=8$. The operator can slowly change the gain in either direction. Analyze the loop at each fixed gain.

**(a) [6 points]** Find every $K>0$ and $\omega\ge0$ for which $L(j\omega)=-1$. Include the zero-frequency endpoint of the Nyquist curve. Use the known stable test to identify the interval around $K=8$ over which the loop remains stable.

**(b) [4 points]** At $K=8$, determine the required net encirclements of $-1$, giving their direction. A small initial displacement excites the critical mode at each boundary. Which boundary permits a persistent offset, and which produces a sustained vibration? Give the vibration period.

### 20. Which controller can tolerate the camera delay? (10 points)

Two positioning controllers are candidates for a camera-based feedback loop. Both closed loops are stable without the camera delay. A has a phase margin of $60^\circ$ at a gain crossover of $20~\mathrm{rad/s}$. B has a phase margin of $40^\circ$ at $10~\mathrm{rad/s}$. Each loop has one gain crossover. The camera adds a pure delay of anywhere from $0$ to $50~\mathrm{ms}$. At least $10^\circ$ of phase margin must remain.

**(a) [5 points]** Starting with the delay factor $e^{-s\tau}$, derive the largest delay each controller can accept while retaining the required margin. Explain what the delay does to crossover frequency and keep track of radians and degrees.

**(b) [5 points]** Select a controller for the full camera-delay range. Report the remaining margin of each candidate at $50~\mathrm{ms}$ and explain why ranking them by their original phase margins would give the wrong recommendation.
