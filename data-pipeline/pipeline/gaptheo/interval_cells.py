from __future__ import annotations

import hashlib
import json
import math
import time
from dataclasses import dataclass
from fractions import Fraction
from statistics import median
from typing import Any, Iterable

METHOD = "adaptive-exact-gap-cells"
METHOD_VERSION = "0.1.0"
SCHEMA_VERSION = "1.1.0"
MAX_POINT_COUNT = 512
DEFAULT_MAX_CELLS = 4096


@dataclass(frozen=True)
class EventScan:
    events: tuple[Fraction, ...]
    denominators_visited: int
    numerator_candidates: int


def as_fraction(value: Fraction | int | str | dict[str, int]) -> Fraction:
    if isinstance(value, Fraction):
        return value
    if isinstance(value, dict):
        return Fraction(int(value["numerator"]), int(value["denominator"]))
    return Fraction(value)


def rational(value: Fraction) -> dict[str, int]:
    return {"numerator": value.numerator, "denominator": value.denominator}


def _ceil_fraction(value: Fraction) -> int:
    return -((-value.numerator) // value.denominator)


def local_event_scan(lower: Fraction, upper: Fraction, point_count: int) -> EventScan:
    """Enumerate the order events in ``[lower, upper]`` without building the global atlas."""
    events: set[Fraction] = set()
    candidates = 0
    for denominator in range(1, point_count):
        first = _ceil_fraction(lower * denominator)
        last = math.floor(upper * denominator)
        if first > last:
            continue
        candidates += last - first + 1
        for numerator in range(first, last + 1):
            event = Fraction(numerator, denominator)
            if event.denominator < point_count and lower <= event <= upper:
                events.add(event)
    return EventScan(tuple(sorted(events)), max(0, point_count - 1), candidates)


def full_farey_scan(point_count: int) -> EventScan:
    """Materialize the full order-``point_count - 1`` Farey atlas baseline."""
    events: set[Fraction] = set()
    candidates = 0
    for denominator in range(1, point_count):
        candidates += denominator + 1
        for numerator in range(denominator + 1):
            if math.gcd(numerator, denominator) == 1:
                events.add(Fraction(numerator, denominator))
    return EventScan(tuple(sorted(events)), max(0, point_count - 1), candidates)


def is_order_event(value: Fraction, point_count: int) -> bool:
    return 0 <= value <= 1 and value.denominator < point_count


def orbit_order(alpha: Fraction, point_count: int) -> tuple[int, ...]:
    return tuple(sorted(range(point_count), key=lambda index: ((index * alpha) % 1, index)))


def _affine_gap(start: int, end: int, witness: Fraction, wrap: bool) -> tuple[int, int]:
    start_floor = math.floor(start * witness)
    end_floor = math.floor(end * witness)
    slope = end - start
    intercept = start_floor - end_floor + (1 if wrap else 0)
    return slope, intercept


def evaluate_affine(slope: int, intercept: int, alpha: Fraction) -> Fraction:
    return slope * alpha + intercept


def build_cell(lower: Fraction, upper: Fraction, point_count: int) -> dict[str, Any]:
    if not lower < upper:
        raise ValueError("a cell must have positive width")
    witness = (lower + upper) / 2
    if is_order_event(witness, point_count):
        witness = Fraction(lower.numerator + upper.numerator, lower.denominator + upper.denominator)
    ordering = orbit_order(witness, point_count)
    gaps: list[dict[str, Any]] = []
    closure_slope = 0
    closure_intercept = 0
    for position, start in enumerate(ordering):
        end = ordering[(position + 1) % point_count]
        wrap = position == point_count - 1
        slope, intercept = _affine_gap(start, end, witness, wrap)
        left = evaluate_affine(slope, intercept, lower)
        right = evaluate_affine(slope, intercept, upper)
        gaps.append(
            {
                "startIndex": start,
                "endIndex": end,
                "slope": slope,
                "intercept": intercept,
                "minimum": rational(min(left, right)),
                "maximum": rational(max(left, right)),
            }
        )
        closure_slope += slope
        closure_intercept += intercept
    if (closure_slope, closure_intercept) != (0, 1):
        raise AssertionError("affine gaps do not close identically")
    return {
        "lower": rational(lower),
        "upper": rational(upper),
        "witness": rational(witness),
        "ordering": list(ordering),
        "gaps": gaps,
        "closure": {"slope": closure_slope, "intercept": closure_intercept},
    }


def _request(lower: Fraction, upper: Fraction, point_count: int) -> dict[str, Any]:
    return {"lower": rational(lower), "upper": rational(upper), "pointCount": point_count}


def _finish(payload: dict[str, Any]) -> dict[str, Any]:
    encoded = json.dumps(payload, sort_keys=True, separators=(",", ":")).encode("utf-8")
    return {**payload, "hash": hashlib.sha256(encoded).hexdigest()}


def _refusal(lower: Fraction, upper: Fraction, point_count: int, reason: str) -> dict[str, Any]:
    return _finish(
        {
            "schemaVersion": SCHEMA_VERSION,
            "method": METHOD,
            "methodVersion": METHOD_VERSION,
            "request": _request(lower, upper, point_count),
            "status": "refused",
            "reason": reason,
            "events": [],
            "cells": [],
            "work": {
                "denominatorsVisited": 0,
                "numeratorCandidates": 0,
                "uniqueEvents": 0,
                "cellsReturned": 0,
            },
        }
    )


def interval_certificate(
    lower: Fraction | int | str | dict[str, int],
    upper: Fraction | int | str | dict[str, int],
    point_count: int,
    *,
    max_cells: int = DEFAULT_MAX_CELLS,
) -> dict[str, Any]:
    lo = as_fraction(lower)
    hi = as_fraction(upper)
    if point_count < 2:
        return _refusal(lo, hi, point_count, "point-count-below-minimum")
    if point_count > MAX_POINT_COUNT:
        return _refusal(lo, hi, point_count, "point-count-above-reference-limit")
    if lo > hi:
        return _refusal(lo, hi, point_count, "reversed-bounds")
    if lo < 0 or hi > 1:
        return _refusal(lo, hi, point_count, "bounds-outside-unit-interval")

    scan = local_event_scan(lo, hi, point_count)
    events = list(scan.events)
    if lo == hi:
        status = "boundary" if is_order_event(lo, point_count) else "stable"
        cells: list[dict[str, Any]] = []
    else:
        cuts = sorted({lo, hi, *events})
        cell_count = sum(a < b for a, b in zip(cuts, cuts[1:]))
        if cell_count > max_cells:
            return _refusal(lo, hi, point_count, "cell-limit-exceeded")
        cells = [build_cell(a, b, point_count) for a, b in zip(cuts, cuts[1:]) if a < b]
        status = "partitioned" if events else "stable"

    return _finish(
        {
            "schemaVersion": SCHEMA_VERSION,
            "method": METHOD,
            "methodVersion": METHOD_VERSION,
            "request": _request(lo, hi, point_count),
            "status": status,
            "reason": None,
            "events": [rational(event) for event in events],
            "cells": cells,
            "work": {
                "denominatorsVisited": scan.denominators_visited,
                "numeratorCandidates": scan.numerator_candidates,
                "uniqueEvents": len(events),
                "cellsReturned": len(cells),
            },
        }
    )


def midpoint_float_stable(lower: Fraction, upper: Fraction, point_count: int) -> bool:
    midpoint = float((lower + upper) / 2)
    values = sorted((index * midpoint) % 1 for index in range(point_count))
    gaps = [
        (values[(index + 1) % point_count] - value) % 1
        for index, value in enumerate(values)
    ]
    groups: list[float] = []
    for gap in sorted(gaps):
        if not groups or abs(groups[-1] - gap) >= 1e-8:
            groups.append(gap)
    return len(groups) <= 3


def exact_probes(lower: Fraction, upper: Fraction) -> tuple[Fraction, ...]:
    if lower == upper:
        return (lower,)
    width = upper - lower
    return (lower + width / 4, lower + width / 2, lower + 3 * width / 4)


def stable_certificate_is_sound(certificate: dict[str, Any]) -> bool:
    if certificate["status"] != "stable" or not certificate["cells"]:
        return True
    cell = certificate["cells"][0]
    lower = as_fraction(cell["lower"])
    upper = as_fraction(cell["upper"])
    ordering = tuple(cell["ordering"])
    for alpha in exact_probes(lower, upper):
        if orbit_order(alpha, certificate["request"]["pointCount"]) != ordering:
            return False
        for gap in cell["gaps"]:
            value = evaluate_affine(gap["slope"], gap["intercept"], alpha)
            if not as_fraction(gap["minimum"]) <= value <= as_fraction(gap["maximum"]):
                return False
    return True


def run_benchmark(cases: Iterable[dict[str, Any]]) -> dict[str, Any]:
    rows: list[dict[str, Any]] = []
    for case in cases:
        lower = as_fraction(case["lower"])
        upper = as_fraction(case["upper"])
        point_count = int(case["pointCount"])

        start = time.perf_counter_ns()
        proposed = interval_certificate(lower, upper, point_count)
        proposed_ns = time.perf_counter_ns() - start

        start = time.perf_counter_ns()
        full = full_farey_scan(point_count)
        restricted = tuple(event for event in full.events if lower <= event <= upper)
        full_ns = time.perf_counter_ns() - start

        start = time.perf_counter_ns()
        midpoint_claim = midpoint_float_stable(lower, upper, point_count)
        midpoint_ns = time.perf_counter_ns() - start

        local_candidates = proposed["work"]["numeratorCandidates"]
        ratio = local_candidates / full.numerator_candidates
        rows.append(
            {
                "id": case["id"],
                "synthetic": True,
                "lower": rational(lower),
                "upper": rational(upper),
                "pointCount": point_count,
                "widthAtMostInverseSquare": upper - lower <= Fraction(1, point_count**2),
                "arms": {
                    "midpointFloat": {"claimsStable": midpoint_claim, "elapsedNs": midpoint_ns},
                    "fullFareyAtlas": {
                        "eventsInRequest": len(restricted),
                        "numeratorCandidates": full.numerator_candidates,
                        "elapsedNs": full_ns,
                    },
                    "adaptiveExactGapCells": {
                        "status": proposed["status"],
                        "soundStable": stable_certificate_is_sound(proposed),
                        "eventsInRequest": proposed["work"]["uniqueEvents"],
                        "numeratorCandidates": local_candidates,
                        "candidateRatio": ratio,
                        "elapsedNs": proposed_ns,
                    },
                },
            }
        )

    narrow = [row for row in rows if row["widthAtMostInverseSquare"]]
    ratios = [row["arms"]["adaptiveExactGapCells"]["candidateRatio"] for row in narrow]
    fewer_share = sum(ratio < 1 for ratio in ratios) / len(ratios) if ratios else 0
    false_stable = sum(
        not row["arms"]["adaptiveExactGapCells"]["soundStable"]
        for row in rows
        if row["arms"]["adaptiveExactGapCells"]["status"] == "stable"
    )
    summary = {
        "caseCount": len(rows),
        "narrowCaseCount": len(narrow),
        "falseStableCertificates": false_stable,
        "narrowCasesWithFewerCandidatesShare": fewer_share,
        "medianNarrowCandidateRatio": median(ratios) if ratios else None,
    }
    summary["criterionPassed"] = (
        false_stable == 0
        and bool(ratios)
        and fewer_share >= 0.95
        and summary["medianNarrowCandidateRatio"] <= 0.25
    )
    return {"protocolVersion": "1.0.0", "criterion": {"maxFalseStable": 0, "minFewerShare": 0.95, "maxMedianCandidateRatio": 0.25}, "summary": summary, "rows": rows}
