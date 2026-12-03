"""Build Markdown, plots, landscape worksheets, matching answers, and projection pages.

Run from the repository root with .venv/bin/python and MPLCONFIGDIR=/private/tmp/me404-mpl.
Requires NumPy, SymPy, Matplotlib, Pandoc, and XeLaTeX; uses no network.
"""
from pathlib import Path
from itertools import permutations
import os
import subprocess
import tempfile
os.environ.setdefault("MPLCONFIGDIR", "/private/tmp/me404-mpl")
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
import sympy as sp

HERE=Path(__file__).resolve().parent
ACTIVITY=HERE.parent
PUBLIC=ACTIVITY/"root-locus-five-rules-figures"
PRIVATE=HERE/"figures"
STEM="root-locus-five-rules"
s,K=sp.symbols("s K",real=True)
BLANK=r"$\underline{\qquad}$"
WIDE=r"$\underline{\hspace{1.4in}}$"
STOP="**Stop here. Review the answer with the class and correct your work before continuing.**"
TIMES=[[2,2,2,2,2],[2,2,2,2,3],[2,2,2,3,2],[2,2,2,2,3],[2,2,2,3,3],[2,2,2,3,2]]
GAIN_TIME=3
MODELS=[
 dict(title="One moving pole",A=s+1,B=sp.Integer(1),formula=r"\frac1{s+1}",
      poles=[-1],zeros=[],tests=[-2,0],bounds=[-1],intervals=[r"(-\infty,-1)",r"(-1,\infty)"],
      directions=[(-1,180)],limits=(-5,1,-2,2),gain=r"-(s+1)",derivative="-1",
      task="The derivative is always $-1$. Can it equal zero? Record whether there is a real-axis meeting.",
      conclusion="The derivative never vanishes. There is no meeting: only one pole moves, from $-1$ toward negative infinity.",
      events=[],sample=[0,1,2,3]),
 dict(title="Two poles meet",A=s*(s+2),B=sp.Integer(1),formula=r"\frac1{s(s+2)}",
      poles=[0,-2],zeros=[],tests=[-3,-1,1],bounds=[-2,0],
      intervals=[r"(-\infty,-2)",r"(-2,0)",r"(0,\infty)"],directions=[(-2,0),(0,180)],
      limits=(-4,2,-3,3),gain="-s(s+2)",derivative="-2s-2",
      task=r"Solve $-2s-2=0$. Candidate $s=$ "+BLANK+r". Check Rule 2, then evaluate $K=-s(s+2)=$ "+BLANK+
      ". Draw two real branches moving toward the meeting. After it, draw one branch upward and one downward. Circle **breakaway / break-in**.",
      conclusion="At $s=-1$, the point is in $(-2,0)$ and $K=1>0$. This is a breakaway: horizontal arrivals and vertical departures. At $K=1$, $P=(s+1)^2$.",
      events=[(-1,1)],sample=[0,.5,.75,1,2,5]),
 dict(title="A finite zero is an endpoint",A=(s+1)*(s+3),B=s+2,formula=r"\frac{s+2}{(s+1)(s+3)}",
      poles=[-1,-3],zeros=[-2],tests=[-4,-2.5,-1.5,0],bounds=[-3,-2,-1],
      intervals=[r"(-\infty,-3)",r"(-3,-2)",r"(-2,-1)",r"(-1,\infty)"],
      directions=[(-3,180),(-1,180)],limits=(-6,1,-2,2),
      gain=r"-\frac{(s+1)(s+3)}{s+2}",derivative=r"-\frac{(s+2)^2+1}{(s+2)^2}",
      task=r"A square is nonnegative. Can $(s+2)^2+1=0$ for real $s$? "+BLANK+
      r". Exclude $s=-2$, where $K(s)$ is undefined.",
      conclusion="The numerator $(s+2)^2+1$ is strictly positive on the real axis. There is no real-axis meeting. One branch goes from $-1$ toward the zero at $-2$; the other goes from $-3$ to negative infinity.",
      events=[],sample=[0,1,1.5,3,10]),
 dict(title="Three poles and a candidate check",A=s*(s+2)*(s+4),B=sp.Integer(1),formula=r"\frac1{s(s+2)(s+4)}",
      poles=[0,-2,-4],zeros=[],tests=[-5,-3,-1,1],bounds=[-4,-2,0],
      intervals=[r"(-\infty,-4)",r"(-4,-2)",r"(-2,0)",r"(0,\infty)"],
      directions=[(-4,180),(-2,0),(0,180)],limits=(-7,2,-4,4),
      gain="-s(s+2)(s+4)",derivative="-3s^2-12s-8",
      task="Use the supplied candidates and gains below. Check each point against Rule 2 and $K>0$; decide **keep / reject**. At the retained point, draw horizontal arrivals and vertical departures.",
      conclusion=r"Keep $s=-0.8453$, in $(-2,0)$ with $K\approx3.0792>0$: a breakaway. Reject $s=-3.1547$, in the forbidden interval $(-4,-2)$ with negative gain.",
      events=[(-2+2*np.sqrt(3)/3,16*np.sqrt(3)/9)],sample=[0,1,21/8,16*np.sqrt(3)/9,10,15]),
 dict(title="Two branches start at the same pole",A=s**2,B=s+1,formula=r"\frac{s+1}{s^2}",
      poles=[0,0],zeros=[-1],tests=[-2,-.5,1],bounds=[-1,0],
      intervals=[r"(-\infty,-1)",r"(-1,0)",r"(0,\infty)"],directions=[(0,90),(0,270)],
      limits=(-4,2,-3,3),gain=r"-\frac{s^2}{s+1}",derivative=r"-\frac{s(s+2)}{(s+1)^2}",
      task="The numerator gives candidates $s=0,-2$. Evaluate their gains in the table; distinguish a start from a positive-gain meeting. Mark the retained point and draw vertical arrivals and horizontal departures. Circle **breakaway / break-in**.",
      conclusion="The point $s=0$ gives $K=0$, the repeated start, not a positive-gain meeting. At $s=-2$, $K=4$ and $P=(s+2)^2$: a break-in. One branch then moves toward $-1$, the other toward negative infinity.",
      events=[(-2,4)],sample=[0,.5,1,2,4,4.5,8]),
 dict(title="A complex starting pair",A=s*((s+2)**2+4),B=sp.Integer(1),formula=r"\frac1{s[(s+2)^2+4]}",
      poles=[0,-2+2j,-2-2j],zeros=[],tests=[-1,1],bounds=[0],intervals=[r"(-\infty,0)",r"(0,\infty)"],
      directions=[(0,180),(-2+2j,-45),(-2-2j,45)],limits=(-6,2,-4,4),
      gain=r"-s[(s+2)^2+4]",derivative=r"-\left[3\left(s+\frac43\right)^2+\frac83\right]",
      task="For real $s$, the supplied bracket is strictly positive. Can the derivative equal zero? "+BLANK+
      ".",
      conclusion="The derivative is strictly negative for real $s$: no real-axis meeting. The real branch runs left from the origin. The upper complex branch initially moves down-right, and the lower branch initially moves up-right.",
      events=[],sample=[0,1,5,8,10,30]),
]
CHOICES=[
    [-2,-3],
    [-sp.Rational(1,2),-sp.Rational(3,2),-1+sp.I],
    [-sp.Rational(3,2),-4],
    [-sp.Rational(1,2),-5],
    [-3,-sp.Rational(3,2),-1+sp.I],
    [-1,-2,-1+sp.sqrt(3)*sp.I],
]
for model,points in zip(MODELS,CHOICES):
    model["choices"]=list(map(sp.sympify,points))
GAIN_NAME="Choose a point and find its gain"
RETRIEVAL_MODEL=dict(A=s*(s+4),B=sp.Integer(1),poles=[0,-4],zeros=[],
    limits=(-6,2,-3,3),bounds=[-4,0],tests=[-5,-2,1],
    directions=[(-4,0),(0,180)],events=[(-2,4)])

def math(value):
    return "$"+str(value)+"$"

def label(value):
    z=complex(value)
    return f"{z.real:g}" if not z.imag else f"{z.real:g}{'+' if z.imag>0 else '-'}{abs(z.imag):g}j"

def tex(value):
    return sp.latex(sp.nsimplify(value),imaginary_unit="j")

def table(headers,rows):
    return "| "+" | ".join(headers)+" |\n|"+"---|"*len(headers)+"\n"+"\n".join(
        "| "+" | ".join(map(str,row))+" |" for row in rows)

def counts(model,t):
    return (sum(complex(v).imag==0 and complex(v).real>t for v in model["poles"]),
            sum(v>t for v in model["zeros"]))

def axis_table(model,answered=False):
    rows=[]
    for interval,t in zip(model["intervals"],model["tests"]):
        p,z=counts(model,t)
        tail=[p,z,p+z,"Odd" if (p+z)%2 else "Even","Yes" if (p+z)%2 else "No"] if answered else ["___"]*5
        rows.append([math(interval),math(f"{t:g}")]+tail)
    return table(["Interval","Test $s$","Poles right","Zeros right","Total","Odd/even","On?"],rows)

def direction_table(model,answered=False):
    rows=[]
    for p,angle in model["directions"]:
        if complex(p).imag or model is MODELS[4]:
            continue
        rows.append([math(label(p)),("Left" if angle==180 else "Right") if answered else "___",
                     math(str(angle)+r"^\circ") if answered else "___"])
    return table(["Starting pole","Left or right?","Angle"],rows)

def choice_result(model,point):
    gain=sp.simplify((-model["A"]/model["B"]).subs(s,point))
    polynomial=sp.expand(model["A"]+gain*model["B"])
    roots=sp.roots(polynomial,s)
    poles=[root for root,multiplicity in roots.items() for _ in range(multiplicity)]
    return gain,polynomial,poles

def pole_set(poles,numeric=False):
    """Combine conjugates for a readable complete pole set."""
    parts=[]
    for p in sorted(poles,key=lambda v:(float(sp.re(v)),float(sp.im(v)))):
        real,imag=sp.simplify(sp.re(p)),sp.simplify(sp.im(p))
        if imag==0:
            parts.append(f"{float(real):.5g}" if numeric else sp.latex(real))
        elif float(imag)>0:
            rp=f"{float(real):.5g}" if numeric else sp.latex(real)
            ip=f"{float(imag):.5g}" if numeric else sp.latex(imag)
            parts.append(rp+r"\pm j\,"+ip)
    return r"\left\{"+r",\quad ".join(parts)+r"\right\}"

def magnitude_table(model,point=None):
    rows=[]
    for kind,locations in [("Pole",model["poles"]),("Zero",model["zeros"])]:
        for i,p in enumerate(locations,1):
            p=sp.nsimplify(p)
            distance=sp.sqrtdenest(sp.simplify(abs(point-p))) if point is not None else None
            rows.append([f"{kind} {i}",math(tex(p)),math(sp.latex(distance)) if point is not None else "________________"])
    return table(["Landmark","Location","Distance to your chosen point"],rows)

def step6(model):
    real_points=[p for p in model["choices"] if p.is_real]
    options=", ".join(math(sp.latex(p)) for p in real_points)
    nonreal=[p for p in model["choices"] if not p.is_real]
    if nonreal:
        options+="; optional complex choice "+math(tex(nonreal[0]))
    hint=""
    if model is MODELS[1]:
        hint=r"""**Complex-choice check (supplied):** at $-1+j$, pole angles are $135^\circ,45^\circ$, so the loop angle is $-180^\circ$. Both pole distances are $\sqrt2$."""
    elif model is MODELS[4]:
        hint=r"""**Complex-choice check (supplied):** at $-1+j$, pole angles are $135^\circ,135^\circ$ and the zero angle is $90^\circ$. The loop angle is $-180^\circ$. Pole distances: $\sqrt2,\sqrt2$; zero distance: $1$."""
    elif model is MODELS[5]:
        hint=r"""**Complex-choice check (supplied):** at $-1+j\sqrt3$, pole angles are $120^\circ,-15^\circ,75^\circ$, giving loop angle $-180^\circ$. Pole distances, in table order: $2,\sqrt6-\sqrt2,\sqrt6+\sqrt2$."""
    result=rf"""The **magnitude condition** labels a valid locus point with its gain. Write $L_0=B/A$, with numerator $B$ and denominator $A$. For these models:

$$K=\frac1{{|L_0(s_d)|}}=\frac{{|A(s_d)|}}{{|B(s_d)|}}
=\frac{{\text{{product of pole distances}}}}{{\text{{product of zero distances}}}}.$$

1. **Choose one supplied point** $s_d$ from {options}. Use a real choice for the core interval. Record $s_d=$ {WIDE}.
2. **Confirm membership first.** For a real point, record its accepted Rule 2 interval: {WIDE}. For a complex point, use the supplied check below or check that zero angles minus pole angles is an odd multiple of $180^\circ$. Dashed asymptotes are guides, not exact branches.
3. **Find distances.** If $s_d=x+jy$ and a landmark is $a+jb$, its distance is $\sqrt{{(x-a)^2+(y-b)^2}}$. Fill the table, counting repeated poles separately.

{magnitude_table(model)}

4. **Calculate the gain.** Multiply pole distances and divide by zero distances. With no finite zeros, the denominator product is $1$. $K=$ {WIDE}.
5. **Check and label.** For a real choice, evaluate the signed $K(s)$ from Rule 5; it must match and be real and positive. A magnitude alone gives a positive number even for an off-locus point. Mark $s_d$ and label $(s_d,K)$ on your plot.
6. **During the instructor/MATLAB check**, record **all** closed-loop poles at your gain below. Mark them with the same gain label. Your selected point is one pole in that full set.

$$\text{{All poles: }}\underline{{\hspace{{4in}}}}.$$"""
    if model is MODELS[1]:
        result+="\n\n"+MAGNITUDE_DECISION
    elif model is MODELS[4]:
        result+="\n\n"+PD_REVIEW
    if hint:
        result+="\n\n"+hint.replace("Complex-choice check (supplied)","Complex extension after review")
    result+="\n\n**Extension after review:** choose your own confirmed locus point away from poles and zeros, and find its gain."
    return result

def gain_answer(model):
    sections=[r"""From $KL_0(s_d)=-1$, $K|L_0(s_d)|=1$. Multiply pole distances and divide by zero distances; first confirm phase or Rule 2.

Use the supplied real choices during the core interval. Complex or student-chosen points are extensions after review. Mark every root of $A+KB$ at the selected gain."""]
    for point in model["choices"]:
        gain,poly,poles=choice_result(model,point)
        pd=[sp.sqrtdenest(sp.simplify(abs(point-sp.nsimplify(p)))) for p in model["poles"]]
        zd=[sp.sqrtdenest(sp.simplify(abs(point-sp.nsimplify(z)))) for z in model["zeros"]]
        numerator=r"\cdot".join(r"\left("+sp.latex(d)+r"\right)" for d in pd)
        denominator=r"\cdot".join(r"\left("+sp.latex(d)+r"\right)" for d in zd) or "1"
        sections.append(rf"""**Choice $s_d={tex(point)}$.** The signed check $-A(s_d)/B(s_d)={sp.latex(gain)}>0$ confirms phase and gain. The distance product and full pole set give

$$\begin{{aligned}}
K&=\frac{{{numerator}}}{{{denominator}}}={sp.latex(gain)},\\
P(s)&={sp.latex(sp.factor(poly))},\\
\text{{All poles: }}&{pole_set(poles)}.
\end{{aligned}}$$
""")
        if any(not (sp.re(p).is_Rational and sp.im(p).is_Rational) for p in poles):
            sections[-1]+="\nNumerically, the full pole set is "+math(pole_set(poles,True))+"."
    sections.append("One gain fixes the full root set. Different points can correspond to the same gain; several supplied choices deliberately show this.")
    return "\n\n".join(sections)

def rule1(model):
    extra=""
    if model is MODELS[4]:
        extra="The factor $s^2=s\\cdot s$ gives two poles at the same location. Write both in your list; annotate the cross with multiplicity 2.\n\n"
    if model is MODELS[5]:
        extra=r"For the quadratic factor, $(s+2)^2=-4$, so $s+2=\pm2j$. Use this supplied step to find the two complex poles."+"\n\n"
    return "**Rule:** $n$ branches start at the $n$ poles. Of these, $m$ end at finite zeros and $n-m$ go to infinity.\n\n"+extra+f"""1. Set each denominator factor equal to zero. Pole list, including repeats: {WIDE}.
2. Set each numerator factor equal to zero. Zero list: {WIDE}. A constant numerator has no finite zeros.
3. Count $n=$ {BLANK} poles and $m=$ {BLANK} zeros.
4. On the sketch, mark crosses at the poles and circles at the zeros. Label the crosses **starts at $K=0$**.
5. Branches: {BLANK}. Finite endpoints: {BLANK}. Endpoints at infinity, $n-m$: {BLANK}.

Remember: $m=0$ means no finite zeros, not a zero at the origin."""

def rule2(model):
    return """1. Put a finger on each test point. Look **to its right**.
2. Count real poles and real zeros there, add the counts, and decide odd or even. Count repeated locations with multiplicity; exclude poles off the real axis.
3. Odd means **on**; even means **off**. Shade only the accepted intervals on your sketch.

"""+axis_table(model)

def rule3(model):
    N=len(model["poles"])-len(model["zeros"])
    extra=r"Use the supplied complex-pole sum: $0+(-2+2j)+(-2-2j)=-4$."+"\n\n" if model is MODELS[5] else ""
    result=extra+rf"""1. Fill in $N=n-m=$ {BLANK}, $\sum p_i=$ {BLANK}, and $\sum z_i=$ {BLANK}. An empty zero list contributes zero to the sum.
2. Calculate the centroid:

$$\sigma_a=\frac{{\sum p_i-\sum z_i}}{{N}}=\underline{{\qquad}}.$$

3. Use $\ell={','.join(map(str,range(N)))}$ in the supplied formula. Angle list: {WIDE}.

$$\theta_\ell=\frac{{180^\circ+360^\circ\ell}}{{N}}.$$

4. Mark the centroid and draw dashed rays at these angles. Label them **large-$K$ guides**. Measure counterclockwise from the positive real axis.

The centroid is a guide location. It need not be on the locus."""
    if model is MODELS[4]:
        result+="\n\n"+r"**Before reveal:** does centroid $+1$ imply a pole there for some $K>0$? Rule 2 reason: $\underline{\hspace{1in}}$."
    return result

def rule4(model):
    if model is MODELS[4]:
        return r"""A **departure angle** is the initial direction away from a pole as $K$ increases from zero. At a pole $p$ of multiplicity $q$:

$$\phi_\ell=\frac{180^\circ+\Theta_z-\Theta_p+360^\circ\ell}{q},
\qquad \ell=0,\ldots,q-1.$$

$\Theta_z$ sums vector angles **from zeros to $p$**; $\Theta_p$ sums angles **from other poles to $p$**, excluding all $q$ copies of $p$. The departure angle is counted $q$ times, hence division by $q$.

1. Here $p=0$, $q=2$: use $\ell=0,1$ for the two branches.
2. The vector from the zero $-1$ to the double pole at $s=0$ points right: $\Theta_z=0^\circ$. Exclude both origin poles; no other poles remain: $\Theta_p=0^\circ$.
3. Calculate $\phi_0=180^\circ/2=\underline{\qquad}$ and $\phi_1=(180^\circ+360^\circ)/2=\underline{\qquad}$.
4. Measure counterclockwise from the positive real axis; draw one short arrow per angle. These are initial tangents; the branches can curve."""
    if model is MODELS[5]:
        return r"""Use the same departure-angle formula as in Problem 5:

$$\phi_\ell=\frac{180^\circ+\Theta_z-\Theta_p+360^\circ\ell}{q}.$$

Sum vector angles **from zeros to $p$** in $\Theta_z$ and **from other poles to $p$** in $\Theta_p$; exclude the pole being examined.

1. At the real pole $0$, use Rule 2 to draw the allowed initial arrow.
2. At $p=-2+2j$, use $q=1$ and $\ell=0$: this pole occurs once. Its conjugate is at a different location, not a repeated copy.
3. There are no finite zeros, so $\Theta_z=0^\circ$. The supplied vectors from the other poles to $p$ have angles $90^\circ$ and $135^\circ$: $\Theta_p=90^\circ+135^\circ=\underline{\qquad}$.
4. Substitute: $\phi_0=[180^\circ+0^\circ-(90^\circ+135^\circ)]/1=\underline{\qquad}$.
5. Circle **up-left / up-right / down-left / down-right**; draw the upper arrow. Negative angles are clockwise from the positive real axis.
6. Reflect the arrow for the lower pole. Lower departure angle: $\underline{\qquad}$.

![Supplied vectors and angles at the upper pole.](root-locus-five-rules-figures/complex-vectors.svg)"""
    result="""1. At each simple real pole, use your **corrected Rule 2 table** to identify the allowed neighboring interval.
2. Fill in the direction and draw a short arrow into that interval. Left is $180^\\circ$; right is $0^\\circ$.

"""+direction_table(model)
    if model is MODELS[2]:
        result+=r"""

**Arrival at the simple zero $z=-2$.** Measure $\psi$ **from the zero to nearby branch points** as $K$ grows large:

$$\psi=180^\circ+\Theta_p-\Theta_{z,\mathrm{other}}.$$

Sum pole-to-$z$ angles in $\Theta_p$ and other-zero-to-$z$ angles in $\Theta_{z,\mathrm{other}}$.

3. The pole-to-zero vectors $-1\to-2$ and $-3\to-2$ have angles $180^\circ$ and $0^\circ$. No other zeros remain: $\Theta_p=180^\circ+0^\circ$, $\Theta_{z,\mathrm{other}}=0^\circ$.
4. Calculate $\psi=180^\circ+(180^\circ+0^\circ)-0^\circ=\underline{\qquad}$. Subtract $360^\circ$: $\psi=\underline{\qquad}$.
5. Nearby branch points are **left / right** of the zero. The increasing-$K$ arrow points **left / right** toward the zero. Label $\psi$ and draw the motion arrow."""
    return result

def rule5(model):
    result=rf"""**Rule:** Solve $dK/ds=0$. For the **real-axis meetings here**, keep real candidates on accepted Rule 2 intervals with $K>0$; check $P=A+KB=0$. A **breakaway** leaves the real axis; a **break-in** returns to it.

Use the supplied gain and derivative:

$$K(s)={model['gain']},\qquad \frac{{dK}}{{ds}}={model['derivative']}.$$

{model['task']}
"""
    if model is MODELS[3]:
        result+="\n"+table(["Candidate $s$","Gain $K$ (supplied)","On a Rule 2 interval?","Keep/reject"],
                          [["$-0.8453$","$+3.0792$","___","___"],["$-3.1547$","$-3.0792$","___","___"]])
    if model is MODELS[4]:
        result+="\n"+table(["Candidate $s$","Gain $K$","Start or positive-gain meeting?"],
                          [["$0$","___","___"],["$-2$","___","___"]])
    if model is not MODELS[4]:
        result+="\n\n**Record:** positive-gain meeting location and gain, or **none**: "+BLANK+"."
    result+="\n\nDuring review, complete the sketch and increasing-$K$ arrows. After Step 6, compare with the instructor's MATLAB plot."
    return result

RULE_NAMES=["Mark starts and count endpoints","Test the real-axis intervals","Draw the far-away guides",
            "Draw departure and arrival directions","Check whether roots meet"]
RULE_FUNCS=[rule1,rule2,rule3,rule4,rule5]

SNAPSHOT_TABLE=table(["Gain $K$","Both roots to mark together"],[
    ["$0$","$0,-2$"],[r"$3/4$",r"$-1/2,-3/2$"],
    ["$1$",r"$-1,-1$ (double root)"],["$2$",r"$-1+j,-1-j$"]])
SNAPSHOT_REVIEW=r"""**Review together: one gain selects both poles.** Use the supplied formula $s=-1\pm\sqrt{1-K}$. Mark each pair on the large review plot with one shared gain label or color.

"""+SNAPSHOT_TABLE+r"""

At $K=3/4$, can one pole be $-1/2$ while the other is $-1+j$? Explain: """+WIDE+r""". At $K=1$, label the single plotted location **double root**: two roots still count."""
SNAPSHOT_ANSWER=r"""### Review: simultaneous pole snapshots

The feedback equation gives $P=s(s+2)+K=s^2+2s+K=0$. Completing the square gives $(s+1)^2=1-K$, hence $s=-1\pm\sqrt{1-K}$.

"""+SNAPSHOT_TABLE+r"""

Use one shared gain label or color for both roots in each row. **The mixed pair is impossible:** $-1/2$ belongs to $K=3/4$, while $-1+j$ belongs to $K=2$. At $K=1$, two roots occupy one location; label it double root. For $K>1$, $1-K<0$, so the pair leaves the real axis.

Ask for the mixed-pair decision before revealing its explanation. This review adapts Nise, 7th edition, §8.2, Table 8.1 and Figure 8.5, to the existing plant.

![Four simultaneous pole snapshots for Problem 2.](root-locus-five-rules-answers-assets/figures/problem-2-snapshots.svg)
"""

MAGNITUDE_DECISION=r"""**Decide before the answer is shown:** a student selects $s=+1$, multiplies the pole distances $1\cdot3$, and claims it is a closed-loop pole at $K=3$. Is the claim correct? Explain using Rule 2, the signed gain, or $P(1)$: """+WIDE+"."
MAGNITUDE_ANSWER=r"""**Magnitude-only decision: no.** Any one explanation suffices. Rule 2 gives zero poles or zeros to the right of $+1$, so it is off the positive-gain locus. The signed gain is $K(1)=-1(1+2)=-3$. At the claimed positive gain $K=3$, $P(1)=1+2+3=6\ne0$. Magnitude alone does not establish locus membership."""

RETRIEVAL=r"""## Start meeting 2: try a familiar pattern (3 minutes)

Work individually before reopening the worked examples.

$$L_0(s)=\frac1{s(s+4)},\qquad K\geq0.$$

Without worked tables, mark the starts, accepted real-axis interval, and increasing-gain arrows. Use the supplied derivative $dK/ds=-2s-4$ to find the real-axis meeting and its gain. Label it breakaway or break-in.

![Blank axes for the meeting 2 retrieval check.](root-locus-five-rules-figures/retrieval-blank.svg)

Meeting location and gain: """+WIDE+r""". Explanation of your arrows: """+WIDE+r""".

If time permits, add the centroid and asymptotes.

**Stop. Review immediately with the class, then correct one part of your attempt and explain the correction.**
"""
RETRIEVAL_ANSWER=r"""## Start meeting 2: retrieval answer

The starts are $0,-4$; only $(-4,0)$ passes Rule 2. Both real branches move inward. With $A=s(s+4)$ and $B=1$,

$$K(s)=-s(s+4),\qquad -2s-4=0\ \Longrightarrow\ s=-2,\qquad K=4.$$

At the event $P=s^2+4s+4=(s+2)^2$: a breakaway. Setting $s=-2+\delta$, $K=4+\varepsilon$ gives $\delta^2+\varepsilon=0$, so the roots leave vertically as gain increases. Optional: $\sigma_a=-2$ and angles $90^\circ,270^\circ$.

Ask one student which rule supplied their first step before revealing the answer. Review immediately; distinguish a sign error from difficulty initiating the construction.

![Retrieval construction and double root at gain 4.](root-locus-five-rules-answers-assets/figures/retrieval-answer.svg)
"""
PD_REVIEW=r"""**Discuss during review: return to gain design.** Problem 5 is the PD loop from the next activity. At the same gain $K=2$:

"""+table(["Control of $1/s^2$","Closed-loop poles at $K=2$"],[
    ["Proportional: $L_0=1/s^2$",r"$\pm j\sqrt2$"],
    ["PD: $L_0=(s+1)/s^2$",r"$-1\pm j$"]])+r"""

Which system's free oscillations decay? Which pole coordinate explains this? """+WIDE+"."
PD_ANSWER=r"""### Return to gain design: proportional versus PD

At $K=2$, proportional control gives $P_{\rm P}=s^2+2$, so $s=\pm j\sqrt2$. The PD loop gives $P_{\rm PD}=s^2+2s+2=(s+1)^2+1$, so $s=-1\pm j$.

A mode at $s=\sigma\pm j\omega$ has the real form $e^{\sigma t}(c_1\cos\omega t+c_2\sin\omega t)$. Thus the proportional case has undamped free oscillations ($\sigma=0$); the PD case has decaying free oscillations ($\sigma=-1$). It is the negative real part that supplies decay.

Use this short comparison before resuming the older activity's damping-ratio or overshoot design. Ask students for the coordinate before revealing the explanation.

![Proportional and PD pole sets at the same gain 2.](root-locus-five-rules-answers-assets/figures/pd-comparison.svg)
"""

INTRO=r"""# Root Locus, One Rule at a Time

**ME404 individual activity | about 145 minutes over two meetings**

## 1. Prepare and read what you will deliver

Use a stylus or pencil, a calculator, and the landscape PDF. Work **individually at each checkpoint**, review the class answer, and correct your work. After five construction rules, **Step 6** finds a gain for one chosen point. The instructor uses MATLAB to check all poles at that gain.

Keep your annotated PDF, including all six problems, the meeting 2 retrieval attempt, and three exit responses. Include your selected pole-gain pairs and full pole sets. Put your name on your work.

Download the [landscape worksheets for tablet handwriting](root-locus-five-rules.pdf). Each step has prompts on the left and a plot on the right. The plot includes the preceding construction steps' answers; add only the current step. Stop for class review before advancing. Each problem ends with a worked review of the real point choices and complete pole sets. Optional complex-point exercises are at the back. The prompts below also serve as a text reference.

## 2. Watch the opening example

> A root locus shows all the closed-loop pole locations as gain $K$ varies. For one fixed value of $K$, there is one set of closed-loop poles. The locus collects those sets on the same complex plane. Arrows show increasing gain.

Negative unity feedback gives the characteristic equation

$$1+K\frac{B(s)}{A(s)}=0\quad\Longrightarrow\quad P(s)=A(s)+KB(s)=0.$$

For $L_0(s)=1/(s+1)$, the instructor supplies

$$P(s)=s+1+K=0,\qquad s=-1-K.$$

| Gain $K$ | Closed-loop pole $s$ | Point $(\operatorname{Re}s,\operatorname{Im}s)$ |
|---|---|---|
| 0 | $-1$ | $(-1,0)$ |
| 1 | $-2$ | $(-2,0)$ |
| 3 | $-4$ | $(-4,0)$ |

The horizontal axis is the real part of $s$; the vertical axis is the imaginary part. Gain is the parameter that changes, not either coordinate axis. Watch the instructor plot these points and join them.

**Drawing legend:** a cross marks an open-loop pole (a start at $K=0$); an open circle marks a finite zero (approached as $K\to\infty$). An open square with a gain label marks a selected closed-loop pole. Label coincident roots with their multiplicity. Solid curves are the locus; dashed lines are asymptote guides.

All coefficients are real, so nonreal closed-loop poles occur in conjugate pairs; the locus is symmetric about the real axis.

## 3. Follow the same procedure six times

Use negative unity feedback, $L(s)=K L_0(s)$, and $K\geq0$. Open-loop poles and zeros stay fixed as landmarks; closed-loop poles move with gain. Models are normalized; time is in seconds and pole coordinates are in $\mathrm{s}^{-1}$.

For each checkpoint: work for the indicated **2 or 3 minutes**, stop, review the answer, and correct your page in a second color. Wait for the instructor before continuing. The order is always:

1. Mark starts and count endpoints.
2. Test the real-axis intervals.
3. Draw the far-away guides.
4. Draw departure and arrival directions.
5. Check whether roots meet.
6. Choose a point on the locus, use the magnitude condition to find its gain, and record all poles at that gain.

Plan two meetings: about 70 minutes through Problem 3 and 75 minutes afterward. The second meeting starts with a 3-minute retrieval attempt and immediate review. The roughly 145-minute total includes the short discussion questions within the existing reviews. Work individually; be ready to explain one correction before the full answer is shown.
"""
EXIT=r"""## Finish: three exit responses

1. Complete: “A root locus shows ____. For a fixed gain, the closed-loop poles are ____.”
2. Return to Problem 3. At the interior test point $s=-2.5$, count the **real poles and zeros strictly to its right**. Is this point on a real-axis portion of the locus? Give the count and the reason.
3. From one of Problems 2-6, report your chosen point, its gain, and one other closed-loop pole at that same gain.

Check that each problem has a corrected sketch, a selected point and gain, and the full pole set at that gain.

## Sources and next activity

The five-rule numbering and gain selection follow Franklin, Powell, and Emami-Naeini, *Feedback Control of Dynamic Systems*, 8th edition, §§5.2.1-5.2.3, checked against the corresponding 7th-edition sections. The pole snapshots adapt Nise, *Control Systems Engineering*, 7th edition, §8.2, Table 8.1 and Figure 8.5, to Problem 2; §§8.3-8.5 supplement the geometric explanations. Problems 1 and 3 and the retrieval check are course examples; Problem 2 rescales FPE Example 5.1; Problem 4 is the course cubic; Problem 5 uses FPE Example 5.3; Problem 6 halves the pole locations of FPE Eq. (5.20).

For explanation, see [Root Locus I: Construction](../book-notes/root-locus-construction_student.md). Next: [Root Locus: Read, Predict, and Check](root-locus-gain-design.md).
"""

def answers(model,number):
    n,m=len(model["poles"]),len(model["zeros"])
    centroid=sp.nsimplify((sum(model["poles"])-sum(model["zeros"])).real/(n-m))
    first=("Poles: "+math(", ".join(label(p) for p in model["poles"]))+". Finite zeros: "+
           math(", ".join(label(z) for z in model["zeros"]) or r"\text{none}")+".")
    first+=f" Count $n={n}$, $m={m}$. Branches: **{n}**; finite endpoints: **{m}**; endpoints at infinity: **{n-m}**. Mark every starting pole at $K=0$."
    if number==5:
        first+=" Annotate the origin cross with multiplicity 2."
    second=axis_table(model,True)+"\n\nCount real poles **and** real zeros to the right. Only odd totals give allowed intervals."
    angles=", ".join(f"{(180+360*i)/(n-m):g}"+r"^\circ" for i in range(n-m))
    third=rf"""$\sum p_i={tex(sum(model['poles']))}$, $\sum z_i={tex(sum(model['zeros']))}$, and $N={n-m}$.

$$\sigma_a={sp.latex(centroid)},\qquad \theta_\ell={angles}.$$

Draw the dashed guides through the centroid."""
    if number==5:
        third+=" **Centroid decision: no.** At $s=+1$, there are zero real poles and zeros to the right, an even count. Rule 2 excludes this point. The centroid locates the asymptote, not a closed-loop pole."
    if number<=4:
        fourth=direction_table(model,True)
        if number==3:
            fourth+=r"""

At the simple zero $z=-2$, use the arrival-angle formula

$$\psi=180^\circ+\Theta_p-\Theta_{z,\mathrm{other}}.$$

For arrival, the vectors run from the poles and other zeros **to $z$**. The pole at $-1$ gives the vector $-1$, at $180^\circ$; the pole at $-3$ gives $+1$, at $0^\circ$. There are no other zeros. Thus

$$\psi=180^\circ+(180^\circ+0^\circ)-0^\circ
=360^\circ\equiv0^\circ.$$

The arrival ray runs **rightward from the zero to nearby branch points**. The branch approaches from the right along $(-2,-1)$, and its increasing-$K$ motion arrow points **leftward toward the zero**, at $180^\circ$. These two directions are opposite.

To derive the formula, the loop phase near a simple zero is $\psi+\Theta_{z,\mathrm{other}}-\Theta_p=180^\circ$ modulo $360^\circ$. Solving for $\psi$ gives the stated formula. Equivalently, write $s=-2+\delta$. The exact characteristic polynomial becomes $\delta^2+K\delta-1=0$. The branch tending to the zero has

$$\delta=\frac{-K+\sqrt{K^2+4}}{2}>0,\qquad
\delta\sim\frac1K\quad(K\to\infty).$$

It stays to the right of the zero and moves left toward it. This independently confirms both the $0^\circ$ arrival ray and the leftward gain arrow."""
    elif number==5:
        fourth=r"""A departure angle is the initial direction of a closed-loop branch as positive gain increases from zero. For a starting pole $p$ of multiplicity $q$,

$$\phi_\ell=\frac{180^\circ+\Theta_z-\Theta_p+360^\circ\ell}{q},
\qquad \ell=0,\ldots,q-1.$$

The vector angles are measured from each zero or other pole to $p$. Sum zero angles in $\Theta_z$ and other-pole angles in $\Theta_p$; exclude every copy of the pole being examined. The unknown departure angle appears $q$ times in the phase condition, giving $q\phi=180^\circ+\Theta_z-\Theta_p+360^\circ\ell$.

Here $p=0$, $q=2$. The vector from the zero at $-1$ to the double pole at $s=0$ is $+1$, directed right, so $\Theta_z=0^\circ$. Excluding both copies of the origin pole leaves no other poles, hence $\Theta_p=0^\circ$. Therefore

$$\phi_0=\frac{180^\circ}{2}=90^\circ,\qquad
\phi_1=\frac{180^\circ+360^\circ}{2}=270^\circ=-90^\circ.$$

Draw one initial arrow upward and one downward. Two branches start at the same point but leave in different directions, separated by $360^\circ/q=180^\circ$. Their tangent directions do not imply that the full branches stay vertical.

An independent local check comes from $s^2+K(s+1)=0$: near the origin, $s+1\approx1$, so $s^2\approx-K$. Thus $s\approx\pm j\sqrt K$, confirming the up/down tangents."""
    else:
        fourth=r"""Use the same formula as in Problem 5:

$$\phi_\ell=\frac{180^\circ+\Theta_z-\Theta_p+360^\circ\ell}{q}.$$

Each pole is simple, so $q=1$ and only $\ell=0$ is needed at each pole. All vectors run from zeros or other poles to the pole $p$ being examined. There are no finite zeros, hence $\Theta_z=0^\circ$.

At $p=-2+2j$, the vector from the conjugate pole is $4j$, at $90^\circ$; the vector from the pole at $s=0$ is $-2+2j$, at $135^\circ$. Therefore $\Theta_p=225^\circ$, and

$$\phi_0=\frac{180^\circ+0^\circ-225^\circ+360^\circ(0)}{1}
=-45^\circ=315^\circ.$$

The upper branch initially moves **down-right**. By conjugate symmetry, the lower branch leaves at $+45^\circ$, **up-right**. Negative angles are measured clockwise from the positive real axis.

At the real pole $p=0$, the vectors from the complex poles are $2-2j$ and $2+2j$, at $-45^\circ$ and $45^\circ$. Their angles sum to zero, so the formula gives $\phi_0=180^\circ$: leftward, agreeing with Rule 2."""
    return [first,second,third,fourth,model["conclusion"],gain_answer(model)]

def verify():
    centroids=[-1,-1,-2,-2,1,sp.Rational(-4,3)]
    derivatives=[-1,-2*s-2,-((s+2)**2+1)/(s+2)**2,-3*s*s-12*s-8,
                 -s*(s+2)/(s+1)**2,-(3*(s+sp.Rational(4,3))**2+sp.Rational(8,3))]
    for i,model in enumerate(MODELS):
        A,B=model["A"],model["B"]
        assert sp.gcd(A,B)==1
        poles,zeros=sp.roots(A,s),sp.roots(B,s)
        assert sum(poles.values())==len(model["poles"])
        assert sum(zeros.values())==len(model["zeros"])
        for point in model["poles"]:
            assert abs(complex(A.subs(s,point)))<1e-10
        for point in model["zeros"]:
            assert abs(complex(B.subs(s,point)))<1e-10
        if i != 4:
            for point,angle in model["directions"]:
                velocity=complex((-B/sp.diff(A,s)).subs(s,point))
                predicted=np.angle(velocity,deg=True)
                assert abs((predicted-angle+180)%360-180)<1e-8
        c=(sum(p*q for p,q in poles.items())-sum(z*q for z,q in zeros.items()))/(sp.degree(A,s)-sp.degree(B,s))
        assert sp.simplify(c-centroids[i])==0
        assert sp.simplify(sp.diff(-A/B,s)-derivatives[i])==0
        for point,gain in model["events"]:
            assert abs(complex((A+K*B).subs({s:point,K:gain})))<1e-10
            assert abs(complex(sp.diff(A+K*B,s).subs({s:point,K:gain})))<1e-10
        for t in model["tests"]:
            assert (float((-A/B).subs(s,t))>0)==bool(sum(counts(model,t))%2)
    assert sp.expand(MODELS[1]["A"]+1-(s+1)**2)==0
    assert sp.expand(MODELS[4]["A"]+4*(s+1)-(s+2)**2)==0
    a,b=-2+2*sp.sqrt(3)/3,-2-4*sp.sqrt(3)/3
    assert sp.simplify(MODELS[3]["A"]+16*sp.sqrt(3)/9-(s-a)**2*(s-b))==0
    assert sum(map(sum,TIMES))==66
    assert 8+sum(map(sum,TIMES))+6*GAIN_TIME+36+6+5+3+1+2==145
    expected_gains=[[1,2],[sp.Rational(3,4),sp.Rational(3,4),2],
                    [sp.Rational(3,2),sp.Rational(3,2)],[sp.Rational(21,8),15],
                    [sp.Rational(9,2),sp.Rational(9,2),2],[5,8,8]]
    for model,values in zip(MODELS,expected_gains):
        for point,expected in zip(model["choices"],values):
            gain,poly,poles=choice_result(model,point)
            mag=sp.simplify(abs(model["A"].subs(s,point))/abs(model["B"].subs(s,point)))
            assert gain.is_positive and sp.simplify(gain-expected)==0
            assert sp.simplify(mag-gain)==0
            assert sp.simplify(poly.subs(s,point))==0
            assert len(poles)==sp.degree(model["A"],s)
            for pole in poles:
                assert sp.simplify(poly.subs(s,pole))==0
    # A magnitude at an off-locus point must not be accepted as a positive gain.
    assert sp.simplify((-MODELS[1]["A"]).subs(s,1))==-3
    assert counts(MODELS[2],-2.5)==(1,1)
    # Arrival angle at Problem 3's simple zero, checked against the exact branch.
    arrival_zero=sp.Integer(-2)
    pole_angles=sum(sp.arg(arrival_zero-p) for p in MODELS[2]["poles"])
    assert sp.simplify(sp.exp(sp.I*(sp.pi+pole_angles))-1)==0
    arrival_gain=sp.symbols("arrival_gain",positive=True)
    delta=(-arrival_gain+sp.sqrt(arrival_gain**2+4))/2
    assert sp.simplify(delta**2+arrival_gain*delta-1)==0
    assert sp.limit(arrival_gain*delta,arrival_gain,sp.oo)==1
    negative_velocity=-2/(sp.sqrt(arrival_gain**2+4)*(sp.sqrt(arrival_gain**2+4)+arrival_gain))
    assert sp.simplify(sp.diff(delta,arrival_gain)-negative_velocity)==0
    # Verify Problem 6's q=1 angle sum against the implicit root velocity.
    p=-2+2*sp.I
    theta_p=sp.arg(p)+sp.arg(p-(-2-2*sp.I))
    formula_angle=sp.pi-theta_p
    velocity=(-MODELS[5]["B"]/sp.diff(MODELS[5]["A"],s)).subs(s,p)
    assert sp.simplify(formula_angle+sp.pi/4)==0
    assert sp.simplify(sp.arg(velocity)-formula_angle)==0
    # Check the repeated-pole departure formula against the exact closed-loop roots.
    small_gain=sp.symbols("small_gain",positive=True)
    local_roots=[-small_gain/2+sign*sp.I*sp.sqrt(small_gain-small_gain**2/4)
                 for sign in [1,-1]]
    for ell,root in enumerate(local_roots):
        phi=(sp.pi+2*sp.pi*ell)/2
        assert sp.simplify(sp.limit(root/sp.sqrt(small_gain),small_gain,0,dir="+")
                           -sp.exp(sp.I*phi))==0
    # Independent checks for the review's new interpretation and transfer cases.
    snapshot_roots=[(0,[0,-2]),(sp.Rational(3,4),[-sp.Rational(1,2),-sp.Rational(3,2)]),
                    (1,[-1,-1]),(2,[-1+sp.I,-1-sp.I])]
    for gain,roots in snapshot_roots:
        assert sp.expand(sp.prod(s-p for p in roots)-(s**2+2*s+gain))==0
        for p in roots:
            assert sp.simplify((p+1)**2-(1-gain))==0
    assert (s**2+2*s+3).subs(s,1)==6
    retrieval_A=s*(s+4)
    assert sp.diff(-retrieval_A,s)==-2*s-4
    assert sp.expand(retrieval_A+4-(s+2)**2)==0
    assert sp.expand(sp.prod([s-sp.I*sp.sqrt(2),s+sp.I*sp.sqrt(2)])-(s**2+2))==0
    assert sp.expand(sp.prod([s+1-sp.I,s+1+sp.I])-(s**2+2*s+2))==0
    print("Symbolic checks passed: construction, all 15 point-gain choices, snapshots, magnitude counterexample, retrieval, and P/PD comparison.")

def tracked_roots(model):
    gains=np.unique(np.r_[0,np.geomspace(1e-6,1e4,1500),[g for _,g in model["events"]]])
    a=np.array(sp.Poly(model["A"],s).all_coeffs(),float)
    b=np.array(sp.Poly(model["B"],s).all_coeffs(),float)
    b=np.pad(b,(len(a)-len(b),0))
    previous=np.array(model["poles"],complex)
    result=[]
    for gain in gains:
        roots=np.roots(a+gain*b)
        order=min(permutations(range(len(roots))),key=lambda perm:np.sum(abs(roots[list(perm)]-previous)**2))
        previous=roots[list(order)]
        result.append(previous.copy())
    return np.array(result)

def draw_plot(model,stage,target,square=False,gain_values=None):
    fig,ax=plt.subplots(figsize=(5.6,5.6) if square else (6.4,4.3),layout="constrained")
    x0,x1,y0,y1=model["limits"]
    if square:
        span=max(x1-x0,y1-y0)
        center=(x0+x1)/2
        x0,x1=center-span/2,center+span/2
        y0,y1=-span/2,span/2
    ax.set(xlim=(x0,x1),ylim=(y0,y1),xlabel=r"Real part of $s$ (s$^{-1}$)",ylabel=r"Imaginary part of $s$ (s$^{-1}$)")
    ax.axhline(0,color=".6",lw=.8);ax.axvline(0,color=".6",lw=.8)
    ax.grid(alpha=.18);ax.set_aspect("equal",adjustable="box")
    if stage>=5:
        for branch in tracked_roots(model).T:
            ax.plot(branch.real,branch.imag,color="#12648b",lw=2)
    if stage>=2:
        edges=[x0]+model["bounds"]+[x1]
        for left,right,t in zip(edges,edges[1:],model["tests"]):
            if sum(counts(model,t))%2:
                ax.plot([left,right],[0,0],color="#12648b",lw=2.4)
    if stage>=3:
        N=len(model["poles"])-len(model["zeros"])
        c=(sum(model["poles"])-sum(model["zeros"])).real/N
        for j in range(N):
            angle=np.deg2rad((180+360*j)/N)
            ax.plot([c,c+30*np.cos(angle)],[0,30*np.sin(angle)],"--",color=".55",lw=1)
        ax.plot(c,0,"d",color=".4",ms=4)
        ax.annotate(r"$\sigma_a$",(c,0),xytext=(5,13),textcoords="offset points",color=".35")
    if stage>=4:
        for point,angle in model["directions"]:
            z=complex(point);d=.48*np.exp(1j*np.deg2rad(angle))
            ax.annotate("",(z.real+d.real,z.imag+d.imag),(z.real,z.imag),
                        arrowprops=dict(arrowstyle="->",color="#12648b",lw=1.8))
        if model is MODELS[2]:
            ax.annotate("",(-1.96,0),(-1.58,0),
                        arrowprops=dict(arrowstyle="->",color="#12648b",lw=1.8))
            ax.annotate(r"$\psi_{\rm arr}=0^\circ$",(-2,0),xytext=(8,31),
                        textcoords="offset points",fontsize=10,color="#12648b")
    if stage>=5:
        for point,gain in model["events"]:
            event_color="#a23e26" if stage==5 else ".45"
            ax.plot(point,0,"D",mfc="white",mec=event_color,ms=6)
            ax.annotate(f"K = {gain:.4g}\ndouble root",(point,0),xytext=(-18,-27),textcoords="offset points",color=event_color,fontsize=9)
            for angle in ([0,180] if model is MODELS[4] else [90,270]):
                d=.55*np.exp(1j*np.deg2rad(angle))
                ax.annotate("",(point+d.real,d.imag),(point,0),arrowprops=dict(arrowstyle="->",color=event_color,lw=1.6))
    if stage==6:
        gains=gain_values if gain_values is not None else [choice_result(model,model["choices"][0])[0]]
        colors=["#a23e26","#76449b","#2e7d32","#b86b12"]
        for i,gain in enumerate(gains):
            roots=sp.roots(sp.expand(model["A"]+sp.nsimplify(gain)*model["B"]),s)
            poles=[p for p,count in roots.items() for _ in range(count)]
            points=np.array([complex(p) for p in poles])
            ax.scatter(points.real,points.imag,marker="s",s=85,facecolors="none",
                       edgecolors=colors[i%len(colors)],linewidths=1.8,zorder=8,
                       label=f"K = {float(gain):.5g}: {len(poles)} pole"+("" if len(poles)==1 else "s"))
        title=(f"K = {float(gains[0]):.5g}; all {len(poles)} poles marked" if len(gains)==1
               else "One complete pole set per gain")
        ax.set_title(title,fontsize=11)
        if square or len(gains)>1:
            ax.legend(loc="upper left",fontsize=10,framealpha=.95)
    if stage:
        points=np.array(model["poles"],complex)
        ax.scatter(points.real,points.imag,marker="x",s=65,c="#171717",linewidths=1.8,zorder=5)
        if model["zeros"]:
            ax.scatter(model["zeros"],np.zeros(len(model["zeros"])),marker="o",s=65,facecolors="white",edgecolors="#171717",linewidths=1.5,zorder=5)
        if model is MODELS[4]:
            ax.annotate("double pole",(0,0),xytext=(7,-21),textcoords="offset points",fontsize=9)
    for suffix in [".svg",".pdf"]:
        fig.savefig(target.with_suffix(suffix))
    plt.close(fig)

def vector_plot():
    fig,ax=plt.subplots(figsize=(4.2,2.5),layout="constrained")
    ax.axhline(0,color=".7",lw=.7);ax.axvline(0,color=".7",lw=.7)
    for start in [0,-2-2j]:
        z=complex(start)
        ax.annotate("",(-2,2),(z.real,z.imag),arrowprops=dict(arrowstyle="->",lw=1.7,color="#12648b"))
    ax.scatter([0,-2,-2],[0,2,-2],marker="x",s=45,color="black")
    ax.text(-1.15,1.15,r"$135^\circ$",fontsize=12);ax.text(-2.65,-.2,r"$90^\circ$",fontsize=12)
    ax.text(-2.8,2.25,r"$p=-2+2j$",fontsize=10);ax.text(-2.95,-2.55,r"$-2-2j$",fontsize=10);ax.text(.08,.1,"0")
    ax.set(xlim=(-3.1,.5),ylim=(-2.7,2.8));ax.set_aspect("equal");ax.set_axis_off()
    for suffix in [".svg",".pdf"]:
        fig.savefig(PUBLIC/("complex-vectors"+suffix))
    plt.close(fig)

def fixed_pole_axes(ax,poles,title):
    """Show a whole fixed-gain pole set without joining it into a locus."""
    ax.axhline(0,color=".6",lw=.8);ax.axvline(0,color=".6",lw=.8)
    ax.set(xlim=(-3,1),ylim=(-2,2),title=title,
           xlabel=r"Real part of $s$ (s$^{-1}$)",ylabel=r"Imaginary part of $s$ (s$^{-1}$)")
    ax.set_aspect("equal",adjustable="box");ax.grid(alpha=.18)
    values=np.array(poles,complex)
    ax.scatter(values.real,values.imag,marker="s",s=85,facecolors="none",
               edgecolors="#a23e26",linewidths=1.8)
    if len(set(poles))<len(poles):
        ax.annotate("double root",(values[0].real,values[0].imag),
                    xytext=(7,15),textcoords="offset points",fontsize=11)

def concept_plots():
    fig,axes=plt.subplots(2,2,figsize=(9,7),layout="constrained")
    snapshots=[(0,[0,-2]),(.75,[-.5,-1.5]),(1,[-1,-1]),(2,[-1+1j,-1-1j])]
    for ax,(gain,poles) in zip(axes.flat,snapshots):
        fixed_pole_axes(ax,poles,f"K = {gain:g}: both roots")
    for suffix in [".svg",".pdf"]:
        fig.savefig(PRIVATE/("problem-2-snapshots"+suffix))
    plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(9,4.4),layout="constrained")
    fixed_pole_axes(axes[0],[1j*np.sqrt(2),-1j*np.sqrt(2)],"Proportional, K = 2")
    fixed_pole_axes(axes[1],[-1+1j,-1-1j],"PD, K = 2")
    for suffix in [".svg",".pdf"]:
        fig.savefig(PRIVATE/("pd-comparison"+suffix))
    plt.close(fig)

KEY_INTRO=r"""# Root Locus, One Rule at a Time: Complete Answer Key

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
"""
DERIVATIONS={
 2:r"""At $K=1$, $P=s^2+2s+1=(s+1)^2$. Write $s=-1+\delta$, $K=1+\varepsilon$: $P=\delta^2+\varepsilon$. Negative $\varepsilon$ gives real arrivals; positive $\varepsilon$ gives vertical departures.""",
 3:r"""Long division gives $K=-(s+2)+1/(s+2)$, so $dK/ds=-1-1/(s+2)^2<0$ for real $s\ne-2$. No meeting occurs. The zero at $-2$ is approached from the right.""",
 4:r"""The stationary equation is $3s^2+12s+8=0$. Thus $s_\pm=-2\pm2\sqrt3/3$ and $K_\pm=\pm16\sqrt3/9$. Retain $s_+$; reject $s_-$. At the accepted gain,

$$P=\left(s+2-\frac{2\sqrt3}{3}\right)^2\left(s+2+\frac{4\sqrt3}{3}\right).$$

The third pole is $-2-4\sqrt3/3$. At $s=s_++\delta$, $K=K_++\varepsilon$,

$$P=2\sqrt3\,\delta^2+\delta^3+\varepsilon,\qquad
\delta^2\approx-\frac{\varepsilon}{2\sqrt3}.$$

This gives real arrivals and vertical departures.""",
 5:r"""At $K=4$, $P=s^2+4s+4=(s+2)^2$. With $s=-2+\delta$ and $K=4+\varepsilon$,

$$P=\delta^2+\varepsilon(\delta-1)=0,\qquad\delta^2\approx\varepsilon.$$

Below this gain, the pair arrives vertically; above it, real roots separate horizontally. The earlier candidate $s=0$ is the repeated start at zero gain.

To verify the curved locus, set $s=x+jy$, $y\ne0$. The imaginary part is $y(2x+K)=0$, hence $K=-2x$. The real part is $x^2-y^2+Kx+K=0$. Substitution gives $-x^2-y^2-2x=0$, or $(x+1)^2+y^2=1$. The two arcs run from zero to $-2$; the subsequent real branches approach $-1$ and negative infinity. This derivation supports the instructor's sketch and is not a student task.""",
 6:r"""Expand $K=-s^3-4s^2-8s$. Then

$$\frac{dK}{ds}=-(3s^2+8s+8)
=-\left[3\left(s+\frac43\right)^2+\frac83\right]<0.$$

There is no real-axis meeting. The upper-pole vector from the pole at $s=0$ is $-2+2j$, at $135^\circ$; the vector from the conjugate pole is $4j$, at $90^\circ$. The simple-pole formula gives $-45^\circ$; reflect it for the lower branch."""
}
KEY_END=r"""## Exit answers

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
"""

def markdown_materials():
    sections=[INTRO]
    for number,model in enumerate(MODELS,1):
        if number==4:
            sections.append(RETRIEVAL)
        sections.append(f"## Problem {number}. {model['title']}\n\n$$L_0(s)={model['formula']}.$$\n\nIn the landscape PDF, each step's plot contains the preceding construction answers. Add only the current step's features. Blank reference axes:\n\n"+
            f"![Blank labeled axes for Problem {number}.](root-locus-five-rules-figures/problem-{number}-blank.svg)")
        for j,func in enumerate(RULE_FUNCS):
            sections.append(f"### Rule {j+1}. {RULE_NAMES[j]} ({TIMES[number-1][j]} minutes)\n\n"+func(model)+"\n\n"+STOP)
        sections.append(f"### Step 6. {GAIN_NAME} ({GAIN_TIME} minutes)\n\n"+step6(model)+"\n\n"+STOP)
        if number==2:
            sections.append("### Review together: pole snapshots\n\n"+
                "![Large review axes for simultaneous pole snapshots.](root-locus-five-rules-figures/problem-2-blank.svg)\n\n"+SNAPSHOT_REVIEW)
    (ACTIVITY/f"{STEM}.md").write_text("\n\n".join(sections+[EXIT])+"\n")
    key=[KEY_INTRO]
    for number,model in enumerate(MODELS,1):
        if number==4:
            key.append(RETRIEVAL_ANSWER)
        A,B=model["A"],model["B"]
        key.append(f"## Problem {number}. {model['title']}\n\n"+rf"$$L_0={model['formula']},\qquad P={sp.latex(sp.expand(A+K*B))}.$$")
        for j,answer in enumerate(answers(model,number)[:5],1):
            key.append(f"### Rule {j}. {RULE_NAMES[j-1]}\n\n"+answer)
        key.append(rf"""### Derivation of the meeting test

$$K(s)=-\frac{{A}}{{B}}={model['gain']},\qquad
\frac{{dK}}{{ds}}=-\frac{{A'B-AB'}}{{B^2}}={sp.latex(sp.factor(sp.diff(-A/B,s)))}.$$

Here $A'B-AB'={sp.latex(sp.expand(sp.diff(A,s)*B-A*sp.diff(B,s)))}$.""")
        key.append(DERIVATIONS.get(number,"The constant derivative is never zero; the single root $s=-1-K$ moves left for increasing gain."))
        if number==2:
            key.append(SNAPSHOT_ANSWER)
        key.append(f"![Completed construction for Problem {number}.](root-locus-five-rules-answers-assets/figures/problem-{number}-rule-5.svg)")
        key.append("### Step 6. "+GAIN_NAME+"\n\n"+gain_answer(model))
        if number==2:
            key.append(MAGNITUDE_ANSWER)
        key.append(f"![All closed-loop poles at the first reference gain for Problem {number}.](root-locus-five-rules-answers-assets/figures/problem-{number}-rule-6.svg)")
        if number==5:
            key.append(PD_ANSWER)
    (ACTIVITY/f"{STEM}-answers.md").write_text("\n\n".join(key+[KEY_END])+"\n")

def to_tex(markdown):
    rendered=subprocess.run(["pandoc","-f","markdown+tex_math_dollars","-t","latex","--syntax-highlighting=none"],
                          input=markdown.replace(".svg)",".pdf)"),text=True,
                          capture_output=True,check=True).stdout
    return rendered.replace(r"\def\LTcaptype{none}","").replace(r"\real{0.1429}",r"\real{0.1428}")

def compile_tex(name,content,destination):
    work=Path(tempfile.mkdtemp(prefix="me404-five-rules-"))
    source=work/(name+".tex")
    source.write_text(content+r"\end{document}"+"\n")
    for _ in range(2):
        run=subprocess.run(["xelatex","-interaction=nonstopmode","-halt-on-error",
                            "-output-directory",str(work),str(source)],
                           cwd=ACTIVITY,capture_output=True,text=True)
        if run.returncode:
            raise RuntimeError(run.stdout[-7000:])
    log=(work/(name+".log")).read_text()
    if "Overfull" in log or "Missing character" in log:
        raise RuntimeError(f"Layout needs inspection: {work/(name+'.log')}")
    destination.write_bytes((work/(name+".pdf")).read_bytes())
    print("Wrote",destination.relative_to(ACTIVITY))

def print_materials(generate_figures=True):
    """Render the landscape worksheet and matching answer pages."""
    import importlib.util
    spec=importlib.util.spec_from_file_location("me404_tablet_layout",HERE/"tablet_layout.py")
    layout=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(layout)
    layout.build(globals(),generate_figures=generate_figures)

def main():
    PUBLIC.mkdir(exist_ok=True);PRIVATE.mkdir(exist_ok=True)
    verify();vector_plot();concept_plots()
    draw_plot(RETRIEVAL_MODEL,0,PUBLIC/"retrieval-blank")
    draw_plot(RETRIEVAL_MODEL,5,PRIVATE/"retrieval-answer")
    for number,model in enumerate(MODELS,1):
        draw_plot(model,0,PUBLIC/f"problem-{number}-blank")
        for stage in range(1,7):
            draw_plot(model,stage,PRIVATE/f"problem-{number}-rule-{stage}")
    markdown_materials()
    print_materials()

if __name__=="__main__":
    main()
