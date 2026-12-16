# Adversarial validation: exact uncertainty intervals

These checks become release gates when the feature status changes to live.

| requirement | adversarial check | gate |
|---|---|---|
| AGC-001 | plant an omitted rational event and an event outside the request; the exact set comparison rejects both | `tests/test_interval_cells.py::test_adversarial_local_events_equal_the_restricted_full_farey_set` |
| AGC-002 | swap two ordered indices or perturb one affine coefficient; an exact interior probe or symbolic closure fails | `tests/test_interval_cells.py::test_adversarial_cell_order_and_affine_closure_hold_for_exact_probes` |
| AGC-003 | shrink either rational endpoint of an enclosure; a deterministic endpoint/interior probe leaves it | `tests/test_interval_cells.py::test_adversarial_gap_enclosures_contain_exact_probe_values` |
| AGC-004 | use intervals crossing `5/13` and `8/21` and point requests at those events; no whole-interval stable claim is allowed | `tests/test_interval_cells.py::test_adversarial_event_straddling_intervals_never_receive_stable_status` |
| AGC-005 | reverse bounds, leave the unit interval, use `N < 2`, exceed the point limit and exceed the cell limit; every case returns a typed refusal with no cells | `tests/test_interval_cells.py::test_adversarial_invalid_and_oversized_requests_fail_closed` |
| AGC-006 | delete one arm, change a frozen case after hashing, or omit a work/timing field; the benchmark protocol test rejects the artifact | `tests/test_interval_benchmark.py::test_adversarial_benchmark_preserves_protocol_and_reports_every_arm` |
| AGC-007 | compute acceptance after dropping a failed row or rewriting the thresholds; the independent aggregation rejects the reported verdict | `tests/test_interval_benchmark.py::test_adversarial_preregistered_acceptance_is_computed_from_held_out_rows` |
| AGC-008 | perturb a parity fixture, exceed safe integers, request 121 points and return more than 32 cells; parity fails and each oversized request must be a bilingual refusal | `frontend/src/core/intervalCells.test.ts::adversarial: BigInt cells match exact parity fixtures and fail closed beyond limits` |
| AGC-009 | change the lower bound, upper bound and point count separately while retaining stale status, events or envelopes; the linked-reading test rejects each stale view | `frontend/src/App.test.tsx::adversarial: uncertainty controls update every adaptive gap cell reading from one request` |
| AGC-010 | replace a rational object with a float, remove a required event or alter the canonical hash; schema and canonicalization checks reject the document | `tests/test_contracts.py::test_interval_certificate_example_matches_its_contract` |
