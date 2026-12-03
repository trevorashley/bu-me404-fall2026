"""Build the 105-minute activity, landscape worksheets, and matching answer panels.

Run from the repository root with MPLCONFIGDIR=/private/tmp/me404-mpl .venv/bin/python.
Prompts are shared by the website and both PDFs. Full derivations remain in the key.
"""
from pathlib import Path
import re
import subprocess
import tempfile
from functools import lru_cache
from worksheet_content import ROUNDS
import worksheet_plots

HERE = Path(__file__).resolve().parent
ACTIVITY = HERE.parent
STEM = 'root-locus-gain-design'
PUBLIC = ACTIVITY/f'{STEM}-figures'
PRIVATE = HERE/'worksheet-figures'
STOP = '**Stop. Review with the class for 1 minute and correct your work before advancing.**'

TABLE_CAPTIONS = {
    (1, 1): 'Characteristic polynomials for proportional and PD control.',
    (1, 5): 'Step-response overshoot at $K=1$.',
    (2, 1): 'Asymptote centroids for the three controller poles.',
    (2, 2): 'Repeated-root candidates and gains for $p=12$.',
    (2, 5): 'Real-axis meeting behavior for each controller pole.',
    (3, 1): 'Branch and endpoint counts for the flexible models.',
    (3, 2): 'Vector angles at the upper flexible pole.',
    (3, 5): 'Stability based on all five poles at each gain.',
    (4, 4): 'Root motion between repeated-root events.',
    (4, 5): 'Repeated-root locations and multiplicities.',
    (5, 5): 'Motor pole real parts and overshoot at two gains.',
    (6, 3): 'Response predictions from the selected pole pair.',
    (6, 5): 'Simulated responses of the pair and complete cubic.',
}
FIGURE_CAPTIONS = {
    1: 'Root-locus diagrams for proportional and PD control.',
    2: 'Lead-controller loci for $p=12$, $9$, and $4$.',
    3: 'Local views of the upper flexible-mode branches.',
    4: 'Fourth-order locus and repeated-root locations.',
    5: 'Motor locus and the specified pole region.',
    6: 'Cubic locus and the $\\zeta=1/2$ damping rays.',
}


def checkpoint_text(text, number, checkpoint):
    """Use the same numbered references in the website and both worksheet PDFs."""
    label = f'{number}.{checkpoint}'
    if re.search(r'^\|', text, re.M):
        caption = f'**Table {label}.** '+TABLE_CAPTIONS[number, checkpoint]+'\n\n'
        text = re.sub(r'(?m)^\|', lambda _: caption+'|', text, count=1)
    references = {
        'on the upper axes': f'on the upper axes in Figure {label}',
        'on the lower axes': f'on the lower axes in Figure {label}',
        'on the noncollocated plot': f'in the noncollocated panel of Figure {label}',
        'on the supplied locus': f'on the supplied locus in Figure {label}',
        'on the plot': f'in Figure {label}',
    }
    for old, new in references.items():
        text = text.replace(old, new)
    return text


def figure_caption(number, checkpoint, answered=False):
    description = FIGURE_CAPTIONS[number]
    if checkpoint == 5 and answered and number in [1, 5, 6]:
        description = {
            1: 'PD and no-zero step responses at $K=1$.',
            5: 'Motor step responses at $K=1$ and $K=5$.',
            6: 'Step responses of the pair and complete cubic.',
        }[number]
    return f'**Figure {number}.{checkpoint}.** '+description

INTRO = r"""# Root locus: read, predict, and check

[Download the landscape worksheet (PDF)](root-locus-gain-design.pdf)

**ME404 individual activity | 105 minutes (one full lecture)**

Use root loci to determine what an adjustable gain can accomplish and when a controller change is needed.

The six rounds connect pole locations to stability, transient response, and tracking accuracy.

Check every closed-loop pole and the complete response before accepting a gain.

Work individually with a stylus or pencil and a calculator.

The instructor runs the MATLAB demonstrations.

Use a second color for corrections, and keep your named worksheet with all six rounds and four exit responses.

Each round opens with a 1-minute introduction to its context, tasks, and learning objectives.

It closes with a 1-minute regroup that connects the results to another concept or a mechanical application.

These two pages have no written-response prompts.

Each checkpoint has fill-in-the-blank prompts and space for calculations.

Work individually for 2 minutes.

Review the first three checkpoints for 1 minute each, and review the fourth during the instructor demonstration.

Correct your work in a second color.

The next checkpoint includes the corrected plot from the preceding steps, so add only the features requested at the current checkpoint.

Some pages provide model or response formulas instead of a plot.

## Follow the 105-minute schedule

The opening 5 minutes introduce the procedure and review the toolkit.

Keep the toolkit available as a reference.

Table 0.1 gives the repeated 15-minute sequence, and Table 0.2 shows the full lecture schedule.

**Table 0.1.** Work and review intervals within each round.

| Within the round | Activity |
|---|---|
| 0–1 min | Introduction: context, tasks, and learning objectives |
| 1–3 min | Checkpoint 1: individual work |
| 3–4 min | Class review and correction |
| 4–6 min | Checkpoint 2: individual work |
| 6–7 min | Class review and correction |
| 7–9 min | Checkpoint 3: individual work |
| 9–10 min | Class review and correction |
| 10–12 min | Checkpoint 4: individual work |
| 12–14 min | Review checkpoint 4 during the instructor's MATLAB demonstration |
| 14–15 min | Regroup: results and connections |

**Table 0.2.** Schedule for the 105-minute lecture.

| Elapsed lecture time | Task |
|---|---|
| 0–5 min | Prepare and review the toolkit |
| 5–20 min | 1. A controller zero supplies damping |
| 20–35 min | 2. An added controller pole |
| 35–50 min | 3. Flexible modes and sensor location |
| 50–65 min | 4. Multiple roots off the real axis |
| 65–80 min | 5. Motor gain and a performance target |
| 80–95 min | 6. Cubic gain, complete response, and tracking |
| 95–103 min | Four exit responses, 2 minutes each |
| 103–105 min | Final class review and corrections |

The schedule totals $5+6(1+3\times(2+1)+2+2+1)+4\times2+2=105$ minutes.

Supplied intermediate calculations keep each checkpoint focused on one task.

Complete the optional derivations after class.
"""

ASSUMPTIONS = r"""All rounds use linear, continuous-time models with negative unity feedback and normalized signals. Forced responses assume zero initial conditions. Time is in seconds, and pole coordinates are in $\mathrm{s}^{-1}$.

For each locus, $K\ge0$ varies while all other parameters remain fixed. Select a positive operating gain and check stability. At $K=0$, retain the full characteristic polynomial before cancellation. Zero gain is a locus endpoint, but these integrator plants are not asymptotically stable there.

Write $L=KL_0=KB/A$, with gain excluded from $L_0$. The polynomials $A$ and $B$ have no common factor, and $L_0$ has a positive leading coefficient. Then

$$P(s)=A(s)+KB(s),\qquad \mathcal T(s)=\frac{KB(s)}{A(s)+KB(s)}.$$

For a point away from poles and zeros, first confirm

$$\arg L_0(s)=(2\ell+1)180^\circ,$$

then use $K=1/|L_0(s)|$. Equivalently, $K=-A(s)/B(s)$ must be real and positive.

**Plot legend:** crosses mark open-loop poles, circles mark finite zeros, and open squares mark closed-loop poles at a specified gain. Count repeated roots separately. Arrows show increasing $K$, and dashed lines mark asymptotes. Nonreal roots occur in conjugate pairs."""

GEOMETRY = r"""Use these rules to construct the locus from its fixed open-loop poles and zeros.

- $n$ branches start at the $n$ poles. They end at $m$ finite zeros and $n-m$ infinite endpoints.
- A real-axis point is on the locus when an odd number of real poles and zeros lies to its right, counting multiplicity.
- Asymptotes, when $n>m$:

$$\sigma_a=\frac{\sum p_i-\sum z_i}{n-m},\qquad
\theta_\ell=\frac{(2\ell+1)180^\circ}{n-m}.$$

- At a simple pole $p_i$, measure vectors from the other poles and zeros to $p_i$:

$$\phi=180^\circ+\sum_j\arg(p_i-z_j)-\sum_{k\ne i}\arg(p_i-p_k).$$

Use the correct quadrant, $\arg(x+jy)=\operatorname{atan2}(y,x)$. At a repeated starting pole, use the local characteristic equation instead.

- A repeated closed-loop root satisfies $P=0$ and $P_s=\partial P/\partial s=0$. Where $B\ne0$, find candidates from $d(-A/B)/ds=0$. Keep candidates with a real positive gain on the locus, and verify multiplicity by substituting into $P$.

A breakaway occurs when roots leave the real axis. A break-in occurs when roots return to it."""

RESPONSE = r"""For $s=-\sigma+j\omega_d$, $\sigma>0$,

$$\omega_n=\sqrt{\sigma^2+\omega_d^2},\qquad\zeta=\sigma/\omega_n.$$

The damping ray makes angle $\cos^{-1}\zeta$ with the negative real axis. For the standard second-order model without finite zeros,

$$\mathcal T_2=\frac{\omega_n^2}{s^2+2\zeta\omega_ns+\omega_n^2},$$
$$M_p=e^{-\pi\zeta/\sqrt{1-\zeta^2}},\qquad0<\zeta<1.$$

$M_p$ is fractional overshoot. Multiply by 100 for percent overshoot. Use $t_s\approx4.6/\sigma$ to estimate 1% settling time and $t_r\approx1.8/\omega_n$ to estimate 10–90% rise time at moderate damping. Extra poles or zeros require a complete-response check.

Settling time is the last entry into the $\pm1\%$ band about the final value. Set MATLAB's settling threshold to 1% because its default is 2%.

For a stable Type 1 unity-feedback loop, which has one uncanceled integrator,

$$K_v=\lim_{s\to0}sL(s),\qquad e_{ss,\rm ramp}=1/K_v,$$

for a unit-slope ramp. The unit-step steady-state error is zero. Check stability before using these final-value results."""

EXIT_LEFT = r"""**1. A zero changed the conclusion (95–97 min).**

In Round ___, adding the zero(s) changed ___ .

My evidence is ___ .

Explain using a pole direction or a response measurement.

**2. Magnitude is not enough (97–99 min).**

For the motor's trial point $-2+2j$, the signed required gain was ___ .

It failed the ___ condition.

Taking a magnitude cannot fix this because ___ ."""

EXIT_RIGHT = r"""**3. One gain sets all modes (99–101 min).**

The selected pole or pair is not the whole design.

In Round ___, checking the other poles or the full response showed ___ .

**4. Choose what the controller must change (101–103 min).**

The motor's transient conflict motivates ___ or ___ .

The cubic's tracking conflict motivates ___ or ___ .

After either change, I would verify ___ .

**Final class review (103–105 min):** correct your answers in a second color.

Keep all round pages, observations, and exit responses with your name."""

EXIT_ANSWERS = [r"""**1.** Accept an example supported by the worksheet.

The PD zero supplies damping but increases overshoot relative to a no-zero system with the same poles.

The flexible-mode zeros reverse the departure direction.

**2.** The signed gain $2+6j$ is not real and positive, so the angle condition fails.

A positive scalar changes magnitude but cannot supply the missing phase.""", r"""**3.** One gain fixes the entire root set.

Accept the flexible-mode instability, the cubic's third-pole effect, or the PD zero's effect on overshoot as evidence that every pole and the complete response must be checked.

**4.** PD or lead control can reshape the locus to meet transient requirements.

Lag or PI control can improve low-frequency tracking accuracy.

Check stability, added modes, complete responses, slow tails, tracking error, control effort, and noise sensitivity."""
]

SOURCES = r"""## Sources and further reading

Rounds 1–4 adapt Franklin, Powell, and Emami-Naeini (FPE), *Feedback Control of Dynamic Systems*, 8th edition, §5.3, Examples 5.3–5.10, checked against the 7th edition, §5.3, pp. 252–264. The motor uses the normalized model from FPE Example 5.1. The cubic is a course example.

Nise, *Control Systems Engineering*, 7th edition, §§8.6–8.7, supports gain selection and verification of higher-order responses. Use the calculated vector angles and exact repeated-root factorizations when approximate readings from a reference figure differ.

For more explanation, see [Root Locus I](../book-notes/root-locus-construction_student.md), [Root Locus II](../book-notes/root-locus-gain-design_student.md), [Root Locus III: PD and Lead](../book-notes/root-locus-lead-pd_student.md), and [Root Locus IV: Lag and PI](../book-notes/root-locus-lag-pi_student.md).

## Optional work after class

The following extensions develop the calculations supplied during class. They are outside the 105-minute schedule.

- Round 1: separate real and imaginary parts of $s^2+Ks+K=0$ and derive the circular locus.
- Round 2: derive the stationary-gain equation and use its discriminant to locate the transition at $p=9$ for $p>1$.
- Round 4: derive the local departure directions from each repeated root, then show that the outgoing curves satisfy $y^2-(x+1)^2=3/2$.
- Round 6: could proportional control achieve unit-ramp error at most $0.1$ while retaining stability?

### Repeat a MATLAB demonstration

The [MATLAB demonstration helper](root_locus_check.m) requires Control System Toolbox. Download it into MATLAB's Current Folder, and run `which root_locus_check` and `ver('control')` to confirm that the file and toolbox are available.

Use the gain calculated in the corresponding round when calling `root_locus_check(1,K)`, `root_locus_check(4,K)`, `root_locus_check(5,K)`, or `result = root_locus_check(6,K)`. Rounds 2 and 3 can be run without a gain argument using `root_locus_check(2)` and `root_locus_check(3)`.

The helper uses a 1% settling band and a default simulation duration of 30 s. It reports `NaN` for unverified metrics when the response has not settled. For the slow stable cubic at the gain required by the accuracy bound, extend the duration with `root_locus_check(6,40,120)`. Inspect the resulting response, and extend the simulation if necessary. A finite simulation cannot rule out every later departure from the settling band. Do not assign settling metrics to unstable cases.
"""

PREAMBLE = r"""\documentclass[11pt,letterpaper,landscape]{article}
\usepackage[margin=0.45in]{geometry}
\usepackage{fontspec,amsmath,amssymb,graphicx,booktabs,longtable,array,calc,enumitem,xcolor,fancyhdr,titlesec,float,needspace}
\setmainfont{Arial}
\setlength{\parindent}{0pt}\setlength{\parskip}{5pt}
\setlength{\tabcolsep}{3pt}\renewcommand{\arraystretch}{1.35}
\setlist{leftmargin=1.4em,itemsep=5pt,topsep=4pt}
\setlength{\emergencystretch}{2em}
\setlength{\abovedisplayskip}{7pt}\setlength{\belowdisplayskip}{7pt}
\titlespacing*{\section}{0pt}{6pt}{5pt}
\titlespacing*{\subsection}{0pt}{6pt}{4pt}
\setcounter{secnumdepth}{0}
\providecommand{\tightlist}{}\providecommand{\pandocbounded}[1]{#1}
\newsavebox{\measurecolumn}
\usepackage[hidelinks]{hyperref}
\pagestyle{fancy}\fancyhf{}\renewcommand{\headrulewidth}{0pt}
\fancyfoot[L]{\small ME404 | Root locus: read, predict, and check}
\fancyfoot[R]{\small\thepage}
\setlength{\headheight}{0pt}\setlength{\footskip}{18pt}
\begin{document}
"""


@lru_cache(None)
def tex(markdown):
    markdown = blanks(markdown)
    result = subprocess.run(['pandoc', '-f', 'markdown+tex_math_dollars', '-t', 'latex',
                             '--syntax-highlighting=none'], input=markdown,
                            capture_output=True, text=True, check=True).stdout
    return result.replace(r'\def\LTcaptype{none}', '')


def blanks(markdown):
    """Give handwriting answers usable width in both published formats."""
    for phrase in ['Both poles: ___', 'Both selected poles are ___',
                   'List all four roots, counting repeats: ___',
                   'finite zero: ___']:
        markdown = markdown.replace(phrase, phrase.replace('___', r'$\underline{\hspace{1.6in}}$'))
    return re.sub(r'(?<!_)___(?!_)', lambda _: r'$\underline{\hspace{0.65in}}$', markdown)


def guide_text(round_data, kind):
    """Build read-only round pages for both PDFs and the course website."""
    if kind == 'introduction':
        left = '**What this round is about**\n\n'+round_data['title']+'\n\n'+round_data['model']
        tasks = '\n'.join(f'{i}. {task}' for i, task in enumerate(round_data['tasks'], 1))
        objectives = '\n'.join('- '+objective for objective in round_data['objectives'])
        right = '**Tasks**\n\n'+tasks+'\n\n**Learning objectives**\n\nBy the end of this round, you should be able to:\n\n'+objectives
    else:
        left = '**What you accomplished**\n\n'+'\n'.join(
            '- '+item.replace('\n', '\\\n  ') for item in round_data['accomplishments'])
        right = '**Why it matters**\n\n'+round_data['connection']+'\n\n**Connection to what follows**\n\n'+round_data['bridge']
    return left, right


def guide_page(number, round_data, kind):
    left, right = guide_text(round_data, kind)
    begin = 5+(number-1)*15+(14 if kind == 'regroup' else 0)
    return dict(kind='guide', title=f'Round {number}. {kind.capitalize()}',
                subtitle=f'Class {kind}: 1 min | {begin}–{begin+1} min',
                student=left, right_student=right,
                status=('Use these objectives to guide the next four checkpoints.' if kind == 'introduction'
                        else 'Carry these connections into the next task.'))


def pages():
    schedule = '| Elapsed time (min) | Task |\n|---|---|\n| 0–5 | Prepare and review toolkit |\n'
    short = ['Controller zero', 'Added controller pole', 'Flexible modes',
             'Complex repeated roots', 'Motor performance target', 'Cubic gain and tracking']
    for n, title in enumerate(short):
        schedule += f'| {5+15*n}–{20+15*n} | {n+1}. {title} |\n'
    schedule += '| 95–103 | Four exit responses, 2 min each |\n| 103–105 | Final review and correction |'
    pp = [dict(title='Root locus: read, predict, and check', subtitle='Prepare | 0–5 min',
               student=r"""Use root loci to determine what an adjustable gain can accomplish and when a controller change is needed.

Check every closed-loop pole and the complete response before accepting a gain.

Work individually with a stylus or pencil and a calculator.

The instructor runs MATLAB.

Use a second color for corrections.

Name: $\underline{\hspace{2.6in}}$

**Each 15-minute round**

1. Begin with a 1-minute introduction to the context, tasks, and learning objectives.
2. Work for 2 minutes on each of four checkpoints.\
   Review the first three for 1 minute each.
3. Review checkpoint 4 during the 2-minute MATLAB demonstration.
4. Use the final 1 minute to regroup around the results and their connections.

The introduction and regroup pages have no written-response prompts.""",
               right_student='**Table 0.2.** Schedule for the 105-minute lecture.\n\n'+schedule+
               '\n\n$5+6(1+3\\times3+2+2+1)+10=105$ minutes.\n\n**Using your worksheet**\n\nKeep all six annotated rounds and four exit responses.\n\nCorrect your work before advancing.\n\nThe next plot includes the preceding steps\' answers, so add only the features requested at the current checkpoint.\n\nModels and intermediate calculations are supplied where needed so you can focus on one decision at a time.',
               status='Follow Table 0.2. Review the toolkit on the next page during the opening 5 minutes.'),
          dict(kind='reference', title='Toolkit: assumptions and checks', subtitle='Reference | included in the opening 0–5 min',
               student=ASSUMPTIONS,
               right_student=RESPONSE,
               status='Use the formulas supplied at each checkpoint. The website also provides the construction rules.')]
    for number, r in enumerate(ROUNDS, 1):
        pp.append(guide_page(number, r, 'introduction'))
        for i, st in enumerate(r['steps']):
            begin = 5+(number-1)*15+(12 if i == 4 else 1+3*i)
            p = dict(st)
            p.update(kind='checkpoint', round_number=number, checkpoint=i+1)
            p['student'] = checkpoint_text(p['student'], number, i+1)
            p['answer'] = checkpoint_text(p['answer'], number, i+1)
            p['student_caption'] = figure_caption(number, i+1)
            p['answer_caption'] = figure_caption(number, i+1, answered=True)
            p['title'] = f'Round {number}. '+st['title']
            p['subtitle'] = (f'Checkpoint 4 review and instructor demonstration: 2 min | {begin}–{begin+2} min'
                             if i == 4 else
                             f'Checkpoint 4: work 2 min; review during the demonstration | {begin}–{begin+2} min'
                             if i == 3 else
                             f'Checkpoint {i+1}: work 2 min + review 1 min | {begin}–{begin+3} min')
            if i == 4:
                p['answer'] = '**First, confirm the checkpoint 4 answer on the preceding panel.**\n\n'+p['answer']
            p.setdefault('student_plot', PUBLIC/f'round-{number}-stage-{min(i, 4)}.pdf')
            p.setdefault('answer_plot', PUBLIC/f'round-{number}-stage-{min(i+1, 4)}.pdf')
            if st.get('response'):
                p['answer_plot'] = PRIVATE/f'round-{number}-response.pdf'
            p['status'] = ('Proceed to the regroup page for the final 1 minute of this round.' if i == 4 else
                           'Stop after 2 minutes. Review this prediction during the instructor demonstration.' if i == 3 else
                           'Stop after 2 minutes. Review with the class for 1 minute and correct before advancing.')
            pp.append(p)
        pp.append(guide_page(number, r, 'regroup'))
    pp.append(dict(kind='exit', title='Synthesis: four individual exit responses',
                   subtitle='2 min per response + 2 min final review | 95–105 min',
                   student=EXIT_LEFT, right_student=EXIT_RIGHT,
                   answer=EXIT_ANSWERS[0], right_answer=EXIT_ANSWERS[1],
                   status='Support each response with evidence from your worksheet. Keep your corrections and all six rounds.'))
    assert len(pp) == 45
    return pp


def render(pp, answered=False):
    body = PREAMBLE+r'\fancyfoot[C]{\small '+('Instructor key' if answered else 'Student worksheet')+'}'
    body += r'\hypersetup{pdftitle={ME404 Root locus: read, predict, and check},pdfauthor={ME404}}'
    for index, p in enumerate(pp):
        if index:
            body += r'\newpage'
        body += r'\pdfbookmark[0]{'+p['title']+'}{page-'+str(index+1)+'}'
        body += r'{\fontsize{17}{20}\selectfont\bfseries '+p['title']+r'\par}'
        body += r'{\fontsize{12}{15}\selectfont '+p['subtitle']+r'\par}\vspace{0.1in}'
        left = tex(p.get('answer', p['student']) if answered else p['student'])
        if not answered and p.get('kind') == 'exit':
            first, second = p['student'].split('**2.', 1)
            left = tex(first)+r'\par\vspace{1.15in}'+tex('**2.'+second)
        if not answered and p.get('kind') == 'checkpoint':
            left += r'\par\medskip\textbf{Work / reason for a correction:}\par'
        right_text = p.get('right_answer', p.get('right_student')) if answered else p.get('right_student')
        graph = p.get('answer_plot' if answered else 'student_plot')
        caption = ('Current checkpoint completed.' if answered else
                   'Supplied locus: add the selected poles.' if (p.get('round_number'), p.get('checkpoint')) == (6, 1) else
                   'Blank axes: add the current step.' if p.get('checkpoint') == 1 else
                   'Corrected geometry from preceding steps. Add this step only.')
        right = tex(right_text) if right_text else (
            tex(p['answer_caption' if answered else 'student_caption'])+
            r'{\small '+caption+r'\par}\smallskip'
            r'\centering\includegraphics[width=\linewidth,height=5.35in,keepaspectratio]{'+str(graph)+'}')
        if not answered and p.get('kind') == 'exit':
            first, second = right_text.split('**4.', 1)
            right = tex(first)+r'\par\vspace{1.15in}'+tex('**4.'+second)
        for col, (content, width) in enumerate([(left, '.47'), (right, '.50')]):
            if p.get('kind') == 'guide':
                font = r'\fontsize{13}{17}\selectfont\raggedright\setlength{\parskip}{9pt} '
            elif p.get('kind') == 'reference':
                font = r'\fontsize{11.5}{14.4}\selectfont\raggedright\setlength{\parskip}{4pt} '
            elif col == 1 and not right_text:
                font = r'\fontsize{11.5}{14.4}\selectfont '
            else:
                font = r'\fontsize{11.5}{15.5}\selectfont\raggedright\setlength{\parskip}{6pt} '
            body += r'\sbox{\measurecolumn}{\begin{minipage}[t]{'+width+r'\linewidth}\vspace{0pt}'+font+content+r'\end{minipage}}'
            body += r'\ifdim\dimexpr\ht\measurecolumn+\dp\measurecolumn\relax>6.15in'
            body += r'\PackageError{worksheet}{Column overflow on page '+str(index+1)+' col '+str(col)+r'}{Shorten text.}\fi'
            body += r'\noindent\begin{minipage}[t][6.15in][t]{'+width+r'\linewidth}\vspace{0pt}'+font+content
            if p.get('kind') != 'guide' and (col == 0 or right_text):
                body += r'\vfill\textcolor{gray}{\rule{\linewidth}{0.3pt}}'
            body += r'\end{minipage}'+(r'\hfill' if col == 0 else '')
        body += r'\par\vspace{0.07in}{\small\textbf{'+p['status']+'}}'
    return body


def compile_pdf(name, body, destination):
    work = Path(tempfile.mkdtemp(prefix='me404-read-predict-'))
    source = work/f'{name}.tex'
    source.write_text(body+r'\end{document}'+'\n')
    for _ in range(2):
        result = subprocess.run(['xelatex', '-interaction=nonstopmode', '-halt-on-error',
                                 '-output-directory', str(work), str(source)],
                                cwd=ACTIVITY, capture_output=True, text=True)
        if result.returncode:
            raise RuntimeError(result.stdout[-7000:])
    log = (work/f'{name}.log').read_text()
    if 'Overfull' in log or 'Missing character' in log:
        raise RuntimeError(f'Inspect layout warnings in {work}/{name}.log')
    destination.write_bytes((work/f'{name}.pdf').read_bytes())
    print('Wrote', destination.relative_to(ACTIVITY), flush=True)


def markdown():
    parts = [INTRO, '## Assumptions and hand-work toolkit\n\n'+ASSUMPTIONS,
             '### Locus geometry\n\n'+GEOMETRY, '### Response and tracking\n\n'+RESPONSE]
    for number, r in enumerate(ROUNDS, 1):
        parts.append(f"## Round {number}. {r['title']}")
        left, right = guide_text(r, 'introduction')
        parts.append('### Introduction (1 minute)\n\n'+left+'\n\n'+right)
        for i, st in enumerate(r['steps']):
            prefix = 'Instructor check' if i == 4 else f'Checkpoint {i+1}'
            timing = ('2-minute demonstration, including checkpoint 4 review' if i == 4 else
                      '2 minutes; review during the demonstration' if i == 3 else '2 minutes + 1-minute review')
            parts.append(f"### {prefix}. {st['title']} ({timing})\n\n"+checkpoint_text(st['student'], number, i+1))
            if st.get('right_student'):
                parts.append(st['right_student'])
            else:
                caption = figure_caption(number, i+1)
                alt = caption.replace('**', '').replace('$', '').replace(r'\zeta', 'zeta')
                alt += ' Add only the current checkpoint to the supplied geometry.'
                parts.append(f'![{alt}]({STEM}-figures/round-{number}-stage-{min(i,4)}.svg)\n\n'+caption)
            parts.append(STOP if i < 3 else
                         '**Stop after 2 minutes. Review this prediction during the instructor demonstration.**' if i == 3 else
                         '**Proceed to the regroup page for the final 1 minute of this round.**')
        left, right = guide_text(r, 'regroup')
        parts.append('### Regroup (1 minute)\n\n'+left+'\n\n'+right)
    parts.extend(['## Synthesis and exit responses (95–105 minutes)', EXIT_LEFT, EXIT_RIGHT, SOURCES])
    (ACTIVITY/f'{STEM}.md').write_text(blanks('\n\n'.join(parts)).rstrip()+'\n')


def appendix():
    content = (ACTIVITY/f'{STEM}-answers.md').read_text()
    panel_figures = {
        'round-1-1': '1.4', 'round-1-2': '1.5', 'round-2-1': '2.5',
        'round-3-1': '3.5', 'round-4-1': '4.5', 'round-5-1': '5.4',
        'round-5-2': '5.5', 'round-6-1': '6.4', 'round-6-2': '6.5',
    }
    def panel_reference(match):
        figure = panel_figures[Path(match.group(1)).stem]
        return f'See Figure {figure} in the matching answer panels for the corresponding plot.'
    # The matching panels already contain these plots. Give a numbered reference
    # in the appendix while retaining the MATLAB figures in the Markdown key.
    content = re.sub(r'!\[[^\]]*\]\(([^)]+)\)\n\n\*\*Figure A\.\d+\.\*\*[^\n]*',
                     panel_reference, content)
    # The full instructor Markdown stays the source of complete derivations.
    body = r'\clearpage\fancyfoot[C]{\small Full derivations}\fontsize{11}{14}\selectfont'
    body += r'\section*{Instructor appendix: complete derivations and facilitation}'
    rendered = tex(content)
    rendered = rendered.replace(r'\textbf{Table A.3.}',
                                r'\Needspace{2.6in}\textbf{Table A.3.}')
    rendered = rendered.replace(r'\subsection{Synthesis: suggested exit answers}',
                                r'\clearpage\subsection{Synthesis: suggested exit answers}')
    body += rendered
    return body


def main():
    PUBLIC.mkdir(exist_ok=True); PRIVATE.mkdir(exist_ok=True)
    for number in range(1, 7):
        for stage in range(5):
            worksheet_plots.draw_round(number, stage, PUBLIC/f'round-{number}-stage-{stage}')
    for number in [1, 5, 6]:
        worksheet_plots.draw_response(number, PRIVATE/f'round-{number}-response')
    markdown()
    pp = pages()
    compile_pdf('student', render(pp), ACTIVITY/f'{STEM}.pdf')
    answer_body = render(pp, answered=True)
    compile_pdf('answer-panels', answer_body, HERE/f'{STEM}-answers-panels.pdf')
    compile_pdf('instructor', answer_body+appendix(), ACTIVITY/f'{STEM}-answers.pdf')


if __name__ == '__main__':
    main()
