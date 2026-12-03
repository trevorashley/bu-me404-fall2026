"""Landscape, progressively completed worksheets and matching instructor pages."""
from functools import lru_cache
from types import SimpleNamespace
import re

SHORT_RULES=["Starts and endpoints","Real-axis intervals","Asymptotes",
             "Departure and arrival directions","Real-axis meetings","Choose a point and find its gain"]
HEIGHT="6.30in"
PREAMBLE=r"""\documentclass[11pt,letterpaper,landscape]{article}
\usepackage[margin=0.45in]{geometry}
\usepackage{fontspec,amsmath,amssymb,graphicx,booktabs,longtable,array,calc,enumitem,xcolor,fancyhdr,titlesec,float}
\setmainfont{Arial}
\setlength{\parindent}{0pt}\setlength{\parskip}{4pt}
\setlength{\tabcolsep}{3pt}
\renewcommand{\arraystretch}{1.45}
\setlist{leftmargin=1.5em,itemsep=5pt,topsep=4pt}
\setlength{\emergencystretch}{2em}
\setlength{\abovedisplayskip}{7pt}\setlength{\belowdisplayskip}{7pt}
\titlespacing*{\section}{0pt}{6pt}{5pt}
\titlespacing*{\subsection}{0pt}{6pt}{4pt}
\setcounter{secnumdepth}{0}
\providecommand{\tightlist}{}
\providecommand{\pandocbounded}[1]{#1}
\newsavebox{\measurecolumn}
\usepackage[hidelinks]{hyperref}
\pagestyle{fancy}\fancyhf{}
\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\small ME404 | Root Locus, One Rule at a Time}
\fancyfoot[R]{\small\thepage}
\setlength{\headheight}{0pt}\setlength{\footskip}{18pt}
\begin{document}
"""


def compact_axis_table(c,model,answered=False):
    return c.axis_table(model,answered).replace("Test $s$","Test").replace(
        "Poles right","$P$ right").replace("Zeros right","$Z$ right").replace(
        "Odd/even","Parity")


def distance_product(c,model,point):
    products=[]
    for locations in [model["poles"],model["zeros"]]:
        lengths=[c.sp.sqrtdenest(c.sp.simplify(abs(point-c.sp.nsimplify(p)))) for p in locations]
        products.append(r"\,".join(r"\left("+c.tex(d)+r"\right)" for d in lengths) or "1")
    return r"\frac{"+products[0]+"}{"+products[1]+"}"


def short_poles(c,poles):
    rational=all(c.sp.re(p).is_Rational and c.sp.im(p).is_Rational for p in poles)
    return c.pole_set(poles,numeric=not rational)


def student_step(c,number,step):
    model=c.MODELS[number-1]
    if step==2:
        return c.rule2(model).replace(c.axis_table(model),compact_axis_table(c,model))
    if step<=5:
        text=c.RULE_FUNCS[step-1](model)
        return re.sub(r"!\[[^\]]*\]\([^)]+\)","",text).strip()
    options=", ".join(c.math(c.tex(p)) for p in model["choices"] if p.is_real)
    text=r"""For $L_0=B/A$, confirm locus membership before using magnitudes:

$$K=\frac1{|L_0(s_d)|}
=\frac{\prod|s_d-p_i|}{\prod|s_d-z_i|}.$$

1. Choose one real point from """+options+r""". Record $s_d=$ """+c.WIDE+r""".
2. Rule 2 interval containing your point: """+c.WIDE+r""".
3. Fill the distances below. For $s_d=x+jy$ and a landmark $a+jb$, use $\sqrt{(x-a)^2+(y-b)^2}$. Count repeated poles separately.

"""+c.magnitude_table(model)+r"""

4. Multiply pole distances and divide by zero distances (use $1$ with no zeros). $K=$ """+c.WIDE+r""".
5. Check the signed $K(s)$ from Rule 5: it must give the same positive gain. Mark $s_d$ and its gain on the plot.
6. During the class/MATLAB check, record and mark **all** poles at this gain:

$$\text{All poles: }\underline{\hspace{3.3in}}.$$
"""
    if number==2:
        text+=r"""

**Check:** at $s=+1$, magnitude gives $K=3$. Is this valid? Give a Rule 2 or signed-gain reason."""
    return text


def instructor_step(c,number,step):
    model=c.MODELS[number-1]
    if step==1:
        n,m=len(model["poles"]),len(model["zeros"])
        poles=c.math(", ".join(c.label(p) for p in model["poles"]))
        zeros=c.math(", ".join(c.label(z) for z in model["zeros"])) if m else "none"
        return f"""1. Pole list, including repeats: {poles}.
2. Finite zeros: {zeros}.
3. Counts: $n={n}$ and $m={m}$.
4. Mark every starting pole at $K=0$.
5. Branches: **{n}**. Finite endpoints: **{m}**. Endpoints at infinity: **{n-m}**.

"""+("The origin cross has **multiplicity 2**: two branches start there." if number==5 else
     "One branch tends to the finite zero; the other goes to infinity." if m else
     "A constant numerator has no finite zeros; it does not create a zero at the origin.")
    if step==2:
        return compact_axis_table(c,model,True)+"\n\nCount real poles and real zeros strictly to the right. Include multiplicity. Odd totals are on the locus; even totals are off."
    if step==3:
        return c.answers(model,number)[2]
    if step==4:
        if number==3:
            return c.direction_table(model,True)+r"""

At the simple zero $z=-2$, the pole-to-zero angles are $180^\circ$ and $0^\circ$. There are no other zeros.

$$\begin{aligned}
\psi&=180^\circ+\Theta_p-\Theta_{z,\mathrm{other}}\\
&=180^\circ+(180^\circ+0^\circ)-0^\circ\\
&=360^\circ\equiv0^\circ.
\end{aligned}$$

The arrival ray points **right from the zero** to nearby branch points. The increasing-gain arrow points **left toward the zero**. These are opposite directions."""
        if number==5:
            return r"""At $p=0$, $q=2$, so use $\ell=0,1$.

The vector from the zero at $-1$ to the double pole at $0$ points right: $\Theta_z=0^\circ$. Excluding both origin poles leaves no other poles: $\Theta_p=0^\circ$.

$$\phi_\ell=\frac{180^\circ+\Theta_z-\Theta_p+360^\circ\ell}{q}.$$

$$\phi_0=90^\circ,\qquad\phi_1=270^\circ=-90^\circ.$$

Draw one initial arrow **up** and one **down**. These are local tangent directions; the branches can curve."""
        if number==6:
            return r"""Each pole is simple: $q=1$ and $\ell=0$. At the upper pole $p=-2+2j$:

- No finite zeros: $\Theta_z=0^\circ$.
- Other-pole vectors: $\Theta_p=90^\circ+135^\circ=225^\circ$.

$$\phi_\ell=\frac{180^\circ+\Theta_z-\Theta_p+360^\circ\ell}{q}.$$

$$\phi_0=\frac{180^\circ+0^\circ-225^\circ}{1}=-45^\circ.$$

The upper arrow is **down-right**. Reflect it for the lower pole: **up-right**, $+45^\circ$. The real pole at the origin departs **left**, $180^\circ$."""
        return c.direction_table(model,True)+"\n\nUse the accepted neighboring Rule 2 interval to choose each initial direction."
    if step==5:
        text=c.MODELS[number-1]["conclusion"]
        if number==4:
            text+="\n\n"+c.table(["Candidate $s$","Gain $K$","Rule 2?","Decision"],[
                ["$-0.8453$","$+3.0792$","Yes","Keep"],
                ["$-3.1547$","$-3.0792$","No","Reject"]])
        if number==5:
            text+="\n\n"+c.table(["Candidate","Gain","Meaning"],[
                ["$0$","$0$","Repeated start"],["$-2$","$4$","Break-in"]])
        return text+"\n\nThe full instructor appendix gives the derivative, characteristic-polynomial check, and local behavior."
    point=model["choices"][0]
    gain,_,poles=c.choice_result(model,point)
    interval=None
    # Locate a supplied real choice in its accepted open interval.
    boundaries=[-c.sp.oo]+list(map(c.sp.sympify,model["bounds"]))+[c.sp.oo]
    for i,(left,right) in enumerate(zip(boundaries,boundaries[1:])):
        if left<point<right:
            interval=model["intervals"][i]
            break
    assert interval is not None
    text=r"Reference choice: $s_d="+c.tex(point)+r"$, in the accepted interval "+c.math(interval)+".\n\n"
    text+=c.magnitude_table(model,point)
    text+="\n\n"+r"$$K="+distance_product(c,model,point)+"="+c.tex(gain)+r">0.$$"
    text+="\n\nThe signed check gives the same value: "+c.math("-A(s_d)/B(s_d)="+c.tex(gain))+"."
    text+="\n\n"+r"$$\text{All poles: }"+short_poles(c,poles)+".$$"
    text+="\n\n"+("Mark the pole" if len(poles)==1 else "Mark all "+str(len(poles))+" poles")
    text+=" with this gain. Both real choices are completed on the next review page."
    if number==2:
        text+="\n\n"+r"**Off-locus claim:** no. At $s=+1$, Rule 2 gives an even count of zero. The signed gain is $-3$, not $+3$."
    return text


def completed_review(c,number):
    model=c.MODELS[number-1]
    rows=[]; unique={}
    for point in model["choices"]:
        if not point.is_real:
            continue
        gain,_,poles=c.choice_result(model,point)
        rows.append([c.math(c.tex(point)),c.math(distance_product(c,model,point)),c.math(c.tex(gain))])
        unique[gain]=poles
    text="**The supplied real choices, completed.** One gain fixes the whole pole set. Pole coordinates are rounded where needed.\n\n"
    text+=c.table(["Chosen $s_d$","Distance product","Gain $K$"],rows)
    for gain,poles in unique.items():
        text+="\n\n**All poles at $K="+c.tex(gain)+"$:**\n\n"+c.math(short_poles(c,poles))
    if len(unique)==1 and len(rows)>1:
        text+="\n\nThe two chosen points are poles at the **same gain**, not separate gain settings."
    else:
        text+="\n\nEach color on the plot marks one **complete** pole set at the gain in the legend."
    if number==2:
        text+="\n\n"+r"**Magnitude-only check:** $s=+1$ is off the locus. The signed gain is $-3$; at $K=3$, $P(1)=6\ne0$."
    text+=r"""

**Optional extension:** choose another confirmed point on this locus, away from poles and zeros. Find its gain and check all poles with the instructor/MATLAB.

$s_d=$ """+c.WIDE+r""" $\quad K=$ """+c.WIDE+"."
    return text


def extension_prompt(c,number,answered=False):
    model=c.MODELS[number-1]
    point=next(p for p in model["choices"] if not p.is_real)
    if answered:
        gain,poly,poles=c.choice_result(model,point)
        text="Use "+c.math("s_d="+c.tex(point))+".\n\n"+c.magnitude_table(model,point)
        text+="\n\n"+r"$$K="+distance_product(c,model,point)+"="+c.tex(gain)+".$$"
        text+="\n\n"+r"$$P(s)="+c.sp.latex(c.sp.factor(poly))+".$$"
        return text+"\n\n**All poles at this gain:**\n\n"+c.math(short_poles(c,poles))+"\n\nThe full pole set, including the conjugate, must be recorded."
    hint={
        2:r"Pole angles: $135^\circ,45^\circ$, so the loop angle is $-180^\circ$. Both pole distances are $\sqrt2$.",
        5:r"Pole angles: $135^\circ,135^\circ$; zero angle: $90^\circ$. The loop angle is $-180^\circ$. Pole distances: $\sqrt2,\sqrt2$; zero distance: $1$.",
        6:r"Pole angles: $120^\circ,-15^\circ,75^\circ$, so the loop angle is $-180^\circ$. Pole distances in table order: $2,\sqrt6-\sqrt2,\sqrt6+\sqrt2$."
    }[number]
    return "Use "+c.math("s_d="+c.tex(point))+r""".

**Supplied phase and distance check:** """+hint+r"""

1. Record the distances in the table.

"""+c.magnitude_table(model)+r"""

2. Use $K=\prod|s_d-p_i|/\prod|s_d-z_i|$. Gain: """+c.WIDE+r""".
3. Mark the chosen point and its gain on the locus.
4. During the instructor/MATLAB check, record and mark **all** poles at that gain.

All poles: """+c.WIDE+"."


def make_pages(c):
    pages=[]
    def add(title,subtitle,student,answer=None,student_plot=None,answer_plot=None,**kwargs):
        pages.append(dict(title=title,subtitle=subtitle,student=student,
            answer=student if answer is None else answer,student_plot=student_plot,
            answer_plot=student_plot if answer_plot is None else answer_plot,**kwargs))
    add("Root Locus, One Rule at a Time","Prepare | about 145 minutes over two meetings",
        r"""Use a stylus or pencil, a calculator, and this PDF. Work individually for each 2- or 3-minute interval, then review and correct your work with the class.

**What to keep**

- Six annotated problems, including chosen points, gains, and full pole sets.
- Your meeting 2 retrieval attempt and correction.
- Three short exit responses.

**How these pages work**

- Prompts and writing space are on the left.
- The right plot contains the answers to earlier construction steps. Add only the current step's features.
- Stop before advancing. The next step starts from the corrected drawing.
- After Step 6, a completed review gives both supplied real choices and all poles at each gain.
- Complex-point exercises at the back are optional.

Name: $\underline{\hspace{2.5in}}$

Date: $\underline{\hspace{1.5in}}$
""",
        right_student=r"""**Repeat the same sequence six times**

1. Mark starts and count endpoints.
2. Test the real-axis intervals.
3. Draw asymptotes.
4. Draw departure and arrival directions.
5. Check real-axis meetings.
6. Choose a locus point and find its gain.

**Drawing legend**

- Cross: open-loop pole; a start at $K=0$.
- Open circle: finite zero; approached as $K\to\infty$.
- Open square with a gain label: selected closed-loop pole.
- Solid curve: locus. Dashed line: asymptote guide.
- Label multiplicity when roots share a location.

Plan about 70 minutes through Problem 3. Begin meeting 2 with the retrieval check, then allow about 75 minutes for the remainder.
""",work=False,status="Read the deliverables before starting.")
    opening=r"""A **root locus** collects the closed-loop pole locations as gain $K$ varies. At one fixed gain, there is one complete set of poles. Arrows show increasing gain.

For negative unity feedback, $L=KB/A$:

$$1+K\frac BA=0\quad\Longrightarrow\quad P=A+KB=0.$$

For the opening example $L_0=1/(s+1)$,

$$P=s+1+K=0,\qquad s=-1-K.$$

"""+c.table(["Gain $K$","Closed-loop pole $s$","Coordinates"],[
        ["$0$","$-1$","$(-1,0)$"],["$1$","$-2$","$(-2,0)$"],["$3$","$-4$","$(-4,0)$"]])+r"""

Gain is the changing parameter; neither coordinate axis is gain. Pole coordinates have units of $\mathrm{s}^{-1}$.

All coefficients are real. Nonreal poles occur in conjugate pairs, so the locus is symmetric about the real axis.
"""
    add("Watch the opening example","One pole moves as gain changes",opening,
        student_plot="opening",work=False,status="Follow the plotted gain table with the instructor.")
    for number,model in enumerate(c.MODELS,1):
        if number==4:
            prompt=c.RETRIEVAL.split("Work individually",1)[1].split("![Blank",1)[0]
            prompt="Work individually"+prompt+r"""

Meeting location: """+c.WIDE+r""". Gain: """+c.WIDE+r""".

Breakaway or break-in? """+c.WIDE+r""".

If time permits, add the centroid and asymptotes.
"""
            answer=c.RETRIEVAL_ANSWER.split("\n\n",1)[1].split("Ask one student",1)[0]
            add("Start meeting 2 | Try a familiar pattern","Retrieval check | 3 minutes, then immediate review",
                prompt,answer,"retrieval-blank","retrieval-answer",tag="retrieval",
                status="Stop. Review immediately, then explain one correction.")
        for step in range(1,7):
            given="Blank axes: add the starts and endpoints." if step==1 else (
                "Rules 1-5 complete: add your selected point and gain." if step==6 else
                "Rule 1 complete: add only Rule 2." if step==2 else
                f"Rules 1-{step-1} complete: add only Rule {step}.")
            add(f"Problem {number}. {model['title']}",
                f"{'Rule' if step<=5 else 'Step'} {step}. {SHORT_RULES[step-1]}",
                student_step(c,number,step),instructor_step(c,number,step),
                f"problem-{number}-stage-{step-1}",f"problem-{number}-stage-{step}",
                formula=model["formula"],minutes=c.TIMES[number-1][step-1] if step<=5 else c.GAIN_TIME,
                given=given,tag=f"p{number}-s{step}",problem=number,step=step,
                inset=number==6 and step==4,work=step!=4,
                status="Stop. Review and correct this step before advancing.")
        add(f"Problem {number} | Completed review","Both supplied real choices, their gains, and all poles",
            completed_review(c,number),student_plot=f"problem-{number}-review",
            formula=model["formula"],work=True,tag=f"p{number}-review",
            status="Use this page during the existing class/MATLAB review.")
        if number==2:
            add("Problem 2 | One gain selects both poles","Review together | simultaneous pole snapshots",
                c.SNAPSHOT_REVIEW.replace("large review plot","right-hand plot"),
                c.SNAPSHOT_ANSWER.split("\n\n",1)[1].split("Ask for the mixed-pair",1)[0],
                "problem-2-review","snapshots",tag="snapshots",
                status="Use a shared gain label or color for each pair.")
        if number==5:
            prompt=c.PD_REVIEW.replace("**Discuss during review: return to gain design.** ","")
            prompt+="\n\nMark both supplied pole sets on the right-hand axes."
            answer=c.PD_ANSWER.split("\n\n",1)[1].split("Use this short comparison",1)[0]
            add("Problem 5 | Return to gain design","Proportional versus PD control at K = 2",
                prompt,answer,"pd-blank","pd-answer",tag="pd-comparison",
                status="Explain which pole coordinate determines decay.")
    questions=c.EXIT.split("## Finish: three exit responses\n\n",1)[1].split("\n\nCheck that",1)[0]
    answers=c.KEY_END.split("## Exit answers\n\n",1)[1].split("\n\n## Optional",1)[0]
    add("Finish | Three exit responses","Use examples and corrected drawings from your work",
        questions,right_student=r"""**1.**

\vspace{1.05in}\hrule

**2.**

\vspace{1.05in}\hrule

**3.**

\vspace{1.05in}\hrule
""",right_answer=answers,work=False,tag="exit",
        status="Keep the annotated PDF, retrieval attempt, and exit responses.")
    for number in [2,5,6]:
        add(f"Optional extension | Problem {number}","Use a complex point after the core review",
            extension_prompt(c,number),extension_prompt(c,number,True),
            f"problem-{number}-stage-5",f"problem-{number}-complex",
            formula=c.MODELS[number-1]["formula"],tag=f"p{number}-complex",
            status="Optional: these pages are outside the core timing.")
    assert len(pages)==51
    return pages


def render(c,pages,answered=False):
    @lru_cache(maxsize=None)
    def column(markdown):
        text=c.to_tex(markdown).replace("longtable","tabular")
        for command in [r"\endhead",r"\endfirsthead",r"\endlastfoot",r"\endfoot"]:
            text=text.replace(command,"")
        return text
    body=PREAMBLE
    body+=r"\fancyfoot[C]{\small "+("Instructor key" if answered else "Student worksheet")+r"}"
    body+=r"\hypersetup{pdftitle={ME404 Root Locus: "+("Instructor Key" if answered else "Student Worksheet")+r"},pdfauthor={ME404}}"
    for i,page in enumerate(pages):
        if i:
            body+=r"\newpage"
        tag=page.get("tag",f"opening-{i}")
        body+=r"\pdfbookmark[0]{"+page["title"]+" | "+page["subtitle"]+"}{"+tag+"}"
        body+=r"{\fontsize{17}{20}\selectfont\bfseries "+page["title"]+r"\par}"
        subtitle=page["subtitle"]
        if page.get("minutes"):
            subtitle+=f" ({page['minutes']} min)"
        body+=r"{\fontsize{12}{15}\selectfont "+subtitle
        if page.get("formula"):
            body+=r"\hfill \(L_0(s)="+page["formula"]+r"\)"
        body+=r"\par}\vspace{0.1in}"
        left=column(page["answer" if answered else "student"])
        if page.get("work",True):
            left+=r"\par\medskip\textbf{Work / explanation of a correction:}\par"
        # Measure natural content: a fixed-height minipage can hide overflow.
        body+=r"\sbox{\measurecolumn}{\begin{minipage}[t]{0.47\linewidth}\vspace{0pt}\fontsize{11.5}{14.4}\selectfont "+left+r"\end{minipage}}"
        limit=HEIGHT+("-0.10in" if page.get("work",True) else "")
        body+=r"\ifdim\dimexpr\ht\measurecolumn+\dp\measurecolumn\relax>\dimexpr"+limit+r"\relax"
        body+=r"\PackageError{worksheet}{Left column exceeds page "+str(i+1)+r"}{Shorten the prompt; keep the handwriting layout.}\fi"
        body+=r"\noindent\begin{minipage}[t]["+HEIGHT+r"][t]{0.47\linewidth}\vspace{0pt}\fontsize{11.5}{14.4}\selectfont "
        body+=left
        if page.get("work",True):
            body+=r"\vfill\hrule"
        body+=r"\end{minipage}\hfill\begin{minipage}[t]["+HEIGHT+r"][t]{0.50\linewidth}\vspace{0pt}\fontsize{11.5}{14.4}\selectfont "
        right_text=page.get("right_answer" if answered else "right_student")
        if answered and right_text is None:
            right_text=page.get("right_student")
        if right_text is not None:
            body+=column(right_text)
        else:
            caption="Current step completed." if answered and page.get("step") else page.get("given","")
            if caption:
                body+=r"\textbf{"+caption+r"}\par\smallskip"
            graph=page["answer_plot" if answered else "student_plot"]
            height="4.65in" if page.get("inset") else "5.8in"
            body+=r"\centering\includegraphics[width=\linewidth,height="+height+r",keepaspectratio]{"
            body+=f"{c.STEM}-answers-assets/tablet/{graph}.pdf"+r"}\par"
            if page.get("inset"):
                body+=r"\smallskip\includegraphics[width=0.65\linewidth,height=1.1in,keepaspectratio]{root-locus-five-rules-figures/complex-vectors.pdf}"
        body+=r"\end{minipage}\par\vspace{0.08in}{\small\textbf{"+page["status"]+r"}}"
    return body


def appendix(c):
    sections=[]
    def add(title,markdown):
        sections.append((title,re.sub(r"!\[[^\]]*\]\([^)]+\)","",markdown).strip()))
    facilitation=c.KEY_INTRO.split("## Facilitation\n\n",1)[1].split("## Assumptions",1)[0]
    add("Appendix | Facilitation and timing",facilitation)
    assumptions=c.KEY_INTRO.split("## Assumptions and calculations\n\n",1)[1]
    sources=c.KEY_END.split("## Sources and publication\n\n",1)[1]
    add("Appendix | Assumptions, formulas, and sources",assumptions+"\n\n"+sources)
    for number,model in enumerate(c.MODELS,1):
        n,m=len(model["poles"]),len(model["zeros"])
        centroid=c.sp.nsimplify((sum(model["poles"])-sum(model["zeros"])).real/(n-m))
        meeting=rf"""$$L_0(s)={model['formula']},\qquad P(s)={c.sp.latex(c.sp.expand(model['A']+c.K*model['B']))}.$$

$$\sigma_a=\frac{{\sum p_i-\sum z_i}}{{n-m}}={c.tex(centroid)},\qquad
\theta_\ell=\frac{{180^\circ+360^\circ\ell}}{{{n-m}}}.$$

The real-axis counts and initial directions are completed on the matching answer pages.

$$K(s)=-\frac{{A}}{{B}}={model['gain']},\qquad
\frac{{dK}}{{ds}}=-\frac{{A'B-AB'}}{{B^2}}={c.sp.latex(c.sp.factor(c.sp.diff(-model['A']/model['B'],c.s)))}.$$

Here $A'B-AB'={c.sp.latex(c.sp.expand(c.sp.diff(model['A'],c.s)*model['B']-model['A']*c.sp.diff(model['B'],c.s)))}$.

"""
        meeting+=c.DERIVATIONS.get(number,"The derivative is never zero. The single closed-loop root $s=-1-K$ moves left as gain increases.")
        add(f"Appendix | Problem {number}: characteristic equation and meeting test",meeting)
        if number in [3,5,6]:
            add(f"Appendix | Problem {number}: complete local-angle derivation",c.answers(model,number)[3])
        add(f"Appendix | Problem {number}: every supplied gain and full pole set",c.gain_answer(model))
    add("Appendix | Simultaneous snapshots and retrieval derivation",
        c.SNAPSHOT_ANSWER.split("\n\n",1)[1]+"\n\n"+c.RETRIEVAL_ANSWER)
    add("Appendix | Free-response interpretation and gain design",
        c.PD_ANSWER.split("\n\n",1)[1]+"\n\n"+
        c.KEY_END.split("## Optional response interpretation\n\n",1)[1].split("## MATLAB",1)[0])
    add("Appendix | MATLAB and reproducibility",
        c.KEY_END.split("## MATLAB and reproducibility\n\n",1)[1].split("## Sources",1)[0])
    body=r"\fontsize{11}{14}\selectfont\setlength{\parskip}{4pt}\setlist{itemsep=3pt}"
    for i,(title,text) in enumerate(sections):
        body+=r"\clearpage\pdfbookmark[0]{"+title+"}{appendix-"+str(i)+r"}\section*{"+title+"}"
        body+=c.to_tex(text)
    return body


def make_plot_files(c):
    folder=c.HERE/"tablet"
    folder.mkdir(exist_ok=True)
    for number,model in enumerate(c.MODELS,1):
        for step in range(7):
            c.draw_plot(model,step,folder/f"problem-{number}-stage-{step}",square=True)
        gains=list(dict.fromkeys(c.choice_result(model,p)[0] for p in model["choices"] if p.is_real))
        c.draw_plot(model,6,folder/f"problem-{number}-review",square=True,gain_values=gains)
        complex_points=[p for p in model["choices"] if not p.is_real]
        if complex_points:
            gain=c.choice_result(model,complex_points[0])[0]
            c.draw_plot(model,6,folder/f"problem-{number}-complex",square=True,gain_values=[gain])
    c.draw_plot(c.MODELS[0],6,folder/"opening",square=True,gain_values=[0,1,3])
    c.draw_plot(c.MODELS[1],6,folder/"snapshots",square=True,
                gain_values=[0,c.sp.Rational(3,4),1,2])
    c.draw_plot(c.RETRIEVAL_MODEL,0,folder/"retrieval-blank",square=True)
    c.draw_plot(c.RETRIEVAL_MODEL,5,folder/"retrieval-answer",square=True)
    for answered in [False,True]:
        fig,axes=c.plt.subplots(2,1,figsize=(5.5,7.1),layout="constrained")
        pole_sets=[[1j*c.np.sqrt(2),-1j*c.np.sqrt(2)],[-1+1j,-1-1j]]
        for ax,poles,title in zip(axes,pole_sets,["Proportional, K = 2","PD, K = 2"]):
            c.fixed_pole_axes(ax,poles if answered else [],title)
        for suffix in [".pdf",".svg"]:
            fig.savefig(folder/(("pd-answer" if answered else "pd-blank")+suffix))
        c.plt.close(fig)


def build(context,generate_figures=True):
    c=SimpleNamespace(**context)
    if generate_figures:
        make_plot_files(c)
    pages=make_pages(c)
    student=render(c,pages)
    answers=render(c,pages,answered=True)
    c.compile_tex("student-worksheets",student,c.ACTIVITY/f"{c.STEM}.pdf")
    c.compile_tex("instructor-key",answers+appendix(c),c.ACTIVITY/f"{c.STEM}-answers.pdf")
    c.compile_tex("answer-panels",answers,c.HERE/f"{c.STEM}-answers-panels.pdf")
