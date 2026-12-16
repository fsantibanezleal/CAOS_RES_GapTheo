#!/usr/bin/env python3
from __future__ import annotations

import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "data-pipeline"))

from pipeline.gaptheo.interval_benchmark import build  # noqa: E402


def main() -> int:
    destination = ROOT / "benchmarks" / "interval-cells.json"
    destination.parent.mkdir(parents=True, exist_ok=True)
    result = build(ROOT)
    destination.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8", newline="\n")
    summary = result["summary"]
    print(json.dumps(summary, indent=2))
    return 0 if summary["criterionPassed"] else 1


if __name__ == "__main__":
    raise SystemExit(main())
