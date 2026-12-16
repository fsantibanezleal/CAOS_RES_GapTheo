# Interval certificate fields

An interval certificate records exact rational lower and upper bounds, point
count, method version, status, every relevant order event, and zero or more
maximal open cells. Each cell carries a rational witness, the exact cyclic
ordering, affine gap coefficients, rational endpoint enclosure and the symbolic
closure `(slope=0, intercept=1)`.

Status is `stable` only when the complete non-point request lies in one event-free
cell. `partitioned` identifies event-crossing requests, `boundary` identifies an
exact event point, and `refused` carries a typed reason with no approximate cells.
The work object records exact enumeration effort; it is evidence for the declared
comparison and not a machine-independent performance claim.
