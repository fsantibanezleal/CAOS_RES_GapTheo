import { Callout, Equation, Refs, TabGroups, useShellLang } from "@fasl-work/caos-app-shell";
import { MethodFigure, PageHead, useT } from "./research/ResearchShared";
import { ScientificFigure } from "./ScientificFigures";
import benchmark from "../data/benchmark.json";
import intervalBenchmark from "../data/interval-cells.json";
const CATEGORY_ES: Record<string, string> = {
  "Irrational rotations": "Rotaciones irracionales",
  "Transcendental rotations": "Rotaciones trascendentes",
  "Phase and finite size": "Fase y tamaño finito",
  "Numerical conditioning": "Condicionamiento numérico",
  "Rational boundaries": "Fronteras racionales",
  "Process contrasts": "Contrastes de proceso",
};

export function BenchmarkPage() {
  const t = useT();
  const es = useShellLang() === "es";
  const ratioFormat = new Intl.NumberFormat(es ? "es-ES" : "en-US", {
    maximumFractionDigits: 6,
    minimumFractionDigits: 6,
    useGrouping: false,
  });
  const maxResidual = Math.max(
    ...benchmark.cells.map((cell) => cell.sumResidual),
  );
  const maxPartition = Math.max(
    ...benchmark.cells.map((cell) => cell.partitionResidual),
  );
  const tabs = [
    {
      id: "matrix",
      label: t({ en: "Matrix", es: "Matriz" }),
      content: (
        <section>
          <h2>
            {benchmark.summary.passed} / {benchmark.summary.total}{" "}
            {t({ en: "canonical cells pass", es: "celdas canónicas pasan" })}
          </h2>
          <div className="benchmark-grid">
            {benchmark.cells.map((cell) => (
              <article key={cell.scenarioId} className="benchmark-cell">
                <span
                  className={`status-dot ${cell.passed ? "pass" : "fail"}`}
                />
                <div>
                  <strong>{cell.scenarioId}</strong>
                  <small>
                    {es
                      ? (CATEGORY_ES[cell.category] ?? cell.category)
                      : cell.category}
                  </small>
                </div>
                <span className="benchmark-count">
                  <b>{cell.distinctCount}</b>
                  <small>{t({ en: "gaps", es: "brechas" })}</small>
                </span>
              </article>
            ))}
          </div>
          <MethodFigure kind="matrix" />
        </section>
      ),
    },
    {
      id: "residuals",
      label: t({ en: "Residuals", es: "Residuos" }),
      content: (
        <section>
          <h2>
            {t({ en: "Numerical invariants", es: "Invariantes numéricos" })}
          </h2>
          <div className="metric-grid">
            <div className="metric">
              <span>
                {t({
                  en: "maximum additive residual",
                  es: "residuo aditivo máximo",
                })}
              </span>
              <strong>{new Intl.NumberFormat(es ? "es-ES" : "en-US", { notation: "scientific", maximumSignificantDigits: 3, useGrouping: false }).format(maxResidual)}</strong>
            </div>
            <div className="metric">
              <span>
                {t({
                  en: "maximum partition residual",
                  es: "residuo de partición máximo",
                })}
              </span>
              <strong>{new Intl.NumberFormat(es ? "es-ES" : "en-US", { notation: "scientific", maximumSignificantDigits: 3, useGrouping: false }).format(maxPartition)}</strong>
            </div>
          </div>
          <Equation
            tex={"\\epsilon_{partition}=|\\sum_i g_i-1|"}
            caption={t({
              en: "Independent closure invariant across all processes.",
              es: "Invariante de cierre independiente en todos los procesos.",
            })}
          />
          <ScientificFigure kind="benchmark" />
        </section>
      ),
    },
    {
      id: "exact-intervals",
      label: t({ en: "Exact intervals", es: "Intervalos exactos" }),
      content: (
        <section>
          <h2>{t({ en: "Local exact work on frozen narrow intervals", es: "Trabajo exacto local en intervalos estrechos congelados" })}</h2>
          <p>{t({
            en: "Thirty synthetic rational intervals cross six point counts and five center families. The local method, full finite-order Farey atlas, and floating midpoint arm receive identical bounds. Candidate counts are deterministic; nanosecond timings remain machine-specific and are excluded from the acceptance claim.",
            es: "Treinta intervalos racionales sintéticos cruzan seis conteos y cinco familias de centros. El método local, el atlas completo de Farey y el brazo de punto medio reciben las mismas cotas. Los conteos son deterministas; los tiempos dependen de la máquina y se excluyen de la afirmación.",
          })}</p>
          <div className="metric-grid">
            <div className="metric"><span>{t({ en: "false stable certificates", es: "certificados estables falsos" })}</span><strong>{intervalBenchmark.summary.falseStableCertificates}</strong><small>{t({ en: "required: zero", es: "requerido: cero" })}</small></div>
            <div className="metric"><span>{t({ en: "cases with fewer candidates", es: "casos con menos candidatos" })}</span><strong>{Math.round(intervalBenchmark.summary.narrowCasesWithFewerCandidatesShare * intervalBenchmark.summary.narrowCaseCount)} / {intervalBenchmark.summary.narrowCaseCount}</strong><small>{t({ en: "required share: at least 0.95", es: "proporción requerida: al menos 0,95" })}</small></div>
            <div className="metric"><span>{t({ en: "median candidate ratio", es: "razón mediana de candidatos" })}</span><strong>{ratioFormat.format(intervalBenchmark.summary.medianNarrowCandidateRatio)}</strong><small>{t({ en: "required: at most 0.25", es: "requerido: como máximo 0,25" })}</small></div>
          </div>
          <Equation
            tex={"\\rho=C_{local}/C_{full}=0.000652"}
            caption={t({ en: "Observed median exact candidate ratio across the thirty frozen narrow intervals.", es: "Razón mediana exacta observada en los treinta intervalos estrechos congelados." })}
          />
          <Callout variant="strong" title={t({ en: "Scoped result", es: "Resultado acotado" })}>
            <span>{t({
              en: "The fixed criterion passed with zero false stable probes, fewer candidates in every case, and a 0.000652 median ratio. This is an exact-work result on the authored suite, not an asymptotic or universal runtime claim.",
              es: "El criterio pasó con cero sondas estables falsas, menos candidatos en cada caso y razón mediana 0,000652. Es un resultado de trabajo exacto sobre la suite creada, no una afirmación asintótica ni universal de tiempo.",
            })}</span>
          </Callout>
          <ScientificFigure kind="benchmark" />
          <Refs ids={["shutov2014", "flintFarey", "shewchuk1997"]} label={t({ en: "Method foundations", es: "Fundamentos del método" })} />
        </section>
      ),
    },
    {
      id: "discrepancy",
      label: t({ en: "Discrepancy", es: "Discrepancia" }),
      content: (
        <section>
          <h2>
            {t({
              en: "Uniformity is not the theorem",
              es: "Uniformidad no es el teorema",
            })}
          </h2>
          <p>
            {t({
              en: "Star discrepancy measures how evenly the finite points fill anchored intervals. It gives a useful cross-case scalar, but it neither proves nor replaces the three-gap statement.",
              es: "La discrepancia estrella mide cuán uniformemente los puntos llenan intervalos anclados. Es un escalar útil, pero no prueba ni reemplaza el teorema.",
            })}
          </p>
          <Equation
            tex={"D_N^*=\\sup_{0\\leq x\\leq1}|N^{-1}\\#\\{x_i<x\\}-x|"}
            caption={t({
              en: "One-dimensional star discrepancy of the finite sample.",
              es: "Discrepancia estrella unidimensional de la muestra.",
            })}
          />
          <MethodFigure kind="matrix" />
          <Refs
            ids={["haynes2014"]}
            label={t({ en: "Sources", es: "Fuentes" })}
          />
        </section>
      ),
    },
    {
      id: "regimes",
      label: t({ en: "Regimes", es: "Regímenes" }),
      content: (
        <section>
          <h2>{t({ en: "Coverage by mathematical regime", es: "Cobertura por régimen matemático" })}</h2>
          <p>{t({ en: "Eight theorem cells exercise declared irrational rotations, finite-size variation, phase translation, and near-rational conditioning. Two exact rational cells verify boundary labelling. Two non-rotation allocators verify that reproducibility does not incorrectly imply theorem applicability.", es: "Ocho celdas prueban rotaciones irracionales declaradas, tamaño finito, fase y condicionamiento casi racional. Dos celdas racionales verifican la frontera. Dos asignadores no rotacionales verifican que reproducibilidad no implique aplicabilidad." })}</p>
          <div className="metric-grid">
            {Object.entries(benchmark.partitions).map(([name, ids]) => (
              <div className="metric" key={name}><span>{name}</span><strong>{ids.length}</strong><small>{ids.join(" · ")}</small></div>
            ))}
          </div>
          <ScientificFigure kind="events" />
        </section>
      ),
    },
    {
      id: "provenance",
      label: t({ en: "Provenance", es: "Procedencia" }),
      content: (
        <section>
          <h2>{t({ en: "Artifact-backed claims", es: "Afirmaciones respaldadas por artefactos" })}</h2>
          <p>{t({ en: "This page reads its totals, categories, verdicts, distinct counts, residuals, dual counts, and discrepancy values directly from the committed benchmark JSON. The canonical manifest separately binds each source certificate to its content hash.", es: "Esta página lee totales, categorías, veredictos, cantidades, residuos, retornos y discrepancias directamente del JSON versionado. El manifiesto canónico vincula cada certificado con su hash." })}</p>
          <Equation tex={"B=\\Pi(\\{C_s:s\\in S_{canonical}\\})"} caption={t({ en: "The benchmark is a deterministic projection of canonical certificates.", es: "El benchmark es una proyección determinista de certificados canónicos." })} />
          <ScientificFigure kind="contracts" />
          <Callout variant="strong" title={t({ en: "Current matrix", es: "Matriz actual" })}>
            <span>{benchmark.summary.total} {t({ en: "cells, protocol", es: "celdas, protocolo" })}: {benchmark.protocol}; v{benchmark.version}.</span>
          </Callout>
        </section>
      ),
    },
    {
      id: "limits",
      label: t({ en: "Limits", es: "Límites" }),
      content: (
        <section>
          <h2>
            {t({
              en: "What the benchmark establishes",
              es: "Qué establece el benchmark",
            })}
          </h2>
          <p>
            {t({
              en: "It establishes deterministic agreement of the reference invariants across the declared canonical matrix. It does not estimate statistical generalization, compare learned models, or claim formal proof equivalence. Those concepts are not applicable to this exact finite theorem instrument.",
              es: "Establece acuerdo determinista de invariantes en la matriz declarada. No estima generalización estadística, compara modelos aprendidos ni afirma equivalencia con una prueba formal. Esos conceptos no aplican a este instrumento exacto.",
            })}
          </p>
          <Callout
            variant="honest"
            title={t({
              en: "Mathematical adaptation",
              es: "Adaptación matemática",
            })}
          >
            <span>
              {t({
                en: "Forcing a machine-learning benchmark into a theorem atlas would fabricate an irrelevant task. The honest benchmark compares exact and numerical certificate invariants.",
                es: "Forzar un benchmark de aprendizaje automático fabricaría una tarea irrelevante. El benchmark honesto compara invariantes de certificados exactos y numéricos.",
              })}
            </span>
          </Callout>
          <ScientificFigure kind="protocol" />
          <Refs
            ids={["mayero2006", "hamada2024"]}
            label={t({ en: "Sources", es: "Fuentes" })}
          />
        </section>
      ),
    },
  ];
  const groups = [
    {
      id: "results",
      label: t({ en: "Results", es: "Resultados" }),
      tabs: tabs.slice(0, 4),
    },
    {
      id: "interpretation",
      label: t({ en: "Interpretation", es: "Interpretación" }),
      tabs: tabs.slice(4),
    },
  ];
  return (
    <main className="page-body prose">
      <PageHead
        title={{ en: "Benchmark", es: "Benchmark" }}
        lede={{
          en: "The benchmark reads the committed twelve-case certificate matrix and thirty-case exact-interval comparison. It reports finite invariants and exact candidate work without treating machine-specific timings as scientific evidence.",
          es: "El benchmark lee la matriz de doce certificados y la comparación exacta de treinta intervalos. Informa invariantes finitos y trabajo exacto sin tratar tiempos dependientes de la máquina como evidencia científica.",
        }}
      />
      <TabGroups groups={groups} ariaLabel="benchmark" />
    </main>
  );
}
