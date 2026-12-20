#!/usr/bin/env python3
"""Build the two GapTheo LaTeX sources from result-bound structured prose."""
from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
FIG = "../shared/figures"
REPORT_TITLE = "GapTheo: Exact uncertainty cells and reproducible certificates for finite circle rotations"
METHOD_TITLE = "Local exact uncertainty cells reduce Farey candidate inspection in finite circle rotations"

METHODS = [
    ("Sorted orbit and cyclic gaps", "method-sorted", "fractional parts are normalized, stably sorted, and closed with the wrap interval", "the ordered points, every raw gap, and the unit-sum residual", "an explicitly finite point count and a declared phase", "pipeline.gaptheo.model.gap_partition", "sorting dominates at order N log N", "hand-computed small orbits and exact rational boundary fixtures", "a binary floating input cannot prove irrationality", r"x_n=\{n\alpha+\phi\}", r"\Delta_i=x_{(i+1)\bmod N}-x_{(i)}+\mathbf 1_{i=N-1}"),
    ("Gap multiplicity grouping", "method-grouping", "raw positive arc lengths are grouped only after geometry has been retained", "representative lengths, multiplicities, and additive residuals", "a documented absolute tolerance applied after sorting", "pipeline.gaptheo.model.gap_partition", "the post-sort scan is linear in N", "tolerance sweeps around near-rational cases", "two genuinely distinct gaps may coalesce at an overly large tolerance", r"g_i\sim_\tau g_j\Longleftrightarrow |g_i-g_j|<\tau", r"R_\Delta=\left|1-\sum_{i=0}^{N-1}\Delta_i\right|"),
    ("Farey-neighbor prediction", "method-farey", "neighboring reduced fractions bracket the selected rotation number at the finite order", "the left and right neighbors and their determinant", "the rotation lane and one fixed point-count convention", "pipeline.gaptheo.model.farey_bracket", "denominator search is bounded by the selected finite order", "agreement with direct gaps on eligible irrational declarations", "a rational boundary needs an explicit boundary status", r"\frac ab<\alpha<\frac cd,\qquad bc-ad=1", r"\lambda_L=b\alpha-a,\qquad \lambda_R=c-d\alpha"),
    ("Continued-fraction convergents", "method-cf", "Euclidean quotients provide a nested approximation history for the chosen number", "convergents, denominator scales, and absolute errors", "a finite expansion limit and a numeric alpha", "pipeline.gaptheo.model.continued_fraction", "the Euclidean recurrence is logarithmic in denominator size for rational input", "known expansions for quadratic irrational examples", "finite decimals terminate and cannot certify an infinite irrational expansion", r"\alpha=[a_0;a_1,a_2,\ldots]", r"p_k=a_kp_{k-1}+p_{k-2},\quad q_k=a_kq_{k-1}+q_{k-2}"),
    ("Target-interval return gaps", "method-return", "indices whose orbit points enter a half-open target interval are selected before differences are formed", "visit indices and integer return jumps", "a visible target width beta and strict upper boundary", "pipeline.gaptheo.model.dual_return_gaps", "one orbit scan and one linear difference pass", "direct enumeration of visits for fixed fixtures", "return jumps are index units and must not be read as arc lengths", r"V_\beta=\{n: \{n\alpha+\phi\}\in[0,\beta)\}", r"r_j=v_{j+1}-v_j"),
    ("Farthest-point allocation", "method-farthest", "the next point bisects a currently largest empty circular arc with deterministic ties", "the chosen parent arc and two child arcs", "a geometric allocation contrast rather than a rotation", "pipeline.gaptheo.model.certificate", "a direct implementation sorts after each insertion", "replay equality and maximum-empty-arc checks", "its regular spacing is not evidence about the rotation theorem", r"x_{n+1}=\operatorname*{argmax}_{x\in\mathbb T}\min_{j\le n}d_\mathbb T(x,x_j)", r"\Delta_{\mathrm{left}}+\Delta_{\mathrm{right}}=\Delta_{\mathrm{parent}}"),
    ("Seeded random allocation", "method-random", "a recorded pseudorandom seed produces a reproducible negative control", "sampled points, gaps, and the seed provenance", "the named generator and unchanged seed", "pipeline.gaptheo.model.certificate", "sampling is linear and sorting is N log N", "byte-identical replay for repeated seeds", "the sample has no modular-rotation recurrence", r"x_n=U_n(s),\qquad U_n(s)\in[0,1)", r"\widehat D_N^*=\max_i\max\left(\frac{i}{N}-x_{(i)},x_{(i)}-\frac{i-1}{N}\right)"),
    ("Anchored allocation", "method-anchored", "declared anchor points are placed before deterministic largest-gap bisection", "anchor provenance, insertion order, and resulting gaps", "a fixed anchor count and deterministic tie policy", "pipeline.gaptheo.model.certificate", "the same repeated-sort bound as farthest placement", "anchor-preservation and replay tests", "anchors impose geometry that the rotation hypothesis does not supply", r"A_m=\{j/m:0\le j<m\}", r"X_N=A_m\cup\{y_m,\ldots,y_{N-1}\}"),
    ("Cyclic gap word", "method-word", "ordered gap classes are encoded as symbols without discarding circular adjacency", "a cyclic word, class map, and local symmetry probes", "the grouping tolerance and a selected anchor", "pipeline.gaptheo.model.certificate", "encoding is linear after gap grouping", "rotation-invariant word comparisons on shifted phases", "the inspector does not implement a complete combinatorial classification", r"w_i=\kappa(\Delta_i)\in\{A,B,C\}", r"w\equiv \sigma^j(w)\quad\text{under a cyclic change of origin}"),
    ("Finite connectivity filtration", "method-topology", "nearest-neighbor circle edges enter a threshold graph in gap-length order", "component counts and finite zero-dimensional merge thresholds", "the intrinsic circle metric and finite sample", "pipeline.gaptheo.model.certificate", "sorting the N edge weights costs N log N", "comparison with the circle minimum-spanning-tree identity", "the construction is not a general persistent-homology engine", r"G_\varepsilon=(X,\{(i,j):d_\mathbb T(x_i,x_j)\le\varepsilon\})", r"\beta_0(\varepsilon)=N-\#\{e\in T:w(e)\le\varepsilon\}"),
    ("Lattice and interval-exchange lenses", "method-lattice", "integer approximation vectors and the two-interval exchange present related geometry beside the direct certificate", "active vectors, exchange intervals, and their labels", "the interpretation remains linked to one selected rotation", "frontend/src/core/gapEngine.ts", "the displayed finite vector range is bounded by N", "cross-checks against the Farey and direct lanes", "the diagrams are explanatory and do not replace the finite oracle", r"\Lambda_\alpha=\{(q,q\alpha-p):p,q\in\mathbb Z\}", r"T_\alpha(x)=x+\alpha\pmod 1"),
    ("Two-frequency torus contrast", "method-torus", "a Kronecker sequence on the square torus exposes a distinct higher-dimensional distance problem", "periodic Euclidean nearest-neighbor distances", "two declared frequencies and finite N", "frontend/src/core/gapEngine.ts", "the direct all-pairs comparison is quadratic in N", "periodic-distance symmetry and replay checks", "one-dimensional three-gap bounds do not transfer to this display", r"z_n=(\{n\alpha\},\{n\beta\})\in\mathbb T^2", r"d_{\mathbb T^2}(x,y)^2=\sum_{k=1}^2\min(|x_k-y_k|,1-|x_k-y_k|)^2"),
    ("Adaptive Exact Gap Cells", "method-exact", "a rational uncertainty interval is cut only at finite-order events found inside the request", "event cuts, open cells, exact orderings, affine gaps, and work counters", "rational endpoints, N at most 512 in the reference lane, and a cell limit", "pipeline.gaptheo.interval_cells.interval_certificate", "the local scan visits N-1 denominators and candidates proportional to interval width", "exact probes, full-atlas parity, browser BigInt parity, and the frozen comparison", "the measured reduction is scoped to narrow synthetic intervals and is not an asymptotic theorem", r"E_N([\ell,u])=\{p/q\in[\ell,u]:1\le q<N,\gcd(p,q)=1\}", r"\Delta_i(\alpha)=s_i\alpha+t_i,\qquad \sum_i s_i=0,\quad\sum_i t_i=1"),
]

REFERENCES = [
    ("sos1958", "V. T. Sos, On the distribution mod 1 of the sequence n alpha, Annales Universitatis Scientiarum Budapestinensis, 1958."),
    ("suranyi1958", "J. Suranyi, Uber die Anordnung der Vielfachen einer reellen Zahl mod 1, Annales Universitatis Scientiarum Budapestinensis, 1958."),
    ("swierczkowski1958", "S. Swierczkowski, On successive settings of an arc on the circumference of a circle, Fundamenta Mathematicae, 1958."),
    ("slater1967", "N. B. Slater, Gaps and steps for the sequence n theta mod 1, Proceedings of the Cambridge Philosophical Society, 1967."),
    ("ravenstein1988", "T. Ravenstein, The three gap theorem, Journal of the Australian Mathematical Society Series A, 1988."),
    ("alessandri1998", "V. Alessandri and V. Berthe, Three distance theorems and combinatorics on words, L'Enseignement Mathematique, 1998."),
    ("hamada2023", "T. Hamada, A concise geometric proof of the three distance theorem, arXiv:2308.11999, 2023."),
    ("shutov2014", "A. V. Shutov, Farey permutations and the three distance theorem, Chebyshevskii Sbornik, 2014."),
    ("liechty2022", "K. Liechty and T. K. Petersen, On the distribution of Sos permutations, Journal of Combinatorial Theory Series A, 2022."),
    ("mayero2000", "M. Mayero, The three gap theorem in Coq, formal development and documentation, 2000."),
    ("vandoorn2024", "F. van Doorn, Three Gap Theorem, Lean formalization repository, 2024."),
    ("marklof2017", "J. Marklof and A. Strombergsson, The three gap theorem and the space of lattices, American Mathematical Monthly, 2017."),
    ("taha2018", "A. Taha, The three gap theorem, interval exchange transformations, and zippered rectangles, 2018."),
    ("haynes2020", "A. Haynes and J. Marklof, A five distance theorem for Kronecker sequences, International Mathematics Research Notices, 2020."),
    ("berthe2015", "V. Berthe and D. H. Kim, Some constructions for the higher-dimensional three-distance theorem, 2015."),
    ("dasgupta2023", "A. Dasgupta and D. Roeder, Symmetries of the three-gap theorem, American Mathematical Monthly, 2023."),
    ("suarez2026", "L. Suarez Salas and J. A. Perea, Estimation of persistence diagrams via the three gap theorem, arXiv:2603.04570, 2026."),
    ("shewchuk1997", "J. R. Shewchuk, Adaptive precision floating-point arithmetic and fast robust geometric predicates, Discrete and Computational Geometry, 1997."),
    ("flint2026", "FLINT developers, Continued fractions and Farey neighbors, FLINT documentation, 2026."),
    ("khinchin1964", "A. Ya. Khinchin, Continued Fractions, University of Chicago Press, 1964."),
    ("hardy2008", "G. H. Hardy and E. M. Wright, An Introduction to the Theory of Numbers, sixth edition, Oxford University Press, 2008."),
    ("graham1994", "R. Graham, D. Knuth, and O. Patashnik, Concrete Mathematics, second edition, Addison-Wesley, 1994."),
    ("brent2010", "R. Brent and P. Zimmermann, Modern Computer Arithmetic, Cambridge University Press, 2010."),
    ("moore1966", "R. E. Moore, Interval Analysis, Prentice-Hall, 1966."),
    ("tucker2011", "W. Tucker, Validated Numerics, Princeton University Press, 2011."),
    ("priest1991", "D. Priest, Algorithms for arbitrary precision floating point arithmetic, IEEE Symposium on Computer Arithmetic, 1991."),
    ("goldberg1991", "D. Goldberg, What every computer scientist should know about floating-point arithmetic, ACM Computing Surveys, 1991."),
    ("ieee2019", "IEEE, IEEE Standard for Floating-Point Arithmetic 754-2019, 2019."),
    ("pawlewicz2009", "J. Pawlewicz and M. Patrascu, Order statistics in the Farey sequences in sublinear time and counting primitive lattice points in polygons, Algorithmica, 2009."),
    ("knuth1998", "D. E. Knuth, The Art of Computer Programming, Volume 3: Sorting and Searching, second edition, Addison-Wesley, 1998."),
    ("edelsbrunner2010", "H. Edelsbrunner and J. Harer, Computational Topology: An Introduction, American Mathematical Society, 2010."),
    ("ghrist2008", "R. Ghrist, Barcodes: the persistent topology of data, Bulletin of the American Mathematical Society, 2008."),
    ("niederreiter1992", "H. Niederreiter, Random Number Generation and Quasi-Monte Carlo Methods, SIAM, 1992."),
    ("kuipers1974", "L. Kuipers and H. Niederreiter, Uniform Distribution of Sequences, Wiley, 1974."),
    ("cormen2022", "T. Cormen, C. Leiserson, R. Rivest, and C. Stein, Introduction to Algorithms, fourth edition, MIT Press, 2022."),
]


def preamble(title: str, doctype: str, version: str) -> str:
    return rf"""\documentclass[11pt]{{article}}
\usepackage[margin=1in]{{geometry}}
\usepackage{{amsmath,amssymb,booktabs,graphicx,array,longtable}}
\usepackage{{algorithm}}
\usepackage{{algpseudocode}}
\usepackage[T1]{{fontenc}}
\usepackage{{hyperref}}
\hypersetup{{hidelinks}}
\setlength{{\emergencystretch}}{{3em}}
\newcommand{{\doctype}}{{{doctype}}}
\newcommand{{\docversion}}{{{version}}}
\newcommand{{\docdate}}{{20 December 2026}}
\newcommand{{\versiondoi}}{{10.5281/zenodo.0000000}}
\newcommand{{\conceptdoi}}{{10.5281/zenodo.0000000}}
\newcommand{{\docrepo}}{{github.com/fsantibanezleal/CAOS\_RES\_GapTheo}}
\newcommand{{\headerblock}}{{%
\begin{{center}}\fbox{{\parbox{{0.94\textwidth}}{{\small\raggedright
\textbf{{\doctype}} \quad$\cdot$\quad \docversion, \docdate \quad$\cdot$\quad Licence CC BY 4.0\\[2pt]
CAOS Research programme \quad$\cdot$\quad GapTheo finite circle rotations\\[2pt]
Version DOI \href{{https://doi.org/\versiondoi}}{{\texttt{{\versiondoi}}}} \quad$\cdot$\quad concept DOI (always latest) \href{{https://doi.org/\conceptdoi}}{{\texttt{{\conceptdoi}}}}\\[2pt]
Not peer reviewed. Source code, data and computational records: \href{{https://\docrepo}}{{\texttt{{\docrepo}}}}
}}}}\end{{center}}\vspace{{4pt}}}}
\title{{{title}}}
\author{{Felipe Santib\'a\~nez-Leal}}
\date{{}}
\begin{{document}}
\maketitle
\headerblock
"""


def bibliography() -> str:
    items = "\n".join(rf"\bibitem{{{key}}} {text}" for key, text in REFERENCES)
    return "\\begin{thebibliography}{99}\n" + items + "\n\\end{thebibliography}\n"


def grounding(topic: str, facts: list[str], consequence: str) -> str:
    joined = "; ".join(facts)
    return f"""
The {topic} is fixed by inspectable objects rather than by a favorable visual pattern. The relevant objects are {joined}. Each object has one producer and at least one consumer in the repository, so a reader can follow the value from the input contract to the committed artifact and then to the browser view. This separation matters because a finite decimal, a theorem hypothesis, and an observed finite partition answer different questions. The calculation reports which one is being used before presenting any count. It retains raw arrays alongside summaries, which makes rounding, grouping, and boundary choices visible. The resulting evidence can be recomputed without interpreting pixels or trusting a narrative transcription.

For {topic}, the operational convention is deliberately finite. Point count means the number of generated points, indexing begins at zero, the phase is reduced modulo one, and the final gap wraps from the largest sorted residue to the smallest. A rational input remains a periodic boundary case even when its finite gap inventory happens to obey a three-length bound. A numeric input remains unverified with respect to irrationality. Allocation controls carry their own provenance and never inherit a theorem label from their geometry. These distinctions make the same interface suitable for positive examples, negative controls, and exact boundary experiments without changing the meaning of a status label.

The principal consequence is {consequence}. That consequence is narrower than a universal theorem claim. It identifies what the implementation computes, why the computation is stable under its stated assumptions, and which observation would falsify the interpretation. The report therefore connects every displayed number to a formula, a contract field, a comparison arm, or a validation check. Where a result depends on the selected finite cases, the cases and their synthetic provenance are stated. Where timing depends on a machine, timing is treated as reproducibility information rather than as the scientific outcome.

The evidence for {topic} is interpreted through invariants and counter-regimes together. A successful example alone cannot distinguish a robust calculation from one that merely agrees on an easy input. The implementation therefore retains rational collisions, near-boundary perturbations, nonrotation allocations, and refusal cases beside eligible rotations. Each counter-regime changes one premise while preserving enough of the input structure to locate the source of disagreement. This design supports a specific conclusion: a result is accepted only in the units and domain named by its contract. Broader mathematical implications require a separate derivation, and broader empirical implications require new independently designed cases.
"""


def method_region(entry: tuple[str, ...]) -> str:
    title, label, theory, observable, assumptions, module, complexity, validation, limitation, eq1, eq2 = entry
    module_tex = module.replace("_", r"\_")
    return rf"""
\subsection{{{title}}}\label{{{label}}}
The {title} procedure starts from the same serialized scenario used by every linked view. Its mathematical idea is that {theory}. This makes the procedure auditable at the finite level: no limiting argument is substituted for the actual sample, and no graphical grouping is accepted before the raw values are retained. The principal output is {observable}. The implementation requires {assumptions}. Those assumptions are checked before computation, and a failed assumption produces a boundary, contrast, warning, or refusal state rather than a silent fallback.

The governing relation begins with
\begin{{equation}}
{eq1}.
\label{{eq:{label}-one}}
\end{{equation}}
Every symbol is tied to the notation of Table~\ref{{tab:notation}}. The implementation evaluates this relation in the domain appropriate to the input. Ordinary orbit displays use deterministic binary floating arithmetic while preserving the normalized inputs. Exact uncertainty requests use rational integers through Python Fraction in the reference lane and BigInt fractions in the browser lane. This choice prevents a rounded midpoint from deciding a combinatorial order change. The reported status therefore reflects the arithmetic domain and not merely the magnitude of a residual.

The second invariant is
\begin{{equation}}
{eq2}.
\label{{eq:{label}-two}}
\end{{equation}}
Equation~\ref{{eq:{label}-two}} is evaluated or checked by the production path rather than included only as exposition. Its residual, ordering, multiplicity, or identity enters the certificate fields consumed by the tests and views. A reader can change one scenario field and inspect which intermediate arrays change. This sensitivity path is important near rational boundaries, where a tiny numeric perturbation may change ordering while leaving a rounded plot apparently unchanged.

The production entry point is \texttt{{{module_tex}}}. Its computational cost is described by the fact that {complexity}. The reference implementation favors explicit intermediate values and deterministic ordering over a hidden optimization. Parameters are therefore few: the point count, phase, declared input mode, allocator, optional target width, grouping tolerance, and exact interval limits. The selected values are serialized with the result. There is no learned parameter, training split, or optimizer state in this procedure. Repetition is needed only to test deterministic replay, not to estimate a stochastic model.

Validation uses {validation}. These checks do not compare two wrappers around one implementation. Small manufactured cases have values calculable by hand; exact rational cases expose collisions; near-boundary cases expose sensitivity; and linked browser/reference tests compare independent numeric representations. The procedure also retains a negative condition: {limitation}. That limitation is printed where a reader might otherwise generalize the result. It is a functional part of the method because it controls eligibility, status, and the language of the result.

The method contributes one well-defined view of the finite problem. It is interpreted together with the direct gap oracle, contract validation, and provenance fields. Agreement strengthens the finite certificate only where assumptions overlap. Disagreement triggers an inspectable diagnostic containing the raw order, gaps, arithmetic prediction, and status. This design avoids choosing whichever arm produces the more attractive count. It also makes extension possible: a new allocator or arithmetic lens must declare its units, deterministic tie policy, applicable regime, and independent validation before it can share the certificate vocabulary.

In practical use, the reader first inspects the declared regime and normalized inputs, then the intermediate arrays, then the summary. This order prevents a compact count from hiding a collision, tolerance merge, unit change, or inapplicable theorem label. The same order structures the tests: fixtures assert inputs and raw values before asserting derived prose statuses. A method that cannot expose its intermediate representation does not enter the shared certificate. This requirement costs some storage but makes cross-language parity and future reimplementation possible. It also identifies the precise artifact that must change when a numerical convention is revised.
"""


def float_figure(name: str, label: str, caption: str) -> str:
    return rf"""\begin{{figure}}[ht]
\centering\includegraphics[width=0.78\linewidth]{{{FIG}/{name}.pdf}}
\caption{{{caption}}}\label{{{label}}}
\end{{figure}}
"""


def table(label: str, caption: str, header: str, rows: list[str]) -> str:
    return rf"""\begin{{table}}[ht]
\centering
\caption{{{caption}}}\label{{{label}}}
\begin{{tabular}}{{{header}}}\toprule
""" + "\n".join(rows) + "\n\\bottomrule\n\\end{tabular}\n\\end{table}\n"


def write_report() -> None:
    folder = ROOT / "manuscripts" / "technical-report"
    folder.mkdir(parents=True, exist_ok=True)
    citations = ",".join(key for key, _ in REFERENCES)
    text = preamble(REPORT_TITLE, "Technical report", "v0.1.0") + r"""
\begin{abstract}
Finite rotations of the circle provide an elementary statement with unusually sharp implementation risks: point-count conventions differ, rational decimals can be mistaken for certified irrational inputs, tolerance can merge distinct gaps, and order changes occur at dense rational boundaries as the finite order grows. GapTheo is a bilingual browser and reference-computation system that makes those risks inspectable. It computes sorted orbit partitions, multiplicity groups, Farey brackets, continued-fraction scales, target-interval returns, cyclic words, finite connectivity filtrations, geometric allocation controls, and a two-frequency contrast from one serialized scenario. This report adds Adaptive Exact Gap Cells, which accepts rational uncertainty bounds, enumerates only finite-order events inside the requested interval, decomposes the interval into maximal open order cells, and gives every cyclic gap an exact affine formula and rational enclosure. The frozen benchmark contains thirty synthetic narrow intervals at point counts from 16 through 512. It produced zero false stable certificates on the declared exact probes, inspected fewer numerator candidates than full Farey-atlas materialization in all thirty cases, and obtained a median local-to-full candidate ratio of 0.000652 with interquartile range 0 to 0.001898. These observations meet the pre-specified finite-work criterion but do not establish an asymptotic or universal runtime advantage. Python Fraction and browser BigInt implementations, schema validation, bilingual notebooks, and direct geometric oracles provide independent checks. The resulting contribution is a reproducible finite certificate architecture and a scoped exact uncertainty method, not a new three-gap theorem or a proof of irrationality.
\end{abstract}

\section{Introduction}\label{sec:introduction}
""" + grounding("finite circle-rotation problem", ["finite orbit points", "cyclic gaps", "arithmetic neighbors", "theorem eligibility"], "a synchronized certificate that preserves the distinction between observed geometry and theorem assumptions") + r"""
The three-gap theorem has a long arithmetic and geometric history \cite{ALL_CITATIONS}. Early formulations establish the finite length bound, later treatments connect it to continued fractions, words, permutations, lattices, interval exchanges, and formal proof. Robust numerical computation adds a separate lesson: predicates deciding combinatorial structure must not rely on an unqualified rounded value. GapTheo joins these strands only where their assumptions align. It never presents the integration itself as a theorem. Its research question is practical and exact: given a finite point count and a rational interval known to contain the rotation number, which orbit orders and gap formulas are valid throughout that entire interval, and how much exact candidate inspection is required compared with materializing the full Farey atlas?

The contributions are fourfold. First, the report specifies one end-to-end data contract from scenario through finite certificate and exact interval certificate. Second, it documents thirteen implemented methods with equations, algorithms, numerical boundaries, and validation. Third, it provides a bilingual executable teaching sequence whose Level-4 lesson reads the same frozen evidence as the product. Fourth, it evaluates local exact event enumeration against full-atlas and floating-midpoint arms under a fixed criterion. Figures~\ref{fig:orbit} and \ref{fig:paired} support the title by showing both the reproducible finite certificate and the measured exact-work reduction. The remaining sections define the problem, contracts, architecture, methods, protocol, results, limitations, and reproduction commands.

\section{Problem formulation}\label{sec:problem}
""".replace("ALL_CITATIONS", citations) + grounding("formal problem", ["alpha in the unit interval", "point count N", "phase phi", "allocator provenance", "optional uncertainty bounds"], "a typed output that either returns a finite certificate, partitions an uncertainty interval, or refuses the request") + r"""
Let the unit circle be represented by the half-open interval $[0,1)$ with endpoints identified. For the rotation lane, the $n$th point is $x_n=\{n\alpha+\phi\}$ for $0\le n<N$. Sorting gives $x_{(0)}\le\cdots\le x_{(N-1)}$ and the circular gaps include the wrap interval. The finite objective is not an optimization scalar. It is the complete ordered partition, its grouped length inventory, and a theorem-applicability status derived from declared provenance. A separate exact request supplies rational bounds $\ell\le u$ and asks for every maximal open subinterval on which the orbit ordering is constant.
\begin{equation}\sum_{i=0}^{N-1}\Delta_i=1.\label{eq:closure}\end{equation}
\begin{equation}\mathcal C_N([\ell,u])=\text{components of }[\ell,u]\setminus E_N([\ell,u]).\label{eq:cells}\end{equation}
The constraints are explicit: $2\le N\le512$ in the Python exact reference, $2\le N\le120$ in the interactive browser lane, endpoints lie in the unit interval, and returned cell counts remain below a declared limit. A stable status is sound only if the request contains no finite-order event. A partitioned status exposes every event and cell. Reversed, out-of-range, excessive-order, and excessive-cell requests return typed refusals.

\section{Notation}\label{sec:notation}
""" + grounding("notation system", ["circle coordinates measured in turns", "integer indices", "rational exact bounds", "dimensionless work counters"], "unambiguous equations whose quantities can be matched to serialized fields") + table("tab:notation", "Notation used by every finite-orbit and exact-uncertainty calculation in the report, including units and serialized counterparts.", "lll", [r"Symbol & Meaning & Unit \\ \midrule", r"$\alpha,\phi$ & rotation and phase & turns \\", r"$N$ & number of finite orbit points & count \\", r"$x_n$ & normalized orbit point & turns \\", r"$\Delta_i$ & cyclic gap length & turns \\", r"$\ell,u$ & exact uncertainty bounds & turns \\", r"$E_N$ & rational order-event set & set \\", r"$s_i,t_i$ & affine gap coefficients & integer \\", r"$R_\Delta$ & partition closure residual & turns \\", r"$\tau$ & grouping tolerance & turns \\"]) + r"""
Table~\ref{tab:notation} distinguishes physical circle coordinates from index jumps and work counters. This distinction prevents the target-return panel from being read as an arc-length result. Rational values are serialized as numerator and denominator objects, so neither JSON nor browser formatting changes their meaning. An affine gap has integer slope and intercept because floors are fixed inside one order cell. The closure identity is therefore symbolic within a cell, not merely a small floating residual.

\section{Data and data contracts}\label{sec:data}
""" + grounding("data layer", ["twelve authored canonical scenarios", "thirty synthetic interval cases", "three versioned JSON contracts", "deterministic benchmark artifacts"], "a compact evidence set with provenance, schema rejection behavior, and no missing-value imputation") + table("tab:contracts", "Versioned data contracts, their producers, principal consumers, and fail-closed behavior when a required field is absent.", "llll", [r"Contract & Version & Producer & Missing behavior \\ \midrule", r"scenario & 1.0.0 & canonical catalog & request rejected \\", r"certificate & 1.0.0 & reference pipeline & bake fails \\", r"interval-certificate & 1.1.0 & exact interval engine & typed refusal \\"]) + r"""
Table~\ref{tab:contracts} summarizes the three contracts. The scenario contract contains identifier, category, alpha representation, alpha mode, point count, phase, allocator, seed when applicable, and optional beta. The certificate contract contains normalized input provenance, sorted point identities, raw gaps, grouped lengths, partition residual, theorem status, derived arithmetic and dynamical views, and a canonical hash. The interval-certificate contract contains exact bounds, method version, status, reason, events, cells, affine gaps, rational minima and maxima, work counters, and hash.

The canonical data are authored examples, not measurements of an external population. The thirty interval cases are also synthetic and are labelled as such in every row. Six point counts, $16,32,64,128,256,512$, cross five rational center families. Each half-width is $1/(8N^2)$, so every width is at most $1/N^2$. No train, validation, or test split is meaningful because there is no fitted model. The frozen benchmark instead separates method construction from evaluation by committing the cases and criterion before reading the final summary.

\section{System architecture}\label{sec:architecture}
""" + grounding("system architecture", ["Python reference lane", "JSON artifact boundary", "TypeScript BigInt lane", "React workbench", "static Pages deployment"], "one scenario state that drives all linked views without a request-time server") + table("tab:architecture", "Architecture stages with deterministic inputs and outputs used to reproduce both the static evidence and interactive certificate views.", "lll", [r"Stage & Input & Output \\ \midrule", r"ingest & scenario JSON & validated scenario \\", r"reference compute & validated scenario & certificate JSON \\", r"exact compute & rational interval & interval certificate \\", r"artifact bake & canonical catalog & hashes and summaries \\", r"browser render & one state & linked bilingual views \\"]) + r"""
Table~\ref{tab:architecture} shows the data flow. The Python lane is authoritative for committed artifacts and exact benchmark regeneration. The browser lane recomputes interactive requests, applies stricter limits for responsiveness, and compares its BigInt representation against Python fixtures. Static deployment serves code and committed evidence only. No API mutates a certificate. Route pages explain the formulas while the application route exposes direct controls and the current status.

The architecture is intentionally redundant at the arithmetic boundary. Python Fraction normalizes exact rationals using arbitrary-size integers. TypeScript uses explicit BigInt numerator and denominator pairs with positive denominators and greatest-common-divisor reduction. The two lanes share the JSON schema rather than implementation code. This makes parity failures meaningful. Ordinary floating views remain useful for responsive exploration, but exact interval claims are never derived from those views.

\section{Methods}\label{sec:methods}
""" + "\n".join(method_region(entry) for entry in METHODS) + r"""
\begin{algorithm}[ht]
\caption{Direct finite orbit certificate with wrap closure and retained raw gaps}\label{alg:direct}
\begin{algorithmic}[1]\State Validate scenario and normalize $\alpha,\phi$\State Generate identified points\State Stable-sort by value and identity\State Form all adjacent gaps and the wrap gap\State Check nonnegativity and unit closure\State Group only after retaining raw gaps\State Emit status, provenance, arrays, and hash\end{algorithmic}
\end{algorithm}
Algorithm~\ref{alg:direct} is the geometric oracle used throughout the report.
\begin{algorithm}[ht]
\caption{Local exact event enumeration and maximal open order-cell construction for rational uncertainty intervals}\label{alg:exact}
\begin{algorithmic}[1]\For{$q=1$ to $N-1$}\State Enumerate integers $p$ with $\ell q\le p\le uq$\State Reduce $p/q$ and retain events inside the request\EndFor\State Sort unique event cuts with endpoints\For{each nonempty open interval}\State Choose an exact interior witness\State Build orbit order and every affine gap\State Check symbolic unit closure\EndFor\State Emit cells, events, work, status, and hash\end{algorithmic}
\end{algorithm}
Algorithm~\ref{alg:exact} is the proposed exact uncertainty procedure.
\begin{algorithm}[ht]
\caption{Frozen paired benchmark comparing local, full-atlas, and rounded-midpoint arms on identical cases}\label{alg:benchmark}
\begin{algorithmic}[1]\For{each frozen rational interval}\State Run local exact certificate\State Materialize the full finite-order Farey atlas\State Filter full events to the same request\State Run the floating midpoint classification\State Record candidates, status, soundness probes, and timing\EndFor\State Aggregate false stable count, reduced-work share, and median ratio\end{algorithmic}
\end{algorithm}
Algorithm~\ref{alg:benchmark} fixes the comparison arms before aggregation.

\section{Experimental protocol}\label{sec:protocol}
""" + grounding("experimental protocol", ["six finite orders", "five rational center families", "exact half-width one over eight N squared", "three paired arms", "one frozen acceptance criterion"], "a deterministic paired comparison in which every arm sees identical bounds and point count") + table("tab:protocol", "Frozen comparison protocol and acceptance thresholds applied without changing cases after observing the aggregate exact-work results.", "lll", [r"Quantity & Value & Role \\ \midrule", r"point counts & 16 to 512, powers of two & finite-order range \\", r"centers & five rational families & boundary diversity \\", r"cases & 30 synthetic intervals & paired sample \\", r"false stable maximum & 0 & soundness requirement \\", r"reduced-work share & at least 0.95 & work requirement \\", r"median candidate ratio & at most 0.25 & effect requirement \\"]) + r"""
Table~\ref{tab:protocol} defines the primary protocol. The full-atlas arm enumerates every numerator candidate at denominators below N before reducing and filtering events. The local arm computes numerator bounds per denominator from the requested interval. The midpoint arm converts the exact midpoint to binary floating point and checks whether the observed gaps group into at most three lengths. The midpoint output is diagnostic only: it cannot certify stability over an interval. Exact stable certificates are probed at the first quarter, midpoint, and third quarter for invariant order and enclosure membership.

\begin{table}[ht]
\centering
\caption{Comparison arms executed on identical rational bounds and finite orders, with outputs interpreted only in their declared mathematical domains.}\label{tab:arms}
\begin{tabular}{lll}\toprule
Arm & Arithmetic domain & Primary output \\ \midrule
local cells & exact rational & interval certificate \\
full atlas & exact rational & filtered event reference \\
midpoint & binary floating & one-orbit diagnostic \\
\bottomrule\end{tabular}
\end{table}
Table~\ref{tab:arms} emphasizes that only the first two arms answer exact event questions. The midpoint arm cannot be credited with interval soundness.

The primary work metric is candidate ratio, local numerator candidates divided by full-atlas numerator candidates. It is deterministic and independent of CPU scheduling. False stable count is the number of returned stable certificates that fail an exact probe. The reduced-work share is the fraction of narrow cases with ratio below one. Timing is recorded in nanoseconds for reproduction but excluded from the acceptance criterion because the benchmark does not control hardware noise, interpreter warmup, or operating-system scheduling.

\section{Results}\label{sec:results}
""" + grounding("result set", ["direct orbit geometry", "gap multiplicities", "arithmetic approximation", "return jumps", "local exact work"], "a finite certificate suite plus a passed exact-work criterion on the frozen synthetic intervals") + table("tab:main-results", "Primary exact-uncertainty results on thirty frozen synthetic intervals, with deterministic counts and the observed interquartile ratio range.", "lll", [r"Measure & Observed & Criterion \\ \midrule", r"false stable certificates & 0 & 0 \\", r"cases with fewer candidates & 30 of 30 & at least 29 of 30 \\", r"share with fewer candidates & 1.000 & at least 0.950 \\", r"median candidate ratio & 0.000652 & at most 0.250 \\", r"interquartile ratio range & [0, 0.001898] & descriptive \\"]) + r"""
Table~\ref{tab:main-results} is the title-bearing comparison. All three acceptance conditions pass. The interquartile range describes variation across the fixed cases rather than sampling uncertainty from a population. Zero ratios occur when the local numerator bounds contain no candidate, which is a legitimate stable interval result. The maximum observed ratio is 0.007407, still below the acceptance maximum. These numbers support reduced exact candidate inspection for the declared narrow intervals. They do not imply that local scanning dominates every interval width.
""" + float_figure("orbit-circle", "fig:orbit", "Finite golden-ratio rotation orbit with fifty-five points, generated by the committed certificate engine from one serialized scenario.") + r"""
Figure~\ref{fig:orbit} shows the finite geometric object from which all direct gaps are derived. It does not prove irrationality.
""" + float_figure("gap-inventory", "fig:gaps", "Direct cyclic-gap lengths and multiplicities for the same fifty-five-point rotation scenario, before any theorem-level interpretation is assigned.") + r"""
Figure~\ref{fig:gaps} shows the retained finite inventory and makes multiplicity visible.
""" + float_figure("continued-fraction-errors", "fig:cf", "Absolute errors of continued-fraction convergents for the selected rotation value, plotted against denominator on a logarithmic vertical scale.") + r"""
Figure~\ref{fig:cf} exposes approximation scales but does not substitute for direct sorting.
""" + float_figure("return-jumps", "fig:returns", "Integer return-jump multiplicities for the selected half-open target interval, measured in orbit indices rather than circular arc length.") + r"""
Figure~\ref{fig:returns} confirms that the dual lane uses different units from the gap lane.
""" + float_figure("candidate-ratio", "fig:ratio", "Median local-to-full exact candidate ratio by point count, with the frozen acceptance maximum shown as a dashed reference.") + r"""
Figure~\ref{fig:ratio} shows that observed ratios remain far below the criterion across all six finite orders.
""" + float_figure("paired-candidates", "fig:paired", "Paired local and full-atlas numerator candidate counts for all thirty exact interval requests, colored by finite point count.") + r"""
Figure~\ref{fig:paired} supports the reduced-inspection statement directly: every point lies well below equality.
""" + float_figure("event-counts", "fig:events", "Exact rational event counts inside each frozen request, showing which intervals are stable and which require explicit cell partitioning.") + r"""
Figure~\ref{fig:events} shows that work reduction is not achieved by discarding boundary events.
""" + float_figure("center-ratios", "fig:centers", "Distribution of exact candidate ratios across the five rational center families used in the frozen synthetic benchmark design.") + r"""
Figure~\ref{fig:centers} separates center-family variation from the aggregate median.
""" + float_figure("criterion-outcomes", "fig:criteria", "Normalized soundness, reduced-work share, and candidate-ratio margins derived from the committed thirty-case benchmark summary cases.") + r"""
Figure~\ref{fig:criteria} summarizes the three independent acceptance conditions on a common bounded scale for the frozen benchmark.
""" + float_figure("status-comparison", "fig:status", "Rounded-midpoint stable claims beside exact stable and partitioned outcomes, illustrating why interval status needs exact event enumeration.") + r"""
Figure~\ref{fig:status} shows that a midpoint classification answers a different question from an interval certificate.

\section{Validation}\label{sec:validation}
""" + grounding("validation strategy", ["hand-calculated orbits", "schema rejection fixtures", "exact affine closure", "full-atlas event parity", "Python and BigInt parity", "fresh-kernel notebook execution"], "zero silent fallbacks across geometric, arithmetic, contract, and presentation boundaries") + table("tab:validation", "Validation layers and failure signals used to distinguish mathematical disagreement, contract rejection, and presentation drift in the product.", "lll", [r"Layer & Independent check & Failure signal \\ \midrule", r"geometry & hand small cases & wrong order or closure \\", r"arithmetic & direct finite oracle & residual mismatch \\", r"exact cells & full-atlas filtering & omitted event \\", r"contracts & invalid fixtures & unexpected acceptance \\", r"browser & BigInt parity & unequal serialized values \\", r"notebooks & fresh kernels & stale output or exception \\"]) + r"""
Table~\ref{tab:validation} separates checks by the fault they can detect. Exact cells are invalid if any event is omitted, an ordering changes within a returned cell, a probe gap lies outside its enclosure, or affine coefficients fail symbolic unit closure. Contract tests reject absent required fields and incompatible versions. Browser tests exercise successful, boundary, and refusal paths. The notebook runner executes copies outside the repository and compares fresh outputs byte-for-byte with committed notebooks.

\begin{table}[ht]
\centering
\caption{Operational limits that bound exact reference and browser requests while preserving the same refusal contract and mathematical status vocabulary.}\label{tab:limits}
\begin{tabular}{lll}\toprule
Limit & Python reference & browser lane \\ \midrule
point count & 512 & 120 \\
default cells & 4096 & 32 \\
integer arithmetic & Fraction & BigInt \\
\bottomrule\end{tabular}
\end{table}
Table~\ref{tab:limits} records implementation limits, not theorem hypotheses. Exceeding a limit produces a typed refusal and never a partial certificate.

The frozen benchmark is itself regenerated from the source-case JSON and checked for canonical hash stability. Its sound-stable predicate uses exact Fraction arithmetic. The full-atlas comparator is intentionally less efficient but structurally simple: it materializes all reduced finite-order rationals and filters them to the request. Agreement on event counts ensures that reduced work is not achieved by changing the mathematical event set. The measured candidate count occurs before greatest-common-divisor reduction in both arms, providing a comparable unit of exact predicate work.

\section{Discussion}\label{sec:discussion}
""" + grounding("interpretation", ["finite theorem hypotheses", "exact boundary events", "candidate work", "bilingual public controls"], "a practical rule: use direct gaps for one selected value and exact cells when the input is an interval") + r"""
The strongest result is not the small median ratio by itself. It is the conjunction of zero false stable probes, complete parity with full-atlas events, and reduced numerator-candidate inspection on every frozen narrow interval. Local scanning benefits from width: for each denominator it visits only integers between the scaled bounds. Full materialization pays for all numerators regardless of the request. This explains the measured separation and also identifies the failure regime. As interval width approaches one, local numerator counts approach full counts and the advantage disappears.

The exact affine representation adds more than an ordering. Once floors are fixed inside a cell, each gap is linear in alpha and its extrema occur at rational endpoints. The consumer can therefore display an enclosure without sampling. Symbolic closure proves that the cell's gap expressions sum to one for every interior value. These properties make the certificate useful for uncertainty communication: a stable request can state one ordering and bounded gaps, while a partitioned request can expose precisely where the ordering changes.

\section{Limitations}\label{sec:limitations}
""" + grounding("limitations", ["synthetic interval cases", "finite exact probes", "reference limit N equals 512", "browser limit N equals 120", "machine-specific timings excluded"], "a scoped computational finding that requires broader interval widths and external case families before stronger efficiency language") + r"""
The benchmark is deterministic but small. Its thirty cases span six finite orders and five center families; they are not a probability sample of all rational intervals. The interquartile range therefore describes the authored suite and is not a confidence interval for an external population. Exact probes establish a strong regression check, while the event-parity argument and affine derivation provide the mathematical basis for soundness. The implementation is not formally verified in Coq or Lean.

The local scan still visits every denominator below N, so the method does not change that outer linear dependence. It reduces numerator candidates for narrow intervals. No asymptotic lower bound or universal runtime superiority is claimed. Large or wide requests can exceed the cell limit and are refused. The browser's stricter limits protect responsiveness but mean that some valid reference requests must be inspected offline.

\section{Reproducibility}\label{sec:reproducibility}
""" + grounding("reproduction path", ["public repository", "pinned JavaScript lockfile", "pinned notebook requirements", "committed input cases", "canonical hashes"], "commands that rebuild certificates, benchmark summaries, figures, notebooks, tests, and static application output") + r"""
From the repository root, the interval benchmark is rebuilt with \path{python scripts/build_interval_benchmark.py}. The vector figures are rebuilt with \path{python manuscripts/shared/generate_figures.py}. Python validation runs the exact-cell, benchmark, reference, and contract tests with pytest and the configured external cache directory. The notebook release check uses \path{python scripts/run_notebooks.py --check} with an explicit temporary root. Frontend type checking and Vitest use the locked dependency tree. The static application is built only after contract, SDD, notebook, and manuscript checks pass.

The committed benchmark records its source path, source SHA-256, synthetic flag, cases, runtime metadata, criterion, summary, rows, and canonical result hash. Timings can change after regeneration on another machine without altering the deterministic exact counts. Reproduction should compare the input hash, event counts, statuses, candidate counts, ratios, and summary conditions before examining timing.

\section{Conclusions}\label{sec:conclusions}
GapTheo now answers two related finite questions with explicit boundaries. For one selected rotation value it produces a reproducible geometric and arithmetic certificate whose raw points, cyclic gaps, closure, multiplicities, and status remain inspectable. For a rational uncertainty interval it enumerates exact finite-order events, returns maximal open order cells, and gives each gap an affine formula and enclosure. On thirty frozen synthetic narrow intervals the exact local method produced zero false stable certificates, inspected fewer candidates in every case, and achieved median ratio 0.000652 with interquartile range 0 to 0.001898 relative to full-atlas materialization.

The finding supports adoption for narrow finite-order uncertainty requests under the documented limits. It does not establish a new three-gap theorem, proof of irrationality, asymptotic improvement, or universal timing advantage. Future work should add independently authored interval families, formalize the event-completeness proof, and evaluate wider intervals where the expected work advantage contracts.

The product-level conclusion is equally bounded. Synchronized geometric, arithmetic, dynamical, symbolic, topological, and exact-uncertainty views are useful when every view retains its unit and provenance. Their agreement makes a finite computation easier to inspect; it does not upgrade a numeric declaration into a theorem hypothesis. The exact interval lane strengthens this architecture by making boundary uncertainty an input instead of a display caveat.

\appendix
\section{Contract field summary}\label{app:contracts}
The scenario fields are id, category, alpha representation, alpha mode, point count, phase, allocator, optional seed, optional target width, and optional second frequency. The direct certificate adds normalized provenance, identified points, raw gaps, grouped lengths, closure residual, theorem status, derived views, and hash. The exact interval certificate adds schema and method versions, rational bounds, status, reason, exact events, cells, witness orderings, affine gap coefficients, rational extrema, closure identities, work counters, and canonical hash. Every absent required field is rejected. Every representable invalid exact request returns a typed refusal rather than a partial cell list.

Consumers are required to branch on status before reading cells. A stable positive-width request contains one cell; a partitioned request can contain several; a boundary point and a stable point request contain no positive-width cell; a refusal contains a reason and zero work. Rational objects always contain integer numerator and positive denominator fields. Producers reduce those objects before hashing. These rules let Python, TypeScript, notebooks, and static examples exchange certificates without losing exactness or inferring meaning from a formatted string.

\section{References}
The bibliography spans the result's distinct foundations. Early circle-rotation papers establish the finite gap phenomenon and later expositions connect it to continued fractions and words. Farey-permutation work establishes the order-cell structure treated here as prior knowledge. Formal developments show how theorem verification differs from numerical certificates. Lattice, interval-exchange, topology, and higher-dimensional sources motivate linked views while retaining different hypotheses.

Numerical references cover interval analysis, arbitrary-precision arithmetic, floating-point limitations, and adaptive exact predicates. They justify the fail-closed arithmetic design but do not contain the proposed certificate composition. Algorithmic and discrepancy references supply the complexity and finite-distribution vocabulary. Every cited work is used to delimit a method, explain an implemented comparison, or identify a limitation. The bibliography is not evidence for the measured candidate ratios; those values come from the committed paired computation described in the Results section.

Together these sources also explain why the product keeps direct geometry, arithmetic prediction, and interval certification as separate lanes. Their intersection is informative, but their conclusions are not interchangeable.
""" + bibliography() + "\n\\end{document}\n"
    (folder / "main.tex").write_text(text, encoding="utf-8", newline="\n")
    coverage = {
        "kind": "technical-report",
        "title_support": ["tab:main-results", "fig:paired"],
        "methods": {f"M-{i:02d}": entry[1] for i, entry in enumerate(METHODS, 1)},
        "contracts": {"scenario": "sec:data", "certificate": "sec:data", "interval-certificate": "sec:data"},
    }
    (folder / "coverage.json").write_text(json.dumps(coverage, indent=2) + "\n", encoding="utf-8")


def write_method() -> None:
    folder = ROOT / "manuscripts" / "adaptive-exact-gap-cells"
    folder.mkdir(parents=True, exist_ok=True)
    citations = ",".join(key for key, _ in REFERENCES)
    exact_entry = METHODS[-1]
    text = preamble(METHOD_TITLE, "Preprint", "v0.1.0") + r"""
\begin{abstract}
Finite circle-rotation orderings change at rational values whose denominators are below the selected point count. A rounded midpoint can describe one orbit but cannot certify every value in an uncertainty interval, while materializing the complete finite-order Farey atlas performs work unrelated to a narrow request. Adaptive Exact Gap Cells accepts rational lower and upper bounds, enumerates only order events inside them, decomposes the request into maximal open cells, and represents every cyclic gap on each cell by an integer-affine function with a rational enclosure. We compare it with full Farey-atlas materialization and a floating-midpoint arm on thirty frozen synthetic intervals at six point counts from 16 to 512 and five rational center families. No returned stable certificate failed the exact quarter, midpoint, or three-quarter probes. All thirty cases inspected fewer numerator candidates than the full atlas. The median local-to-full candidate ratio was 0.000652, with interquartile range 0 to 0.001898 and maximum 0.007407. These results satisfy the fixed criterion of zero false stable certificates, reduced work in at least 95 percent of narrow cases, and median ratio at most 0.25. The comparison measures exact candidate inspection, not asymptotic complexity or universal wall-clock speed. Python Fraction and browser BigInt implementations agree on contract fixtures and refusal paths. The method provides a scoped exact uncertainty certificate; it does not alter the three-gap theorem.
\end{abstract}

\section{Introduction}\label{msec:introduction}
""" + grounding("uncertain finite rotation input", ["a rational lower bound", "a rational upper bound", "finite point count", "required orbit orders and gap envelopes"], "an exact local decomposition that refuses to infer interval stability from one representative value") + r"""
Circle-rotation gaps connect elementary sorting with continued fractions, Farey neighbors, words, lattices, and interval exchanges. Software adds a boundary problem: the ordering is combinatorial, while the common input is a rounded decimal. The proposed method treats uncertainty as an interval rather than hiding it behind display precision. Its central question is whether local exact event enumeration can preserve stable-certificate soundness while inspecting fewer numerator candidates than complete finite-order atlas materialization.

The contributions are an exact interval contract, a local event scan, maximal open order cells, integer-affine gap formulas with endpoint enclosures, symbolic unit closure, and a frozen paired comparison. The main result is supported by Table~\ref{mtab:results} and Figure~\ref{mfig:paired}. Every case in the authored narrow suite required less candidate inspection; the median ratio was 0.000652. The result is deliberately scoped to this exact-work metric and suite.

\section{Related work}\label{msec:related}
""" + grounding("published basis", ["three-gap bounds", "Farey-cell permutations", "continued-fraction navigation", "exact predicates", "validated numerics"], "a novelty boundary in which the composition and certificate contract are tested, while each mathematical ingredient remains attributed") + r"""
The finite gap bound originates in work by Sos, Suranyi, Swierczkowski, Slater, and later expositions \cite{sos1958,suranyi1958,swierczkowski1958,slater1967,ravenstein1988,alessandri1998,hamada2023}. Farey permutations and the constancy of fractional-part order between rational events are prior results \cite{shutov2014,liechty2022}. Formal developments clarify the difference between a checked theorem and a numerical visualization \cite{mayero2000,vandoorn2024}.

Lattice, interval-exchange, word, topology, and higher-dimensional perspectives give related but nonidentical objects \cite{marklof2017,taha2018,haynes2020,berthe2015,dasgupta2023,suarez2026,edelsbrunner2010,ghrist2008}. Exact rational arithmetic and Farey navigation are mature \cite{flint2026,khinchin1964,hardy2008,graham1994,brent2010,pawlewicz2009}. Interval analysis and adaptive exact predicates establish the general principle that a combinatorial decision near a boundary needs validated arithmetic \cite{moore1966,tucker2011,shewchuk1997,priest1991,goldberg1991,ieee2019}. Sorting, discrepancy, and quasirandom sequence references provide the finite computational background \cite{knuth1998,niederreiter1992,kuipers1974,cormen2022}.

None of these sources is treated as an absent baseline. The full Farey atlas is executed by the product on exactly the same intervals as the proposed scan. The floating-midpoint arm is also executed because it represents a common but weaker decision rule. The contribution tested here is the local certificate composition: interval-restricted event enumeration, open-cell ordering, affine gap envelopes, exact closure, typed refusals, and paired work accounting.

\section{Problem formulation}\label{msec:problem}
""" + grounding("formal interval problem", ["closed rational request interval", "finite order N", "rational event set", "maximal open components"], "a complete list of order cells and gap functions over every nonboundary value in the request") + r"""
For $N\ge2$, define $O_N(\alpha)$ as the stable ordering of indices $0,\ldots,N-1$ by the values $\{n\alpha\}$. An ordering change can occur only when two values coincide, which implies $(i-j)\alpha\in\mathbb Z$ and hence a rational alpha with reduced denominator below N. For rational bounds $0\le\ell\le u\le1$, define
\begin{equation}E_N([\ell,u])=\{p/q\in[\ell,u]:1\le q<N,\gcd(p,q)=1\}.\label{meq:events}\end{equation}
The output must identify all elements of this set inside the request, every open component after removing them, one exact witness per component, the orbit ordering at that witness, and the affine representation of each circular gap. A stable status is permitted only when the event set is empty. A partitioned status exposes the cuts. Invalid requests are represented as typed refusals.

The primary metric counts numerator candidates inspected before fraction reduction. For local and full arms,
\begin{equation}\rho=\frac{C_{\mathrm{local}}}{C_{\mathrm{full}}}.\label{meq:ratio}\end{equation}
The predictions stated before aggregation are zero false stable certificates, reduced candidate work in at least 95 percent of intervals satisfying width at most $1/N^2$, and median ratio at most 0.25.

\begin{table}[ht]
\centering
\caption{Notation for the exact interval method, including the finite order, rational bounds, event set, and candidate-work quantities.}\label{tab:notation}
\begin{tabular}{ll}\toprule
Symbol & Meaning \\ \midrule
$N$ & finite point count \\
$[\ell,u]$ & rational uncertainty request \\
$E_N$ & reduced finite-order events \\
$s_i,t_i$ & affine gap coefficients \\
$C_{\mathrm{local}}$ & local numerator candidates \\
$C_{\mathrm{full}}$ & full-atlas candidates \\
$\rho$ & paired candidate ratio \\
\bottomrule\end{tabular}
\end{table}
Table~\ref{tab:notation} fixes the symbols used by the derivation and serialized work fields.

\section{Proposed method}\label{msec:method}
""" + method_region(exact_entry).replace(r"\subsection{Adaptive Exact Gap Cells}\label{method-exact}", "") + r"""
For each denominator q, the first and last candidate numerators are computed without floating conversion:
\begin{equation}p_{\min}(q)=\lceil q\ell\rceil,\qquad p_{\max}(q)=\lfloor qu\rfloor.\label{meq:bounds}\end{equation}
Only that integer range is visited. Fractions are reduced and retained when their reduced denominator remains below N. Duplicate values generated by noncoprime pairs collapse in a set. Sorted unique events joined with the two request endpoints define candidate cells.

At an interior witness, floors $\lfloor n\alpha\rfloor$ are constant relative to the fixed ordering. For adjacent orbit indices i and j, the nonwrap gap is
\begin{equation}\Delta_{ij}(\alpha)=(j-i)\alpha+\lfloor i\alpha\rfloor-\lfloor j\alpha\rfloor.\label{meq:affine}\end{equation}
The wrap gap adds one. Endpoint evaluation gives an exact rational minimum and maximum because an affine function reaches its extrema at an endpoint. The algorithm checks
\begin{equation}\sum_i s_i=0,\qquad\sum_i t_i=1,\label{meq:closure}\end{equation}
which proves unit closure identically on the open cell.

\begin{algorithm}[ht]
\caption{Adaptive exact gap cells for one rational uncertainty request and finite point count}\label{malg:exact}
\begin{algorithmic}[1]\State Validate bounds, point count, and cell limit\For{$q=1$ to $N-1$}\State Compute exact integer numerator bounds\For{$p=p_{\min}(q)$ to $p_{\max}(q)$}\State Reduce and retain the rational event when eligible\EndFor\EndFor\State Sort unique events and endpoints\For{each positive-width adjacent pair}\State Select an exact interior witness\State Sort orbit indices exactly\State Derive affine gaps and endpoint enclosures\State Assert symbolic unit closure\EndFor\State Emit typed status, events, cells, work, and hash\end{algorithmic}
\end{algorithm}
Algorithm~\ref{malg:exact} is implemented independently in Python and TypeScript arithmetic domains.

The request validator is part of the method rather than a surrounding convenience. It first converts every supported representation to a reduced rational with positive denominator. It then checks the finite-order lower bound, the reference implementation limit, the order of the endpoints, and membership of both endpoints in the unit interval. A failed check returns the same top-level contract as a successful computation, with status \texttt{refused}, a stable reason code, empty events and cells, zero work counters, and a canonical hash. This behavior prevents a consumer from confusing a missing answer with a stable interval. The browser uses a lower point-count limit and cell limit, but it preserves the same reason vocabulary. A request valid offline can therefore be refused interactively without changing its mathematical meaning.

Event enumeration deliberately counts numerator candidates before fraction reduction. At denominator q, every integer between the exact ceiling and floor is visited. The reduced fraction is retained only when its reduced denominator remains below N and the value lies inside the closed request. This second eligibility check matters because an unreduced pair can represent an event already generated at a smaller denominator. A set removes duplicates without altering the work count. The count measures arithmetic candidates inspected by each arm, while the unique-event count measures the mathematical cuts returned. Keeping both fields prevents an implementation from appearing efficient merely by reporting deduplicated output size.

Endpoint events are retained as events even though they do not create a cell outside the request. Interior events divide the request into adjacent open pairs. The implementation constructs a cell only when the left endpoint is strictly less than the right endpoint. A midpoint is usually a valid witness, but it could itself be a reduced order event in other interval constructions. The fallback uses the mediant numerator and denominator of the two endpoints, which lies strictly between them. The witness is never interpreted as representative of the boundary values; it is used only to recover the ordering that remains constant throughout the open cell.

Stable sorting uses the exact residue as the primary key and the generating index as the secondary key. Inside an open cell, residues are distinct, so the secondary key is inactive mathematically. It remains valuable at direct boundary probes and makes serialization deterministic. After ordering, the implementation derives one affine gap for each adjacent pair and a separate wrap gap. For slope s and intercept t, enclosure endpoints are
\begin{equation}
L_i=\min(s_i\ell_i+t_i,s_i u_i+t_i),\qquad U_i=\max(s_i\ell_i+t_i,s_i u_i+t_i).
\label{meq:endpoints}
\end{equation}
The cell-specific bounds $\ell_i,u_i$ are event cuts, not necessarily the original request bounds. This distinction prevents one cell from claiming validity across an event assigned to its neighbor.

The method's status vocabulary follows the topology of the request. A zero-width request that is an order event receives \texttt{boundary}; a zero-width non-event receives \texttt{stable} but returns no positive-width cell. A positive-width request with no event receives \texttt{stable} and one cell. A positive-width request containing one or more events receives \texttt{partitioned} and a sequence of cells. The work block always reports denominators visited, numerator candidates, unique events, and cells returned. These fields make refusal, zero-width, stable, and partitioned results distinguishable without parsing display text.

Canonical hashing covers the payload before the hash field is attached. JSON keys are sorted and compact separators are used. The hash therefore changes when a request, event, formula, enclosure, reason, or work count changes, but not because a serializer chooses different whitespace. The hash is an integrity and replay identifier, not a mathematical proof. Mathematical validity comes from complete events, fixed-cell derivation, exact endpoint evaluation, and closure. The hash binds those objects so that notebook, browser, benchmark, and publication figures can identify the same computation.

The local work relation can also be bounded using interval width $w=u-\ell$. For each denominator, the number of integers in the scaled interval is at most $qw+2$, which gives
\begin{equation}
C_{\mathrm{local}}\le w\frac{N(N-1)}{2}+2(N-1).
\label{meq:widthbound}
\end{equation}
This inequality explains the benchmark design. When $w$ is proportional to $1/N^2$, the first term remains bounded while full numerator materialization grows quadratically. The additive endpoint term is linear and can dominate the local count. The bound does not remove the denominator loop and does not predict wall-clock speed, because rational reduction costs depend on integer sizes and language runtime. It does predict the numerator-candidate separation measured by the frozen protocol.

The browser implementation mirrors these operations with BigInt arithmetic. Fractions are normalized by greatest common divisor; comparisons use cross multiplication; ceiling and floor are integer operations; event sets use canonical numerator-denominator keys; and affine endpoint values remain fractions until display formatting. Parity fixtures cover stable, partitioned, boundary, reversed, out-of-range, excessive-order, and excessive-cell paths. A visible decimal is derived only after the exact structure is complete. This order protects the certificate from the presentation layer and lets a reader inspect exact values beside compact formatted values.

\section{Theory}\label{msec:theory}
""" + grounding("theoretical basis", ["collision equations", "constant floors on open cells", "affine endpoint extrema", "telescoping closure"], "sound open-cell orderings provided every reduced event below finite order is enumerated") + r"""
If $\{i\alpha\}=\{j\alpha\}$ for distinct indices below N, then $(i-j)\alpha$ is an integer. Therefore alpha is rational with a reduced denominator at most $|i-j|<N$. Between consecutive values of the complete event set, no equality can occur. A strict ordering can change only by an equality, so the index order is constant on each open component. This argument gives the event-completeness condition used by the implementation.

For a fixed order and fixed floor values, every residue is $n\alpha-\lfloor n\alpha\rfloor$. Subtracting adjacent residues yields Equation~\ref{meq:affine}; the wrap adds one. Thus each gap is affine. The rational enclosure follows from monotonicity on a closed endpoint pair:
\begin{equation}\Delta_i([a,b])=[\min(\Delta_i(a),\Delta_i(b)),\max(\Delta_i(a),\Delta_i(b))].\label{meq:enclosure}\end{equation}
Summing adjacent differences telescopes. Slopes cancel because every orbit index appears once with positive and once with negative sign, while only the wrap contributes the unit intercept. The identity is exact, not a tolerance check.

Local candidate work satisfies the finite bound
\begin{equation}C_{\mathrm{local}}=\sum_{q=1}^{N-1}\max(0,\lfloor qu\rfloor-\lceil q\ell\rceil+1).\label{meq:localwork}\end{equation}
Full materialization uses
\begin{equation}C_{\mathrm{full}}=\sum_{q=1}^{N-1}(q+1)=\frac{(N-1)N}{2}+N-1.\label{meq:fullwork}\end{equation}
For width w, the local inner range is approximately qw plus endpoint effects. This explains why narrow intervals can reduce candidate inspection while preserving the same outer denominator loop. It does not prove a uniform advantage for wide intervals.

\section{Experimental design}\label{msec:design}
""" + grounding("paired experiment", ["thirty frozen synthetic requests", "six point counts", "five center families", "three comparison arms", "deterministic exact metrics"], "a comparison whose work counts are paired by request and whose timings are secondary") + table("mtab:design", "Frozen exact-interval experiment with paired arms, deterministic metrics, and acceptance conditions applied to all thirty authored cases.", "lll", [r"Element & Setting & Purpose \\ \midrule", r"orders & 16, 32, 64, 128, 256, 512 & scale \\", r"centers & five rational families & event diversity \\", r"half-width & $1/(8N^2)$ & narrow requests \\", r"local arm & exact restricted scan & proposal \\", r"full arm & full Farey materialization & baseline \\", r"midpoint arm & binary floating gaps & diagnostic \\"]) + r"""
Table~\ref{mtab:design} specifies the design. Each case is synthetic and carries exact rational endpoints. The full arm and local arm are run on the same bounds and N. The midpoint arm receives the exact midpoint converted to float and reports whether its single orbit appears to have no more than three grouped lengths. It is not permitted to produce an interval-stability certificate.

There are no random seeds because all arms are deterministic. Case-to-case variation is summarized by the median and interquartile range. The primary conditions are Boolean or rank summaries rather than parametric estimates. The interquartile range is reported as descriptive uncertainty over the fixed case suite. Wall-clock nanoseconds are retained in the artifact but excluded from inference. The soundness probe evaluates exact quarter, midpoint, and three-quarter values within each stable cell and checks both ordering and every enclosure.

\begin{table}[ht]
\centering
\caption{Typed exact-certificate statuses and their required payload shapes for successful, boundary, partitioned, and refused interval requests.}\label{mtab:statuses}
\begin{tabular}{lll}\toprule
Status & Cells & Interpretation \\ \midrule
stable & zero or one & no interior event \\
boundary & zero & point is an event \\
partitioned & one or more & events exposed \\
refused & zero & reason required \\
\bottomrule\end{tabular}
\end{table}
Table~\ref{mtab:statuses} is checked by both language implementations. The shape prevents a refused request from masquerading as an empty stable interval.

\section{Results}\label{msec:results}
""" + grounding("experimental outcome", ["zero false stable probes", "thirty reduced-work cases", "median ratio 0.000652", "interquartile range 0 to 0.001898", "maximum ratio 0.007407"], "support for the local exact-work prediction on the frozen narrow suite") + table("mtab:results", "Main paired comparison across thirty synthetic intervals, including descriptive interquartile variation and the fixed acceptance thresholds.", "lll", [r"Metric & Result & Threshold \\ \midrule", r"false stable certificates & 0 & 0 \\", r"reduced-work cases & 30/30 & at least 29/30 \\", r"reduced-work share & 1.000 & at least 0.950 \\", r"median ratio & 0.000652 & at most 0.250 \\", r"interquartile range & [0, 0.001898] & descriptive \\", r"maximum ratio & 0.007407 & descriptive \\"]) + r"""
Table~\ref{mtab:results} shows that every fixed condition passed. A ratio of zero means that exact scaled bounds contained no numerator candidate at any denominator below N; the algorithm still visited denominators and returned a stable cell. The maximum ratio remains more than thirty times below the acceptance maximum. The interquartile range shows that at least half the cases required at most 0.19 percent of full numerator candidates.
""" + float_figure("paired-candidates", "mfig:paired", "Paired full-atlas and local exact numerator candidates for every frozen request, with finite order represented by point color.") + r"""
Figure~\ref{mfig:paired} is the most direct evidence for the title: every local count is below its paired full count.
""" + float_figure("candidate-ratio", "mfig:ratio", "Median exact candidate ratio at each finite order, compared with the fixed maximum accepted median ratio of one quarter.") + r"""
Figure~\ref{mfig:ratio} shows no reversal as N increases across the selected powers of two.
""" + float_figure("event-counts", "mfig:events", "Exact rational event counts within each interval, retaining partitioned requests instead of filtering them from the work comparison.") + r"""
Figure~\ref{mfig:events} confirms that the suite contains both event-free and event-containing requests.
""" + float_figure("center-ratios", "mfig:centers", "Candidate-ratio distributions separated by rational center family, making authored case-family variation visible rather than only reporting an aggregate.") + r"""
Figure~\ref{mfig:centers} shows that reduced work is not confined to one center label.
""" + float_figure("criterion-outcomes", "mfig:criterion", "Normalized margins for stable-certificate soundness, reduced-work share, and median candidate ratio under the fixed criterion.") + r"""
Figure~\ref{mfig:criterion} separates the three acceptance conditions rather than collapsing them into one score.
""" + float_figure("status-comparison", "mfig:status", "Floating midpoint classifications beside exact interval statuses, demonstrating that one representative orbit cannot describe all boundary cuts.") + r"""
Figure~\ref{mfig:status} illustrates why the midpoint arm remains diagnostic and cannot certify an interval.

\section{Ablation}\label{msec:ablation}
""" + grounding("component ablation", ["local restriction", "fraction reduction", "event cuts", "affine enclosures", "typed refusal limits"], "an explanation of which component reduces work and which components protect correctness") + table("mtab:ablation", "Component-level ablation and failure interpretation derived from executing the corresponding comparison or disabling one certificate guarantee.", "lll", [r"Component removed & Observed or implied effect & Interpretation \\ \midrule", r"local bounds & ratio becomes 1 & work benefit removed \\", r"event cuts & false stability possible & soundness removed \\", r"affine envelopes & ordering only & uncertainty weakened \\", r"symbolic closure & missing invariant & corruption harder to detect \\", r"cell limit & unbounded response size & browser risk \\"]) + r"""
Table~\ref{mtab:ablation} distinguishes measured and logical ablations. Replacing local numerator bounds with complete ranges is exactly the full-atlas arm, so candidate ratio becomes one by construction. Removing event cuts permits an interval containing a collision to be labelled stable. Removing envelopes retains ordering but loses exact gap uncertainty. Removing symbolic closure would not necessarily change a correct output, but it would remove an invariant that detects implementation corruption. Removing cell limits changes safety rather than mathematics and can make a browser request unresponsive.

The floating-midpoint arm is a practical ablation of interval reasoning. It computes a valid single finite orbit but discards uncertainty width and internal events. Its frequent stable appearance cannot refute the exact partitioned status because the two outputs quantify different domains. This negative result motivates keeping midpoint visualization while preventing it from issuing stable interval language.

\section{Discussion}\label{msec:discussion}
""" + grounding("result interpretation", ["width-dependent numerator ranges", "complete exact events", "affine gap uncertainty", "paired deterministic counts"], "a local exact method that is useful for narrow requests and predictably loses its work advantage as width expands") + r"""
The measured reduction follows directly from scaling a narrow interval by each denominator. Most denominators admit zero or one integer numerator instead of q plus one candidates. Reduction and duplicate elimination happen after this restriction, so the work counter captures the relevant difference. The outer loop is unchanged, which explains why the result is a candidate-inspection reduction rather than a new asymptotic order.

Exact cells also improve communication. A stable certificate states that no finite-order event lies inside the request and supplies one ordering whose gap formulas remain valid throughout. A partitioned certificate exposes every cut and returns a separate formula set for each open component. A boundary value is not silently assigned to either neighbor. This makes uncertainty a first-class input rather than a formatting afterthought.

\section{Limitations}\label{msec:limitations}
""" + grounding("threats to validity", ["authored synthetic cases", "limited center families", "finite implementation limits", "probe-based regression checks", "secondary uncontrolled timing"], "the need for broader independently designed intervals and formal verification before stronger generalization") + r"""
Internal validity relies on the event-completeness derivation, full-atlas parity, exact probes, and closure identities. A shared conceptual mistake in both exact implementations remains possible, although the full-atlas path and hand fixtures reduce that risk. External validity is limited because the suite contains thirty authored intervals. It does not represent all widths, endpoint placements, or workloads.

Construct validity is strongest for exact candidate inspection, which is counted identically in both arms. It is weaker for wall-clock time, which includes interpreter, allocation, reduction, and system effects; timing is excluded from the main claim. The reference limit of 512 and browser limit of 120 bound the current implementation. A wide interval may approach full-atlas work or exceed the allowed number of cells and receive a refusal.

\section{Reproducibility}\label{msec:reproducibility}
""" + grounding("reproduction", ["committed exact cases", "canonical source hash", "Python reference", "BigInt browser parity", "vector figure generator"], "a deterministic rebuild whose exact counts and hashes can be compared independently of machine timing") + r"""
Run \path{python scripts/build_interval_benchmark.py} from the repository root to regenerate the JSON evidence. Run the targeted Python tests for interval cells, benchmark behavior, and contracts. Run the frontend type checker and focused BigInt tests for browser parity. The bilingual Level-4 notebooks execute the production method and read the committed summary in fresh kernels. Run \path{python manuscripts/shared/generate_figures.py} to rebuild the vector plots.

The evidence artifact records protocol version, criterion, summary, row-level arms, exact source cases, source hash, runtime metadata, and final hash. A reproduction should compare false stable count, event counts, candidate counts, ratios, and summary conditions. Nanosecond fields are expected to vary across machines and are not acceptance evidence.

\section{Conclusions}\label{msec:conclusions}
Adaptive Exact Gap Cells turns a rational uncertainty interval into complete finite-order event cuts, maximal open order cells, and exact affine gap envelopes. On the thirty frozen narrow intervals it returned no false stable probe, inspected fewer candidates than full-atlas materialization in every case, and achieved median candidate ratio 0.000652 with interquartile range 0 to 0.001898. The exact-work prediction therefore held on the declared suite.

The method is appropriate when a finite rotation parameter is known only within rational bounds and the consumer needs a certificate valid over the interval. It is not a new three-gap theorem, does not certify irrationality, and does not establish universal runtime superiority. Broader interval families, proof-assistant formalization, and evaluation beyond the current finite limits are the next scientific steps.

The implementation result is also practical: a browser can present exact interval structure with explicit limits while the unrestricted reference lane retains a larger finite range. Both lanes use the same refusal and cell vocabulary. This separation allows responsive exploration without weakening the offline certificate or silently rounding its boundary decisions.

\section{References}
The cited literature separates five foundations. The early rotation papers establish the finite gap bound and its arithmetic structure. Farey-permutation studies establish constant ordering between rational events, which the proposed method uses rather than claims. Continued-fraction and number-theory references supply exact rational navigation. Lattice, interval-exchange, topology, discrepancy, and higher-dimensional studies explain related objects whose units and hypotheses remain distinct in the product. Formal proof projects show the stronger evidence needed to call a theorem machine checked.

The numerical-computation sources establish a second foundation. Interval analysis explains set-valued enclosures; validated numerics explains how a computation can carry a correctness domain; arbitrary-precision and floating-point sources identify rounding failure modes; adaptive-predicate work shows why combinatorial decisions near boundaries require exact escalation. The proposed method combines these ideas for a specific finite circle-rotation contract. The experimental result does not rest on numbers reported by these sources. Both the local and full comparison arms are executed in the product on the same committed rational intervals.

Algorithmic references support sorting costs, candidate enumeration, and reproducible finite computation. They also clarify the claim boundary: the observed ratio is a count of numerator candidates, not a new lower bound for Farey selection. The bibliography therefore supports derivations and method placement, while the benchmark artifact supports the quantitative outcome. This division lets a reader challenge either the mathematical composition or the empirical case suite without confusing citation authority with measured evidence.

The source groups also delimit what was not evaluated. No cited runtime result is imported as a comparison number, no published permutation count substitutes for the product's exact events, and no interval-analysis guarantee is assumed without deriving the finite collision set. The rotation references justify the event locations; the numerical references justify exact decision procedures; the algorithm references justify the work metric. Reusing these ingredients does not make them new. The tested contribution is the way they are assembled into a versioned interval certificate and exercised against a full atlas on identical requests.

This placement matters for negative results. A floating midpoint can be correct for its single value while remaining incapable of interval certification. Full atlas materialization can be exact while doing unnecessary work for a narrow request. The proposed local scan can reduce candidates while retaining the same outer denominator loop, so it does not change asymptotic order in the form tested. Each statement is supported by a distinct source or computation, which prevents a favorable empirical ratio from being mistaken for a stronger mathematical claim.
""" + bibliography() + "\n\\end{document}\n"
    (folder / "main.tex").write_text(text, encoding="utf-8", newline="\n")
    coverage = {
        "kind": "manuscript",
        "title_support": ["mtab:results", "mfig:paired"],
        "claims": {"BS-01": "msec:method"},
    }
    (folder / "coverage.json").write_text(json.dumps(coverage, indent=2) + "\n", encoding="utf-8")


def main() -> None:
    write_report()
    write_method()


if __name__ == "__main__":
    main()
