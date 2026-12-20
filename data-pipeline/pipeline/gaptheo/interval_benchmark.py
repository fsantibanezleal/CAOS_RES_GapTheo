from __future__ import annotations

import hashlib
import json
import platform
from fractions import Fraction
from pathlib import Path
from typing import Any

from .interval_cells import rational, run_benchmark


def canonical_hash(value: object) -> str:
    payload = json.dumps(value, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return hashlib.sha256(payload).hexdigest()


def build(root: Path) -> dict[str, Any]:
    source_path = root / "data" / "input" / "interval-benchmark-cases.json"
    source = json.loads(source_path.read_text(encoding="utf-8"))
    cases: list[dict[str, Any]] = []
    for point_count in source["pointCounts"]:
        half_width = Fraction(1, 8 * point_count**2)
        for center in source["centers"]:
            midpoint = Fraction(center["numerator"], center["denominator"])
            cases.append(
                {
                    "id": f"n{point_count}-{center['id']}",
                    "lower": midpoint - half_width,
                    "upper": midpoint + half_width,
                    "pointCount": point_count,
                }
            )
    result = run_benchmark(cases)
    result["source"] = {
        "path": "data/input/interval-benchmark-cases.json",
        "sha256": canonical_hash(source),
        "synthetic": True,
        "cases": [
            {
                "id": case["id"],
                "lower": rational(case["lower"]),
                "upper": rational(case["upper"]),
                "pointCount": case["pointCount"],
            }
            for case in cases
        ],
    }
    result["runtime"] = {
        "python": platform.python_version(),
        "implementation": platform.python_implementation(),
        "platform": platform.platform(),
        "timingsAreMachineSpecific": True,
    }
    result["hash"] = canonical_hash(result)
    return result
