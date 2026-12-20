#!/usr/bin/env python3
"""Generate vector manuscript figures from committed GapTheo artifacts."""
from __future__ import annotations

import json
import sys
from collections import Counter, defaultdict
from fractions import Fraction
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt


ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent / "figures"
sys.path.insert(0, str(ROOT / "data-pipeline"))

from pipeline.gaptheo.model import certificate, continued_fraction, dual_return_gaps  # noqa: E402


def save(name: str) -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(OUT / f"{name}.pdf", bbox_inches="tight")
    plt.close()


def main() -> None:
    scenario = {
        "id": "paper-golden",
        "category": "irrational",
        "alpha": (5**0.5 - 1) / 2,
        "alphaMode": "irrational",
        "pointCount": 55,
        "phase": 0.03,
        "allocator": "rotation",
        "beta": 0.21,
    }
    result = certificate(scenario)
    values = [point["value"] for point in result["points"]]

    angles = [2 * 3.141592653589793 * x for x in values]
    fig, ax = plt.subplots(figsize=(5.2, 4.2))
    ax.scatter([__import__("math").cos(a) for a in angles], [__import__("math").sin(a) for a in angles], s=16)
    ax.add_patch(plt.Circle((0, 0), 1, fill=False, color="0.35"))
    ax.set_aspect("equal")
    ax.axis("off")
    ax.set_title("Finite rotation orbit, N=55")
    save("orbit-circle")

    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.bar(range(len(result["groups"])), [g["count"] for g in result["groups"]], color="0.35")
    ax.set_xticks(range(len(result["groups"])), [f"{g['length']:.6f}" for g in result["groups"]])
    ax.set_xlabel("gap length (turns)")
    ax.set_ylabel("multiplicity")
    ax.set_title("Direct cyclic-gap inventory")
    save("gap-inventory")

    cf = continued_fraction(scenario["alpha"], limit=12)
    conv = cf["convergents"]
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.semilogy([c["q"] for c in conv], [c["error"] for c in conv], marker="o", color="0.2")
    ax.set_xlabel("convergent denominator q")
    ax.set_ylabel("absolute approximation error")
    ax.set_title("Continued-fraction approximation scales")
    save("continued-fraction-errors")

    dual = dual_return_gaps(scenario)
    counts = Counter(dual["jumps"])
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.bar([str(k) for k in sorted(counts)], [counts[k] for k in sorted(counts)], color="0.45")
    ax.set_xlabel("return jump (indices)")
    ax.set_ylabel("multiplicity")
    ax.set_title("Target-interval return jumps")
    save("return-jumps")

    benchmark = json.loads((ROOT / "benchmarks" / "interval-cells.json").read_text(encoding="utf-8"))
    rows = benchmark["rows"]
    by_n: dict[int, list[dict]] = defaultdict(list)
    for row in rows:
        by_n[row["pointCount"]].append(row)

    ns = sorted(by_n)
    median_ratio = [sorted(r["arms"]["adaptiveExactGapCells"]["candidateRatio"] for r in by_n[n])[len(by_n[n]) // 2] for n in ns]
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.semilogy(ns, median_ratio, marker="o", color="0.2")
    ax.axhline(0.25, linestyle="--", color="0.55", label="acceptance maximum")
    ax.set_xlabel("point count N")
    ax.set_ylabel("local/full candidate ratio")
    ax.set_title("Exact local candidate ratio by finite order")
    ax.legend()
    save("candidate-ratio")

    local = [r["arms"]["adaptiveExactGapCells"]["numeratorCandidates"] for r in rows]
    full = [r["arms"]["fullFareyAtlas"]["numeratorCandidates"] for r in rows]
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.scatter(full, local, c=[r["pointCount"] for r in rows], cmap="viridis", s=28)
    ax.set_xscale("log")
    ax.set_yscale("symlog", linthresh=1)
    ax.set_xlabel("full-atlas numerator candidates")
    ax.set_ylabel("local numerator candidates")
    ax.set_title("Paired exact-work comparison")
    save("paired-candidates")

    events = [r["arms"]["adaptiveExactGapCells"]["eventsInRequest"] for r in rows]
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.bar(range(len(rows)), events, color="0.4")
    ax.set_xlabel("frozen case index")
    ax.set_ylabel("exact events in request")
    ax.set_title("Local rational events across thirty cases")
    save("event-counts")

    centers = defaultdict(list)
    for row in rows:
        center = row["id"].split("-", 1)[1]
        centers[center].append(row["arms"]["adaptiveExactGapCells"]["candidateRatio"])
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    names = sorted(centers)
    short_names = {
        "five-thirteenths": "5/13",
        "eight-twenty-one": "8/21",
        "three-eighths": "3/8",
        "seven-nineteenths": "7/19",
        "golden-convergent": "377/610",
    }
    ax.boxplot([centers[name] for name in names], tick_labels=[short_names.get(name, name) for name in names])
    ax.set_xlabel("rational center")
    ax.set_ylabel("local/full candidate ratio")
    ax.set_title("Candidate ratios by rational center family")
    save("center-ratios")

    summary = benchmark["summary"]
    observed = [
        1 - summary["falseStableCertificates"],
        summary["narrowCasesWithFewerCandidatesShare"],
        1 - summary["medianNarrowCandidateRatio"] / 0.25,
    ]
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.bar(["probe check", "fewer-share", "ratio margin"], observed, color=["0.25", "0.4", "0.55"])
    ax.set_ylim(0, 1.05)
    ax.set_ylabel("normalized criterion margin")
    ax.set_title("Frozen acceptance-criterion outcomes")
    save("criterion-outcomes")

    midpoint = [r["arms"]["midpointFloat"]["claimsStable"] for r in rows]
    exact_status = [r["arms"]["adaptiveExactGapCells"]["status"] for r in rows]
    labels = ["midpoint stable", "exact stable", "exact partitioned"]
    values_bar = [sum(midpoint), exact_status.count("stable"), exact_status.count("partitioned")]
    fig, ax = plt.subplots(figsize=(5.6, 3.4))
    ax.bar(labels, values_bar, color="0.4")
    ax.set_ylabel("cases")
    ax.set_title("Midpoint claims and exact interval outcomes")
    ax.tick_params(axis="x", rotation=15)
    save("status-comparison")


if __name__ == "__main__":
    main()
