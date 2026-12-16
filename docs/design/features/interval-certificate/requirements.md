# Requirements: exact uncertainty intervals

Status: planned

EARS requirements for Adaptive Exact Gap Cells. The internal BS-01 and M-13
identifiers remain in design and metadata; reader-visible surfaces use the
method name.

| ID | Requirement | Gate |
|---|---|---|
| AGC-001 | WHEN rational bounds and a point count are valid, THE reference engine SHALL enumerate every reduced ordering event with denominator below the point count inside the closed interval and SHALL enumerate no event outside it. | `tests/test_interval_cells.py::test_adversarial_local_events_equal_the_restricted_full_farey_set` |
| AGC-002 | FOR EACH returned open cell, THE reference engine SHALL return one exact cyclic ordering and exact affine gap forms whose coefficients sum identically to one. | `tests/test_interval_cells.py::test_adversarial_cell_order_and_affine_closure_hold_for_exact_probes` |
| AGC-003 | FOR EACH affine gap form, THE certificate SHALL return a rational enclosure containing its value for every alpha in the closed cell bounds. | `tests/test_interval_cells.py::test_adversarial_gap_enclosures_contain_exact_probe_values` |
| AGC-004 | WHEN the input interval contains an ordering event, THE engine SHALL return `partitioned` or `boundary` and SHALL NOT return a stable whole-interval certificate. | `tests/test_interval_cells.py::test_adversarial_event_straddling_intervals_never_receive_stable_status` |
| AGC-005 | WHEN input bounds are invalid or a declared resource limit is exceeded, THE engine SHALL return a typed refusal reason and SHALL NOT substitute floating-point output. | `tests/test_interval_cells.py::test_adversarial_invalid_and_oversized_requests_fail_closed` |
| AGC-006 | THE full-atlas, midpoint and Adaptive Exact Gap Cells arms SHALL run on the same frozen benchmark cases and SHALL report soundness, coverage, exact work counters and end-to-end time without changing the preregistered criterion. | `tests/test_interval_benchmark.py::test_adversarial_benchmark_preserves_protocol_and_reports_every_arm` |
| AGC-007 | THE proposed method SHALL meet zero false stable certificates and SHALL report whether at least 95 percent of narrow cases inspect fewer candidates with median ratio at most 0.25. | `tests/test_interval_benchmark.py::test_adversarial_preregistered_acceptance_is_computed_from_held_out_rows` |
| AGC-008 | WHEN the browser receives safe rational bounds within its declared point and cell limits, THE BigInt lane SHALL match the Python parity fixtures; OTHERWISE it SHALL display a bilingual refusal. | `frontend/src/core/intervalCells.test.ts::adversarial: BigInt cells match exact parity fixtures and fail closed beyond limits` |
| AGC-009 | WHEN a reader changes either uncertainty bound or point count, THE synchronized workbench SHALL update the status, event witnesses, cell inventory, affine gap envelopes and comparison readings from one shared request. | `frontend/src/App.test.tsx::adversarial: uncertainty controls update every adaptive gap cell reading from one request` |
| AGC-010 | THE public interval certificate SHALL validate against `contracts/interval-certificate.schema.json`, carry a canonical hash, and preserve rational values as numerator-denominator objects rather than binary numbers. | `tests/test_contracts.py::test_interval_certificate_example_matches_its_contract` |
