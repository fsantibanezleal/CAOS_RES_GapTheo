# Data contract

The scenario contract defines reproducible input. The certificate contract defines inspectable output. JSON Schemas live in `contracts/` and are versioned with the implementation.

The interval-certificate contract is separate because its input is an exact
rational uncertainty set rather than a point scenario. It preserves all
rational values as numerator-denominator objects and either returns exact cells
or a typed refusal. See [interval certificate fields](03-interval-certificate.md).

## Required invariants

- Scenario identity and category are stable.
- The circular partition residual is numerically zero within tolerance.
- Status follows the declared mathematical regime.
- The content hash is computed from canonical JSON before the hash field is appended.
- Every canonical scenario has one benchmark cell and one public replay artifact.

See [scenario fields](01-scenario.md) and [certificate fields](02-certificate.md).
