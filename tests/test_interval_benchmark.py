from __future__ import annotations

import json
from pathlib import Path

from pipeline.gaptheo.interval_benchmark import build, canonical_hash

ROOT = Path(__file__).resolve().parents[1]
ARTIFACT = ROOT / "benchmarks" / "interval-cells.json"
FRONTEND_ARTIFACT = ROOT / "frontend" / "src" / "data" / "interval-cells.json"


def test_adversarial_benchmark_preserves_protocol_and_reports_every_arm() -> None:
    artifact = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    source = json.loads((ROOT / artifact["source"]["path"]).read_text(encoding="utf-8"))
    assert artifact["protocolVersion"] == source["protocolVersion"] == "1.0.0"
    assert artifact["source"]["sha256"] == canonical_hash(source)
    assert artifact["source"]["synthetic"] is True
    assert len(artifact["rows"]) == len(source["centers"]) * len(source["pointCounts"])
    for row in artifact["rows"]:
        assert set(row["arms"]) == {"midpointFloat", "fullFareyAtlas", "adaptiveExactGapCells"}
        for arm in row["arms"].values():
            assert isinstance(arm["elapsedNs"], int) and arm["elapsedNs"] >= 0


def test_adversarial_preregistered_acceptance_is_computed_from_held_out_rows() -> None:
    artifact = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    rows = [row for row in artifact["rows"] if row["widthAtMostInverseSquare"]]
    ratios = sorted(row["arms"]["adaptiveExactGapCells"]["candidateRatio"] for row in rows)
    middle = len(ratios) // 2
    measured_median = (ratios[middle - 1] + ratios[middle]) / 2 if len(ratios) % 2 == 0 else ratios[middle]
    false_stable = sum(
        not row["arms"]["adaptiveExactGapCells"]["soundStable"]
        for row in artifact["rows"]
        if row["arms"]["adaptiveExactGapCells"]["status"] == "stable"
    )
    fewer_share = sum(ratio < 1 for ratio in ratios) / len(ratios)
    expected = false_stable == 0 and fewer_share >= 0.95 and measured_median <= 0.25
    assert artifact["criterion"] == {
        "maxFalseStable": 0,
        "minFewerShare": 0.95,
        "maxMedianCandidateRatio": 0.25,
    }
    assert artifact["summary"]["falseStableCertificates"] == false_stable
    assert artifact["summary"]["narrowCasesWithFewerCandidatesShare"] == fewer_share
    assert artifact["summary"]["medianNarrowCandidateRatio"] == measured_median
    assert artifact["summary"]["criterionPassed"] is expected
    assert expected, "the preregistered BS-01 work criterion was not met"


def test_generated_benchmark_keeps_the_same_protocol_and_verdict() -> None:
    regenerated = build(ROOT)
    committed = json.loads(ARTIFACT.read_text(encoding="utf-8"))
    assert regenerated["source"]["sha256"] == committed["source"]["sha256"]
    assert regenerated["summary"] == committed["summary"]


def test_browser_projection_is_the_exact_committed_interval_benchmark() -> None:
    assert FRONTEND_ARTIFACT.read_bytes() == ARTIFACT.read_bytes()
