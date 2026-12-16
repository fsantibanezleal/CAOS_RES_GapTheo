from __future__ import annotations

from fractions import Fraction

from pipeline.gaptheo.interval_cells import (
    as_fraction,
    evaluate_affine,
    exact_probes,
    full_farey_scan,
    interval_certificate,
    local_event_scan,
    orbit_order,
)


def test_adversarial_local_events_equal_the_restricted_full_farey_set() -> None:
    intervals = [(Fraction(3, 10), Fraction(31, 100)), (Fraction(5, 13), Fraction(2, 5)), (Fraction(0), Fraction(1))]
    for point_count in (3, 8, 21, 34):
        full = full_farey_scan(point_count).events
        for lower, upper in intervals:
            expected = tuple(event for event in full if lower <= event <= upper)
            assert local_event_scan(lower, upper, point_count).events == expected


def test_adversarial_cell_order_and_affine_closure_hold_for_exact_probes() -> None:
    certificate = interval_certificate(Fraction(3001, 10000), Fraction(3009, 10000), 17)
    assert certificate["status"] == "stable"
    for cell in certificate["cells"]:
        assert cell["closure"] == {"slope": 0, "intercept": 1}
        for alpha in exact_probes(as_fraction(cell["lower"]), as_fraction(cell["upper"])):
            assert orbit_order(alpha, 17) == tuple(cell["ordering"])


def test_adversarial_gap_enclosures_contain_exact_probe_values() -> None:
    certificate = interval_certificate(Fraction(5, 13) - Fraction(1, 1000), Fraction(5, 13) + Fraction(1, 1000), 14)
    assert certificate["status"] == "partitioned"
    for cell in certificate["cells"]:
        for alpha in exact_probes(as_fraction(cell["lower"]), as_fraction(cell["upper"])):
            for gap in cell["gaps"]:
                value = evaluate_affine(gap["slope"], gap["intercept"], alpha)
                assert as_fraction(gap["minimum"]) <= value <= as_fraction(gap["maximum"])


def test_adversarial_event_straddling_intervals_never_receive_stable_status() -> None:
    for event in (Fraction(5, 13), Fraction(8, 21)):
        straddling = interval_certificate(event - Fraction(1, 10000), event + Fraction(1, 10000), event.denominator + 1)
        assert straddling["status"] == "partitioned"
        assert event in [as_fraction(value) for value in straddling["events"]]
        boundary = interval_certificate(event, event, event.denominator + 1)
        assert boundary["status"] == "boundary"
        assert not boundary["cells"]


def test_adversarial_invalid_and_oversized_requests_fail_closed() -> None:
    requests = [
        (Fraction(2, 5), Fraction(1, 5), 12, "reversed-bounds"),
        (Fraction(-1, 10), Fraction(1, 5), 12, "bounds-outside-unit-interval"),
        (Fraction(1, 10), Fraction(1, 5), 1, "point-count-below-minimum"),
        (Fraction(1, 10), Fraction(1, 5), 513, "point-count-above-reference-limit"),
    ]
    for lower, upper, point_count, reason in requests:
        result = interval_certificate(lower, upper, point_count)
        assert result["status"] == "refused"
        assert result["reason"] == reason
        assert not result["events"] and not result["cells"]
    limited = interval_certificate(Fraction(1, 100), Fraction(99, 100), 100, max_cells=2)
    assert limited["status"] == "refused" and limited["reason"] == "cell-limit-exceeded"
