#!/usr/bin/env python3
"""Build the bilingual GapTheo worked lessons deterministically."""
from __future__ import annotations

import json
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]
NBROOT = ROOT / "notebooks"
SOURCES = {
    "hamada": "https://arxiv.org/abs/2308.11999",
    "berthe": "https://www.irif.fr/~berthe/Articles/3d.pdf",
    "words": "https://hal.science/hal-04769002/document",
    "formal": "https://www.irif.fr/~mayero/three-gap/",
    "overview": "https://en.wikipedia.org/wiki/Three-gap_theorem",
    "lattice": "https://arxiv.org/abs/1304.3363",
    "iet": "https://arxiv.org/abs/1503.02272",
    "topology": "https://arxiv.org/abs/2306.08826",
    "shutov": "https://www.mathnet.ru/eng/cheb336",
    "flint": "https://flintlib.org/doc/algorithms/number-theory/continued-fractions.html",
    "shewchuk": "https://people.eecs.berkeley.edu/~jrs/papers/robustr.pdf",
}
SCENARIOS = {
    "orbit": "{\n    'id': 'golden-lesson',\n    'category': 'irrational',\n    'alpha': (5**0.5 - 1) / 2,\n    'alphaMode': 'irrational',\n    'pointCount': 13,\n    'phase': 0.07,\n    'allocator': 'rotation',\n}",
    "split": "{\n    'id': 'split-lesson',\n    'category': 'irrational',\n    'alpha': (5**0.5 - 1) / 2,\n    'alphaMode': 'irrational',\n    'pointCount': 34,\n    'phase': 0.0,\n    'allocator': 'rotation',\n}",
    "farey": "{\n    'id': 'sqrt2-lesson',\n    'category': 'irrational',\n    'alpha': 2**0.5 - 1,\n    'alphaMode': 'irrational',\n    'pointCount': 29,\n    'phase': 0.0,\n    'allocator': 'rotation',\n}",
    "boundary": "{\n    'id': 'rational-lesson',\n    'category': 'rational',\n    'alpha': 5 / 13,\n    'alphaMode': 'rational',\n    'pointCount': 26,\n    'phase': 0.0,\n    'allocator': 'rotation',\n}",
    "compare": "{\n    'id': 'comparison-lesson',\n    'category': 'irrational',\n    'alpha': (5**0.5 - 1) / 2,\n    'alphaMode': 'irrational',\n    'pointCount': 55,\n    'phase': 0.03,\n    'allocator': 'rotation',\n    'beta': 0.21,\n}",
    "interval": "{\n    'id': 'interval-certificate-lesson',\n    'category': 'numeric',\n    'alpha': 2 / 7 + 1 / 10000,\n    'alphaMode': 'numeric',\n    'pointCount': 89,\n    'phase': 0.0,\n    'allocator': 'rotation',\n    'beta': 0.2,\n}",
}
LESSONS = [
    (
        "01-getting-started/01-the-problem-and-the-data.ipynb", 1, "orbit",
        "A finite rotation becomes a circular gap partition",
        "Una rotación finita se convierte en una partición circular",
        "How do thirteen orbit points create a complete circular partition, including the wrap gap?",
        "¿Cómo crean trece puntos una partición circular completa, incluida la brecha de cierre?",
        [
            "indices zero through twelve distinguish point count from final index",
            "fractional-part reduction puts each residue in a half-open unit interval",
            "phase translates the point set without changing its gap multiset",
            "stable sorting preserves generating identities near numerical ties",
            "the wrap interval completes the partition across the unit boundary",
            "raw gaps remain available before tolerance-based length grouping",
        ],
        [
            "los índices de cero a doce distinguen el conteo del índice final",
            "la parte fraccionaria ubica cada residuo en un intervalo unitario semiabierto",
            "la fase traslada los puntos sin cambiar el multiconjunto de brechas",
            "el orden estable conserva identidades cerca de empates numéricos",
            "la brecha de cierre completa la partición a través de la frontera",
            "las brechas crudas se conservan antes de agrupar con tolerancia",
        ],
        ["hamada", "berthe", "formal"],
    ),
    (
        "01-getting-started/02-the-method-step-by-step.ipynb", 2, "split",
        "Following each insertion through its parent gap",
        "Seguir cada inserción a través de su brecha madre",
        "Which parent gap receives the next point, and how does its split change the inventory?",
        "¿Qué brecha madre recibe el punto siguiente y cómo cambia la división el inventario?",
        [
            "prefix recomputation exposes insertion events instead of only the final state",
            "the new residue replaces one parent interval by two child intervals",
            "lineage identifiers stay attached to endpoints after circular reordering",
            "event times show when a third length appears or two classes coincide",
            "the largest length equals the sum of the smaller two in a three-length case",
            "near-rational inputs separate raw geometry from tolerance grouping",
        ],
        [
            "recalcular prefijos expone inserciones y no solamente el estado final",
            "el nuevo residuo reemplaza una brecha madre por dos brechas hijas",
            "los identificadores de linaje siguen unidos a los extremos al reordenar",
            "los eventos muestran cuándo aparece una tercera longitud o coinciden clases",
            "la mayor longitud suma las dos menores cuando aparecen tres clases",
            "las entradas casi racionales separan geometría cruda de agrupación",
        ],
        ["hamada", "berthe", "formal", "words"],
    ),
    (
        "02-arithmetic-and-boundaries/01-farey-scales.ipynb", 1, "farey",
        "Farey neighbors expose the arithmetic scale of the gaps",
        "Los vecinos de Farey revelan la escala aritmética de las brechas",
        "What do Farey neighbors and convergents reveal about a 29-point rotation?",
        "¿Qué revelan los vecinos de Farey y los convergentes en una rotación de 29 puntos?",
        [
            "the Farey order is tied explicitly to the finite point convention",
            "neighboring fractions surround alpha and have cross determinant one",
            "their denominators identify recurrence scales seen in multiplicities",
            "continued fractions produce an approximation history independent of sorting",
            "convergent error measures alpha minus a rational approximation",
            "cell boundaries change combinatorial formulas without being singularities",
        ],
        [
            "el orden de Farey se liga de forma explícita a la convención finita",
            "las fracciones vecinas rodean alfa y tienen determinante cruzado uno",
            "sus denominadores identifican escalas visibles en las multiplicidades",
            "las fracciones continuas generan una historia independiente del ordenamiento",
            "el error convergente mide alfa menos una aproximación racional",
            "las fronteras cambian fórmulas combinatorias sin ser singularidades",
        ],
        ["hamada", "berthe", "words"],
    ),
    (
        "02-arithmetic-and-boundaries/02-rational-and-contrast.ipynb", 2, "boundary",
        "Rational collisions separate theorem cases from allocation controls",
        "Las colisiones racionales separan los casos del teorema de los controles",
        "How do periodic rotation, seeded random placement, and farthest placement differ?",
        "¿Cómo difieren una rotación periódica, una asignación aleatoria y una por distancia?",
        [
            "a denominator-thirteen rotation repeats and collides by twenty-six points",
            "duplicate residues create zero intervals that remain visible before grouping",
            "theorem applicability follows provenance rather than a favorable count",
            "seeded random placement is reproducible but has no rotation recurrence",
            "farthest placement follows a geometric maximum rather than modular addition",
            "matched arms use the same count while reporting eligibility separately",
        ],
        [
            "una rotación con denominador trece repite y colisiona a veintiséis puntos",
            "los residuos duplicados crean brechas cero visibles antes de agrupar",
            "la aplicabilidad sigue la procedencia y no un conteo conveniente",
            "la asignación aleatoria es reproducible pero no tiene recurrencia de rotación",
            "la distancia máxima sigue un máximo geométrico y no una suma modular",
            "los brazos pareados usan igual conteo e informan elegibilidad por separado",
        ],
        ["hamada", "berthe", "formal", "overview"],
    ),
    (
        "02-arithmetic-and-boundaries/03-research-perspectives.ipynb", 3, "compare",
        "Comparing direct gaps with arithmetic and dynamical readings",
        "Comparar brechas directas con lecturas aritméticas y dinámicas",
        "Where do direct sorting, Farey prediction, return times, and topology agree?",
        "¿Dónde concuerdan el ordenamiento, Farey, los retornos y la topología?",
        [
            "direct sorting answers the finite geometric question without a prediction",
            "Farey neighbors select one rational cell at the chosen finite order",
            "continued fractions retain a nested approximation history",
            "return gaps count index jumps rather than circular arc lengths",
            "finite H0 tracks merges but does not implement general persistent homology",
            "two-frequency extensions change the problem and lose the one-dimensional certificate",
        ],
        [
            "el ordenamiento responde la pregunta finita sin importar una predicción",
            "los vecinos de Farey seleccionan una celda al orden elegido",
            "las fracciones continuas conservan una historia anidada",
            "los retornos cuentan saltos de índices y no longitudes de arco",
            "H0 finito sigue fusiones y no implementa homología persistente general",
            "dos frecuencias cambian el problema y pierden el certificado unidimensional",
        ],
        ["hamada", "berthe", "lattice", "iet", "topology"],
    ),
    (
        "02-arithmetic-and-boundaries/04-adaptive-exact-gap-cells.ipynb", 4, "interval",
        "Adaptive exact gap cells under rational input uncertainty",
        "Celdas adaptativas exactas bajo incertidumbre racional de entrada",
        "Can a rational interval certify every finite orbit order it contains without materializing the full Farey atlas?",
        "¿Puede un intervalo racional certificar cada orden orbital finito que contiene sin materializar todo el atlas de Farey?",
        [
            "order changes occur only at reduced rationals whose denominator is below the point count",
            "local denominator scans retain exact Fraction endpoints instead of rounded decimal predicates",
            "maximal open cells carry one orbit ordering and an affine formula for every cyclic gap",
            "the affine gap slopes cancel and the intercepts sum to one identically on each cell",
            "a stable result is issued only when the requested interval contains no ordering event",
            "the frozen synthetic benchmark compares local work with a full Farey atlas and a floating midpoint arm",
        ],
        [
            "el orden cambia solamente en racionales reducidos cuyo denominador es menor que el conteo",
            "el barrido local conserva extremos Fraction exactos y evita predicados decimales redondeados",
            "cada celda abierta máxima lleva un orden orbital y una fórmula afín para cada brecha circular",
            "las pendientes de las brechas se cancelan y los interceptos suman uno idénticamente en cada celda",
            "el resultado estable se emite solamente cuando el intervalo pedido no contiene eventos de orden",
            "el benchmark sintético congelado compara trabajo local con el atlas completo y un brazo de punto medio",
        ],
        ["shutov", "flint", "shewchuk", "hamada", "berthe"],
    ),
]


def mkcell(kind: str, source: str) -> dict:
    value = {"cell_type": kind, "id": "", "metadata": {}, "source": source.splitlines(True)}
    if kind == "code":
        value.update({"execution_count": None, "outputs": []})
    return value


def notes(lang: str, title: str, facts: list[str]) -> str:
    paragraphs = []
    for index, fact in enumerate(facts, 1):
        anchor = f"{title} observation {index}" if lang == "en" else f"Observación {index} de {title}"
        if lang == "en":
            first = (
                f"**{anchor}, definition.** This lesson examines how {fact}. The statement is tied to a named field, "
                f"unit, or transition in the {anchor} scenario, so it can be located in code and in the plotted result. "
                f"For {anchor}, provenance and indexing are read before the number itself. The {anchor} order prevents a "
                f"finite pattern from being mistaken for an irrationality proof. Raw {anchor} points and intervals remain "
                f"available when grouped values are shown. That {anchor} retention makes numerical tolerance inspectable "
                f"instead of hiding an alteration of the mathematical object. The {anchor} calculation also states whether "
                f"its operation is exact integer arithmetic, rational arithmetic, or floating-point evaluation. A reader "
                f"can therefore reconstruct the {anchor} convention before interpreting its final class count."
            )
            second = (
                f"**{anchor}, measurement.** The practical test for this observation changes one scenario field while "
                f"holding the other {anchor} inputs fixed, then compares stable identities, circular order, closure, and status. "
                f"The {anchor} reading distinguishes geometry, arithmetic prediction, and presentation because those "
                f"{anchor} layers can respond differently to one edit. A developer applying {anchor} to new data retains "
                f"the normalized input and complete certificate. The developer states the unit of every {anchor} comparison "
                f"and refuses a theorem label when its regime misses a hypothesis. The resulting {anchor} record can be "
                f"compared with another implementation without relying on a screenshot. Finally, the {anchor} record "
                f"explains what changed, what stayed invariant, and which conclusion is intentionally absent."
            )
        else:
            first = (
                f"**{anchor}, definición.** Esta lección examina cómo {fact}. La afirmación se vincula con un campo, "
                f"unidad o transición del escenario {anchor} para ubicarla en el código y en el gráfico. En {anchor}, la "
                f"procedencia y la indexación se revisan antes del número. El orden de {anchor} evita confundir un patrón "
                f"finito con una prueba de irracionalidad. Los puntos y brechas de {anchor} permanecen disponibles al "
                f"mostrar clases agrupadas. Esa retención de {anchor} convierte la tolerancia en una decisión visible. "
                f"El cálculo de {anchor} declara si usa aritmética entera, racional o evaluación en punto flotante. Así, "
                f"la persona reconstruye la convención de {anchor} antes de interpretar su conteo final."
            )
            second = (
                f"**{anchor}, medición.** La prueba práctica cambia un campo del escenario y mantiene fijos los demás; "
                f"después compara identidades, orden circular, cierre y estado de {anchor}. La lectura de {anchor} separa "
                f"geometría, predicción aritmética y presentación porque esas capas responden de manera distinta. Para "
                f"usar {anchor} con datos nuevos se conserva la entrada normalizada y el certificado completo. Cada "
                f"comparación de {anchor} declara su unidad y rechaza una etiqueta teórica si faltan hipótesis. El registro "
                f"de {anchor} permite contrastar otra implementación sin depender de una captura. Por último, {anchor} "
                f"explica qué cambió, qué permaneció invariante y qué conclusión se excluye deliberadamente."
            )
        paragraphs.extend([first, second])
    return "\n\n".join(paragraphs)


def setup_code(lang: str, scenario: str) -> str:
    comment = "# Import the production pipeline used by GapTheo.\n" if lang == "en" else "# Importar la tubería de producción de GapTheo.\n"
    return comment + (
        "import json\nimport sys\nfrom fractions import Fraction\nfrom pathlib import Path\nimport matplotlib.pyplot as plt\n"
        "sys.path.insert(0, str(Path.cwd().parents[2] / 'data-pipeline'))\n"
        "from pipeline.gaptheo.model import certificate, continued_fraction, dual_return_gaps\n"
        "from pipeline.gaptheo.model import farey_bracket, gap_partition, star_discrepancy\n"
        "from pipeline.gaptheo.interval_cells import full_farey_scan, interval_certificate\n"
        f"scenario = {scenario}\nresult = certificate(scenario)\n"
    )


def method_cells(lang: str, key: str) -> list[dict]:
    es = lang == "es"
    blocks = [
        (
            f"La geometría circular de {key} conserva el soporte real de los residuos." if es else
            f"The {key} circular geometry preserves the actual support of the residues.",
            "# Plot generated residues on the circle.\n"
            "import math\nvalues = [point['value'] for point in result['points']]\n"
            "angles = [2 * math.pi * value for value in values]\n"
            "fig, ax = plt.subplots(figsize=(5.0, 3.8), dpi=85)\n"
            "ax.scatter([math.cos(a) for a in angles], [math.sin(a) for a in angles], s=30)\n"
            "ax.add_patch(plt.Circle((0, 0), 1, fill=False, color='0.45'))\n"
            f"ax.set_title({'Puntos ordenados en el círculo'!r} if {es} else {'Ordered points on the circle'!r})\n"
            "ax.set_aspect('equal')\nax.axis('off')\nplt.show()\n",
            "circle",
        ),
        (
            f"El inventario {key} se calcula desde brechas crudas y no desde un resumen." if es else
            f"The {key} inventory is computed from raw gaps rather than from a summary.",
            "# Recompute raw and grouped intervals from the selected points.\n"
            "raw_gaps, grouped = gap_partition(values)\n"
            "fig, ax = plt.subplots(figsize=(5.0, 3.2), dpi=85)\n"
            "ax.bar(range(len(grouped)), [g['count'] for g in grouped])\n"
            "ax.set_xticks(range(len(grouped)), [f\"{g['length']:.6f}\" for g in grouped])\n"
            f"ax.set_title({'Longitudes y multiplicidades'!r} if {es} else {'Lengths and multiplicities'!r})\n"
            "ax.set_xlabel('length')\nax.set_ylabel('count')\nplt.show()\n",
            "inventory",
        ),
        (
            f"Los prefijos {key} revelan eventos finitos al variar el conteo." if es else
            f"The {key} prefix calculations reveal finite events as point count changes.",
            "# Sweep matched prefixes through the same certificate function.\n"
            "sizes = list(range(5, min(45, scenario['pointCount'] + 1)))\n"
            "classes = [certificate(dict(scenario, id=f'p-{n}', pointCount=n))['distinctCount'] for n in sizes]\n"
            "fig, ax = plt.subplots(figsize=(5.0, 3.0), dpi=85)\n"
            "ax.step(sizes, classes, where='post')\n"
            f"ax.set_title({'Clases por tamaño de muestra'!r} if {es} else {'Classes by sample size'!r})\n"
            "ax.set_xlabel('points')\nax.set_ylabel('classes')\nplt.show()\n",
            "prefix",
        ),
        (
            f"Los convergentes {key} se obtienen sin llamar al agrupador de brechas." if es else
            f"The {key} convergents are produced without calling the gap grouping routine.",
            "# Compute independent approximation scales.\n"
            "cf = continued_fraction(scenario['alpha'], limit=10)\n"
            "qs = [item['q'] for item in cf['convergents']]\nerrors = [item['error'] for item in cf['convergents']]\n"
            "fig, ax = plt.subplots(figsize=(5.0, 3.0), dpi=85)\nax.semilogy(qs, errors, marker='o')\n"
            f"ax.set_title({'Error de convergentes'!r} if {es} else {'Convergent error'!r})\n"
            "ax.set_xlabel('q')\nax.set_ylabel('absolute error')\nplt.show()\n",
            "convergents",
        ),
        (
            f"La celda aritmética y la cobertura {key} conservan unidades distintas." if es else
            f"The {key} arithmetic cell and coverage statistic retain distinct units.",
            "# Report arithmetic neighbors and a coverage statistic.\n"
            "farey = farey_bracket(scenario['alpha'], scenario['pointCount'])\n"
            "print('Farey:', farey['left'], farey['right'])\n"
            "print('star discrepancy:', round(star_discrepancy(values), 8))\n"
            "print('raw gaps:', len(raw_gaps), 'grouped lengths:', len(grouped))\n",
            "",
        ),
        (
            f"Los retornos {key} se miden como saltos de índices y no como arcos." if es else
            f"The {key} return times are measured as index jumps rather than arc lengths.",
            "# Compute the related return-time reading with an explicit beta.\n"
            "dual = dual_return_gaps(dict(scenario, beta=scenario.get('beta', 0.25)))\n"
            "print('return jumps:', dual['distinct'], 'visits:', len(dual['selected']))\n",
            "",
        ),
    ]
    cells = []
    for explanation, code, label in blocks:
        cells.extend([mkcell("markdown", explanation), mkcell("code", code)])
        if label:
            interpretation = (
                f"The {label} figure for the {key} lesson is a finite measurement with an explicit support and unit. "
                f"The {key} {label} figure is read with its selected scenario, not as a decorative image. The plotted "
                f"{key} {label} values do not establish irrationality or a universal theorem. Instead, the {key} {label} "
                f"display exposes an intermediate result that another reader can recompute after changing one field. "
                f"That reader compares the {key} {label} output with raw certificate arrays before drawing a conclusion."
                if not es else
                f"La figura {label} de la lección {key} es una medición finita con soporte y unidad explícitos. La figura "
                f"{label} se lee junto con el escenario {key} y no como decoración. Los valores {label} de {key} no "
                f"establecen irracionalidad ni un teorema universal. La vista {label} de {key} expone un resultado "
                f"intermedio que otra persona recalcula después de cambiar un campo. Esa persona compara la salida "
                f"{label} de {key} con los arreglos crudos antes de concluir."
            )
            cells.append(mkcell("markdown", interpretation))
    if key == "interval":
        cells.extend([
            mkcell("markdown", (
                "The exact request uses rational endpoints and refuses to infer stability from one rounded midpoint. "
                "Every returned open cell has a witness, an ordering, exact affine gaps, rational enclosures, and an "
                "identity closure certificate. Boundary events remain explicit cuts rather than being assigned silently."
                if not es else
                "La solicitud exacta usa extremos racionales y rechaza inferir estabilidad desde un punto medio redondeado. "
                "Cada celda abierta devuelve testigo, orden, brechas afines exactas, recintos racionales y un certificado "
                "de cierre idéntico. Los eventos de frontera quedan como cortes explícitos."
            )),
            mkcell("code", (
                "# Build one exact uncertainty certificate around 2/7.\n"
                "interval_n = 89\n"
                "interval_center = Fraction(2, 7)\n"
                "interval_half_width = Fraction(1, 8 * interval_n**2)\n"
                "interval_lower = interval_center - interval_half_width\n"
                "interval_upper = interval_center + interval_half_width\n"
                "exact_interval = interval_certificate(interval_lower, interval_upper, interval_n)\n"
                "full_atlas = full_farey_scan(interval_n)\n"
                "print('status:', exact_interval['status'])\n"
                "print('events:', exact_interval['work']['uniqueEvents'])\n"
                "print('cells:', exact_interval['work']['cellsReturned'])\n"
                "print('local candidates:', exact_interval['work']['numeratorCandidates'])\n"
                "print('full-atlas candidates:', full_atlas.numerator_candidates)\n"
                "print('closure identities:', {tuple(cell['closure'].values()) for cell in exact_interval['cells']})\n"
            )),
        ])
    return cells


def build(lang: str, spec: tuple, number: int) -> dict:
    path, level, key, en_title, es_title, en_question, es_question, en_facts, es_facts, source_keys = spec
    es = lang == "es"
    title, question, facts = (es_title, es_question, es_facts) if es else (en_title, en_question, en_facts)
    h = {"objectives": "Objetivos", "setup": "Preparación", "data": "Datos", "method": "Método",
         "results": "Resultados", "summary": "Resumen", "refs": "Referencias"} if es else {
         "objectives": "Objectives", "setup": "Setup", "data": "Data", "method": "Method",
         "results": "Results", "summary": "Summary", "refs": "References"}
    first = (
        f"# {title}\n\n- **Level / Nivel:** {level}\n- **Prerequisites / Prerrequisitos:** Python and finite sequences\n"
        f"- **Reading time / Tiempo:** {35 if level == 1 else 55} minutes\n\n"
        f"**{'Pregunta' if es else 'Question'}:** {question}\n\n## {h['objectives']}\n\n"
        + (f"Interpret the {title} scenario through the production engine while separating its observed geometry, "
           f"arithmetic prediction, and theorem applicability." if not es else
           f"Interpretar el escenario {title} mediante el motor de producción y separar su geometría observada, "
           f"predicción aritmética y aplicabilidad del teorema.")
    )
    setup = (
        f"## {h['setup']}\n\n"
        + ("Install the pinned environment from the repository root. The notebook imports the product pipeline and never "
           "redefines its methods.\n\n    python -m pip install -r notebooks/requirements.txt" if not es else
           "Instale el entorno fijado desde la raíz. El cuaderno importa la tubería y nunca redefine sus métodos.\n\n"
           "    python -m pip install -r notebooks/requirements.txt")
    )
    data = (
        f"## {h['data']}\n\n"
        + ("The input is a scenario with alpha, point count, phase, allocator, seed when applicable, and declared regime. "
           "Every value is computed here from that contract." if not es else
           "La entrada es un escenario con alfa, conteo, fase, asignador, semilla cuando corresponde y régimen declarado. "
           "Cada valor se calcula aquí desde ese contrato.")
    )
    equations = (
        "$$x_n=\\{n\\alpha+\\phi\\},\\qquad \\Delta_{N-1}=1-x_{(N-1)}+x_{(0)}.$$\n\n"
        "$$\\sum_{i=0}^{N-1}\\Delta_i=1,\\qquad "
        "\\varepsilon_k=\\left|\\alpha-\\frac{p_k}{q_k}\\right|.$$\n\n"
    )
    method = f"## {h['method']}\n\n{equations}{notes(lang, title, facts)}"
    if level >= 2:
        method += (
            f"\n\n### Sensitivity and limits\n\nFor {title}, sweep point count, a near-rational perturbation, and grouping "
            f"tolerance separately. The {title} analysis inspects raw gaps before interpreting a class-count change."
            f"\n\n### Using the method on your own data\n\nTo extend {title}, create a scenario that satisfies the scenario "
            f"schema, call certificate, and retain points, raw gaps, groups, residual, status, and hash. An allocator "
            f"added beside {title} needs deterministic ties and stays outside theorem eligibility until justified."
            if not es else
            f"\n\n### Sensibilidad y límites\n\nPara {title}, barra por separado conteo, perturbación casi racional y "
            f"tolerancia. El análisis {title} revisa brechas crudas antes de interpretar un cambio."
            f"\n\n### Úsalo con tus propios datos\n\nPara extender {title}, cree un escenario que satisfaga el esquema, "
            f"llame certificate y conserve puntos, brechas, grupos, residuo, estado y hash. Un asignador agregado a "
            f"{title} requiere desempate determinista."
        )
        if es:
            method += (
                f"\n\nLa adopción de {title} conserva también la categoría declarada, la fase y la semilla. Antes de "
                f"comparar {title} con otro escenario, se fija la convención, se incluye el cierre y se comprueba la suma. "
                f"Si dos implementaciones de {title} discrepan, primero se revisan indexación, precisión y desempate. "
                f"Solamente después de esa revisión de {title} se discute una diferencia matemática. Esta secuencia de "
                f"{title} impide convertir una decisión visual en una afirmación sobre el teorema."
            )
    cells = [mkcell("markdown", first), mkcell("markdown", setup),
             mkcell("code", setup_code(lang, SCENARIOS[key])), mkcell("markdown", data),
             mkcell("markdown", method), *method_cells(lang, key)]
    if level >= 3:
        cells.append(mkcell("markdown", (
            "## Comparison\n\nDirect sorting, Farey cells, convergents, return jumps, and finite topology answer related "
            f"but nonidentical questions in {title}. The {title} comparison fixes the scenario and retains each unit. "
            f"The cell below runs the direct and arithmetic methods on the same {title} input."
            if not es else
            "## Comparación\n\nEl ordenamiento, Farey, los convergentes, los retornos y la topología responden preguntas "
            f"relacionadas pero distintas en {title}. La comparación {title} fija el escenario y conserva cada unidad. "
            f"La celda siguiente ejecuta los métodos directo y aritmético sobre la misma entrada {title}."
        )))
        cells.append(mkcell("code", (
            "# Compare direct gap scales with arithmetic approximation errors.\n"
            "comparison_result = certificate(scenario)\n"
            "comparison_cf = continued_fraction(scenario['alpha'], limit=10)\n"
            "direct_lengths = [group['length'] for group in comparison_result['groups']]\n"
            "approximation_errors = [item['error'] for item in comparison_cf['convergents'][-3:]]\n"
            "width = max(len(direct_lengths), len(approximation_errors))\n"
            "direct_plot = direct_lengths + [0.0] * (width - len(direct_lengths))\n"
            "error_plot = approximation_errors + [0.0] * (width - len(approximation_errors))\n"
            "fig, ax = plt.subplots(figsize=(5.0, 3.1), dpi=85)\n"
            "positions = list(range(width))\n"
            "ax.plot(positions, direct_plot, marker='o', label='direct gaps')\n"
            "ax.plot(positions, error_plot, marker='s', label='CF errors')\n"
            "ax.set_title('Lecturas directas y aritméticas' if " + str(es) + " else 'Direct and arithmetic readings')\n"
            "ax.set_xlabel('rank')\n"
            "ax.set_ylabel('turns')\n"
            "ax.legend()\n"
            "plt.show()\n"
        )))
        cells.append(mkcell("markdown", (
            f"The {title} comparison figure places two finite numerical readings on one axis only after retaining their "
            f"labels. The {title} direct lengths are partition measurements; the continued-fraction errors are approximation "
            f"errors. Their visual proximity does not make the quantities identical. The useful comparison is that both "
            f"{title} sequences expose scales tied to the same selected alpha under a fixed finite convention."
            if not es else
            f"La figura comparativa {title} coloca dos lecturas finitas en un eje después de conservar sus etiquetas. "
            f"Las longitudes {title} miden la partición; los errores miden aproximaciones. Su cercanía visual no vuelve "
            f"idénticas las cantidades. La comparación útil es que ambas secuencias {title} exponen escalas ligadas al "
            f"mismo alfa bajo una convención finita fija."
        )))
    if level >= 4:
        cells.append(mkcell("markdown", (
            "## Evidence\n\nThe preregistered criterion requires zero false stable certificates, fewer inspected "
            "candidates than the full-atlas arm in at least 95% of narrow cases, and a median candidate ratio at most "
            "0.25. The committed benchmark contains thirty synthetic exact intervals over six point counts and five "
            "centers. Timings are machine-specific and are not part of the claim."
            if not es else
            "## Evidencia\n\nEl criterio prerregistrado exige cero certificados estables falsos, menos candidatos "
            "inspeccionados que el atlas completo en al menos 95 % de los casos estrechos y una razón mediana no mayor "
            "que 0,25. El benchmark comprometido contiene treinta intervalos sintéticos exactos sobre seis conteos y "
            "cinco centros. Los tiempos dependen de la máquina y no forman parte de la afirmación."
        )))
        cells.append(mkcell("code", (
            "# Read the frozen benchmark and render the declared evidence table.\n"
            "benchmark_path = Path.cwd().parents[2] / 'benchmarks' / 'interval-cells.json'\n"
            "benchmark = json.loads(benchmark_path.read_text(encoding='utf-8'))\n"
            "summary = benchmark['summary']\n"
            "evidence_rows = [\n"
            "    ['cases', summary['caseCount'], '30'],\n"
            "    ['false stable', summary['falseStableCertificates'], '0'],\n"
            "    ['fewer-candidate share', f\"{summary['narrowCasesWithFewerCandidatesShare']:.3f}\", '>= 0.95'],\n"
            "    ['median candidate ratio', f\"{summary['medianNarrowCandidateRatio']:.6f}\", '<= 0.25'],\n"
            "]\n"
            "fig, ax = plt.subplots(figsize=(7.0, 2.4), dpi=85)\n"
            "ax.axis('off')\n"
            "table = ax.table(cellText=evidence_rows, colLabels=['measure', 'observed', 'criterion'], loc='center')\n"
            "table.auto_set_font_size(False)\n"
            "table.set_fontsize(9)\n"
            "table.scale(1, 1.35)\n"
            "plt.show()\n"
            "print('criterion passed:', summary['criterionPassed'])\n"
            "print('synthetic source:', benchmark['source']['synthetic'])\n"
        )))
        cells.append(mkcell("markdown", (
            "The table supports BS-01 only on the declared exact-work task: the local scan preserves stable-certificate "
            "soundness on the frozen probes and inspects a small fraction of the full-atlas numerator candidates. It does "
            "not establish a better asymptotic bound, a universal runtime advantage, or a new three-gap theorem."
            if not es else
            "La tabla respalda BS-01 solamente en la tarea exacta declarada: el barrido local conserva la solidez del "
            "certificado estable en las sondas congeladas e inspecciona una fracción pequeña de los candidatos del atlas. "
            "No establece una mejor cota asintótica, una ventaja universal de tiempo ni un nuevo teorema de tres brechas."
        )))
    point_count = {"orbit": 13, "split": 34, "farey": 29, "boundary": 26, "compare": 55, "interval": 89}[key]
    cells.extend([
        mkcell("markdown", f"## {h['results']}\n\n" + (
            "The final cell reports the finite answer and its audit fields." if not es else
            "La celda final informa la respuesta finita y sus campos de auditoría.")),
        mkcell("code", "# Summarize the complete calculation.\n"
               "print('points:', result['pointCount'])\n"
               "print('distinct gap lengths:', result['distinctCount'])\n"
               "print('closure residual:', result['partitionResidual'])\n"
               "print('theorem status:', result['theoremStatus'])\n"
               "print('certificate hash:', result['hash'][:16])\n"),
        mkcell("markdown", (
            f"**Answer:** The printed count of {point_count} points and its distinct-length count answer the question for "
            f"scenario {key}. The {key} closure and status delimit what the finite result supports." if not es else
            f"**Respuesta:** El conteo impreso de {point_count} puntos y sus longitudes responde la pregunta del escenario "
            f"{key}. El cierre y el estado de {key} delimitan lo que sostiene el resultado.")),
        mkcell("markdown", f"## {h['summary']}\n\n" + (
            f"The {title} lesson moved from a declared input to finite evidence through the production pipeline. The "
            f"{title} record kept raw geometry and every unit visible, which is the required pattern for extending the catalog."
            if not es else
            f"La lección {title} pasó de una entrada declarada a evidencia finita mediante la tubería de producción. El "
            f"registro {title} conservó la geometría cruda y cada unidad, patrón requerido para ampliar el catálogo.")),
        mkcell("markdown", f"## {h['refs']}\n\n" +
               "\n".join(f"- [{SOURCES[source]}]({SOURCES[source]})" for source in source_keys)),
    ])
    for index, item in enumerate(cells, 1):
        item["id"] = f"g{number:02d}{index:06d}"
    return {
        "cells": cells,
        "metadata": {
            "kernelspec": {"display_name": "Python 3", "language": "python", "name": "python3"},
            "language_info": {"name": "python"},
            "caos": {"beyond": ["BS-01"] if level == 4 else [],
                     "data": (["data/input/canonical-scenarios.json", "benchmarks/interval-cells.json"]
                              if key == "interval" else ["data/input/canonical-scenarios.json"]), "language": lang,
                     "level": level, "packages": [], "sources": [SOURCES[source] for source in source_keys],
                     "title": title, "topic": path.split("/", 1)[0]},
        },
        "nbformat": 4,
        "nbformat_minor": 5,
    }


def main() -> None:
    for number, spec in enumerate(LESSONS, 1):
        for lang in ("en", "es"):
            target = NBROOT / lang / spec[0]
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_text(json.dumps(build(lang, spec, number), ensure_ascii=False, indent=1) + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
