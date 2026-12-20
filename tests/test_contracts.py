from __future__ import annotations

import json
import hashlib
from fractions import Fraction
from pathlib import Path

import jsonschema

from pipeline.gaptheo.interval_cells import interval_certificate

ROOT = Path(__file__).resolve().parents[1]


def test_committed_scenario_example_matches_the_scenario_contract() -> None:
    example = json.loads((ROOT / "contracts" / "examples" / "golden-baseline.json").read_text(encoding="utf-8"))
    schema = json.loads((ROOT / "contracts" / "scenario.schema.json").read_text(encoding="utf-8"))
    jsonschema.validate(example, schema)


def test_every_baked_certificate_matches_the_certificate_contract() -> None:
    paths = sorted((ROOT / "data" / "artifacts").glob("*.json"))
    paths = [path for path in paths if path.name not in {"benchmark.json", "method-registry.json"}]
    assert len(paths) == 12
    schema = json.loads((ROOT / "contracts" / "certificate.schema.json").read_text(encoding="utf-8"))
    for path in paths:
        jsonschema.validate(json.loads(path.read_text(encoding="utf-8")), schema)


def test_adversarial_interval_certificate_example_matches_its_contract() -> None:
    example = json.loads((ROOT / "contracts" / "examples" / "interval-stable.json").read_text(encoding="utf-8"))
    schema = json.loads((ROOT / "contracts" / "interval-certificate.schema.json").read_text(encoding="utf-8"))
    jsonschema.validate(example, schema)
    assert all(isinstance(value, int) for gap in example["cells"][0]["gaps"] for value in (gap["slope"], gap["intercept"]))
    generated = interval_certificate(Fraction(3, 10), Fraction(31, 100), 3)
    assert generated == example
    unhashed = {key: value for key, value in generated.items() if key != "hash"}
    encoded = json.dumps(unhashed, sort_keys=True, separators=(",", ":")).encode("utf-8")
    assert generated["hash"] == hashlib.sha256(encoded).hexdigest()
    refused = interval_certificate(Fraction(1, 10), Fraction(1, 5), 513)
    jsonschema.validate(refused, schema)
    assert refused["status"] == "refused" and not refused["cells"]


def test_catalog_history_and_schema_lock_cover_the_public_contracts() -> None:
    catalog = (ROOT / "docs" / "contracts" / "catalog.md").read_text(encoding="utf-8")
    lock = json.loads((ROOT / "docs" / "contracts" / "versions.lock.json").read_text(encoding="utf-8"))
    assert set(lock) == {"scenario", "certificate", "interval-certificate"}
    assert "| scenario | 1.0.0 |" in catalog
    assert "| certificate | 1.0.0 |" in catalog
    assert "| interval-certificate | 1.1.0 |" in catalog
