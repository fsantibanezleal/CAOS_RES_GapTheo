# Design: Adaptive Exact Gap Cells

## Mathematical boundary

For indices `0 <= i < j < N`, an order change can occur only where
`{i alpha} = {j alpha}`. Therefore `(j-i) alpha` is an integer and every event
is a reduced rational with denominator at most `N-1`. Between consecutive
events the cyclic order is fixed.

For adjacent indices `i` and `j` in a fixed cell, the cyclic gap has the form
`a alpha + b`, where `a = j-i` and the integer `b` accounts for the two floor
values and cyclic wrap. Exact endpoint evaluation gives a rational enclosure.
The sum of all affine coefficients is exactly `(0, 1)`.

## Reference algorithm

1. Parse bounds as exact `Fraction` objects and refuse invalid input.
2. For denominators `1..N-1`, compute the integer numerator range intersecting
   the closed bounds, reduce the fractions, and de-duplicate them.
3. Sort the exact events and split the request at all interior events.
4. Select the mediant or arithmetic rational midpoint of every nonempty open
   component and sort `{i alpha}` exactly at that witness.
5. Derive one affine gap form for each adjacent ordered index, group identical
   coefficient pairs, evaluate endpoint enclosures, and verify exact closure.
6. Emit stable only when the entire non-point request lies in one event-free
   open cell. Emit partitioned when it crosses events and boundary for a point
   request at an event.

The exact full-atlas baseline builds all reduced fractions of order `N-1`
before selecting the request. The midpoint baseline runs the existing floating
engine once and cannot produce an interval-stability certificate.

## Work counters and resource limits

The reference records denominators visited, numerator candidates inspected,
unique local events, global Farey events for the comparison arm, returned
cells, exact probes and serialized bytes. Offline acceptance supports `N <=
512`. The browser supports `N <= 120`, safe integers, and at most 32 cells; it
refuses larger requests without silently rounding.

## Data flow

The Python reference produces parity fixtures and the frozen benchmark artifact.
The TypeScript lane consumes the same rational object shape and returns the same
public contract. React owns only input and presentation state. Existing numeric
scenario certificates remain version 1 and do not gain uncertainty semantics.

## Claim boundary

Farey cells, Sos permutations, exact neighbour algorithms and robust predicates
are cited prior art. The proposed contribution is the combined local rotation-gap
certificate and its measured task-specific work reduction. The UI and documents
must report a negative result if the preregistered criterion fails.
