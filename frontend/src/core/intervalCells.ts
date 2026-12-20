export interface ExactRational {
  numerator: bigint;
  denominator: bigint;
}

export interface ExactGap {
  startIndex: number;
  endIndex: number;
  slope: number;
  intercept: number;
  minimum: ExactRational;
  maximum: ExactRational;
}

export interface ExactCell {
  lower: ExactRational;
  upper: ExactRational;
  witness: ExactRational;
  ordering: number[];
  gaps: ExactGap[];
  closure: { slope: 0; intercept: 1 };
}

export interface IntervalCellsResult {
  status: "stable" | "partitioned" | "boundary" | "refused";
  reason: string | null;
  request: { lower: ExactRational; upper: ExactRational; pointCount: number };
  events: ExactRational[];
  cells: ExactCell[];
  work: {
    denominatorsVisited: number;
    numeratorCandidates: number;
    uniqueEvents: number;
    cellsReturned: number;
  };
}

const MAX_BROWSER_POINTS = 120;
const MAX_BROWSER_CELLS = 32;
const MAX_SAFE = BigInt(Number.MAX_SAFE_INTEGER);

function abs(value: bigint): bigint {
  return value < 0n ? -value : value;
}

function gcd(a: bigint, b: bigint): bigint {
  let x = abs(a);
  let y = abs(b);
  while (y !== 0n) [x, y] = [y, x % y];
  return x || 1n;
}

export function exact(numerator: bigint | number, denominator: bigint | number = 1): ExactRational {
  let n = BigInt(numerator);
  let d = BigInt(denominator);
  if (d === 0n) throw new Error("zero-denominator");
  if (d < 0n) {
    n = -n;
    d = -d;
  }
  const divisor = gcd(n, d);
  return { numerator: n / divisor, denominator: d / divisor };
}

export function parseExact(value: string): ExactRational {
  const text = value.trim();
  if (/^[+-]?\d+\/\d+$/.test(text)) {
    const [numerator, denominator] = text.split("/");
    return exact(BigInt(numerator), BigInt(denominator));
  }
  if (!/^[+-]?(?:\d+(?:\.\d*)?|\.\d+)$/.test(text)) throw new Error("invalid-rational");
  const negative = text.startsWith("-");
  const unsigned = text.replace(/^[+-]/, "");
  const [whole, decimals = ""] = unsigned.split(".");
  const denominator = 10n ** BigInt(decimals.length);
  const numerator = BigInt((whole || "0") + decimals) * (negative ? -1n : 1n);
  return exact(numerator, denominator);
}

function compare(a: ExactRational, b: ExactRational): number {
  const delta = a.numerator * b.denominator - b.numerator * a.denominator;
  return delta < 0n ? -1 : delta > 0n ? 1 : 0;
}

function add(a: ExactRational, b: ExactRational): ExactRational {
  return exact(a.numerator * b.denominator + b.numerator * a.denominator, a.denominator * b.denominator);
}

function multiplyInteger(value: ExactRational, factor: number): ExactRational {
  return exact(value.numerator * BigInt(factor), value.denominator);
}

function floor(value: ExactRational): bigint {
  if (value.numerator >= 0n) return value.numerator / value.denominator;
  return -((-value.numerator + value.denominator - 1n) / value.denominator);
}

function ceil(value: ExactRational): bigint {
  return -floor(exact(-value.numerator, value.denominator));
}

function moduloOne(value: ExactRational): ExactRational {
  return add(value, exact(-floor(value)));
}

function eventKey(value: ExactRational): string {
  return `${value.numerator}/${value.denominator}`;
}

function isEvent(value: ExactRational, pointCount: number): boolean {
  return compare(value, exact(0)) >= 0 && compare(value, exact(1)) <= 0 && value.denominator < BigInt(pointCount);
}

function orbitOrder(alpha: ExactRational, pointCount: number): number[] {
  return Array.from({ length: pointCount }, (_, index) => index).sort((a, b) => {
    const relation = compare(moduloOne(multiplyInteger(alpha, a)), moduloOne(multiplyInteger(alpha, b)));
    return relation || a - b;
  });
}

function affineValue(slope: number, intercept: number, alpha: ExactRational): ExactRational {
  return add(multiplyInteger(alpha, slope), exact(intercept));
}

function buildCell(lower: ExactRational, upper: ExactRational, pointCount: number): ExactCell {
  let witness = exact(
    lower.numerator * upper.denominator + upper.numerator * lower.denominator,
    2n * lower.denominator * upper.denominator,
  );
  if (isEvent(witness, pointCount)) {
    witness = exact(lower.numerator + upper.numerator, lower.denominator + upper.denominator);
  }
  const ordering = orbitOrder(witness, pointCount);
  const gaps: ExactGap[] = ordering.map((startIndex, position) => {
    const endIndex = ordering[(position + 1) % ordering.length];
    const wrap = position === ordering.length - 1;
    const slope = endIndex - startIndex;
    const intercept = Number(floor(multiplyInteger(witness, startIndex)) - floor(multiplyInteger(witness, endIndex))) + (wrap ? 1 : 0);
    const left = affineValue(slope, intercept, lower);
    const right = affineValue(slope, intercept, upper);
    return {
      startIndex,
      endIndex,
      slope,
      intercept,
      minimum: compare(left, right) <= 0 ? left : right,
      maximum: compare(left, right) <= 0 ? right : left,
    };
  });
  const closure = gaps.reduce(
    (total, gap) => ({ slope: total.slope + gap.slope, intercept: total.intercept + gap.intercept }),
    { slope: 0, intercept: 0 },
  );
  if (closure.slope !== 0 || closure.intercept !== 1) throw new Error("affine-closure-failed");
  return { lower, upper, witness, ordering, gaps, closure: { slope: 0, intercept: 1 } };
}

function refused(lower: ExactRational, upper: ExactRational, pointCount: number, reason: string): IntervalCellsResult {
  return {
    status: "refused",
    reason,
    request: { lower, upper, pointCount },
    events: [],
    cells: [],
    work: { denominatorsVisited: 0, numeratorCandidates: 0, uniqueEvents: 0, cellsReturned: 0 },
  };
}

export function computeIntervalCells(lowerText: string, upperText: string, pointCount: number): IntervalCellsResult {
  let lower: ExactRational;
  let upper: ExactRational;
  try {
    lower = parseExact(lowerText);
    upper = parseExact(upperText);
  } catch {
    return refused(exact(0), exact(0), pointCount, "invalid-rational");
  }
  if (pointCount < 2) return refused(lower, upper, pointCount, "point-count-below-minimum");
  if (pointCount > MAX_BROWSER_POINTS) return refused(lower, upper, pointCount, "point-count-above-browser-limit");
  if ([lower.numerator, lower.denominator, upper.numerator, upper.denominator].some((value) => abs(value) > MAX_SAFE)) {
    return refused(lower, upper, pointCount, "unsafe-browser-integer");
  }
  if (compare(lower, upper) > 0) return refused(lower, upper, pointCount, "reversed-bounds");
  if (compare(lower, exact(0)) < 0 || compare(upper, exact(1)) > 0) {
    return refused(lower, upper, pointCount, "bounds-outside-unit-interval");
  }

  const found = new Map<string, ExactRational>();
  let numeratorCandidates = 0;
  for (let denominator = 1; denominator < pointCount; denominator += 1) {
    const first = ceil(multiplyInteger(lower, denominator));
    const last = floor(multiplyInteger(upper, denominator));
    for (let numerator = first; numerator <= last; numerator += 1n) {
      numeratorCandidates += 1;
      const event = exact(numerator, denominator);
      if (event.denominator < BigInt(pointCount)) found.set(eventKey(event), event);
    }
  }
  const events = [...found.values()].sort(compare);
  if (compare(lower, upper) === 0) {
    return {
      status: isEvent(lower, pointCount) ? "boundary" : "stable",
      reason: null,
      request: { lower, upper, pointCount },
      events,
      cells: [],
      work: { denominatorsVisited: pointCount - 1, numeratorCandidates, uniqueEvents: events.length, cellsReturned: 0 },
    };
  }
  const cuts = new Map<string, ExactRational>([[eventKey(lower), lower], [eventKey(upper), upper]]);
  events.forEach((event) => cuts.set(eventKey(event), event));
  const orderedCuts = [...cuts.values()].sort(compare);
  if (orderedCuts.length - 1 > MAX_BROWSER_CELLS) return refused(lower, upper, pointCount, "cell-limit-exceeded");
  const cells = orderedCuts.slice(0, -1).map((value, index) => buildCell(value, orderedCuts[index + 1], pointCount));
  return {
    status: events.length ? "partitioned" : "stable",
    reason: null,
    request: { lower, upper, pointCount },
    events,
    cells,
    work: { denominatorsVisited: pointCount - 1, numeratorCandidates, uniqueEvents: events.length, cellsReturned: cells.length },
  };
}

export function rationalLabel(value: ExactRational): string {
  return `${value.numerator}/${value.denominator}`;
}

export function serializable(result: IntervalCellsResult): object {
  const convert = (value: unknown): unknown => {
    if (typeof value === "bigint") return Number(value);
    if (Array.isArray(value)) return value.map(convert);
    if (value && typeof value === "object") return Object.fromEntries(Object.entries(value).map(([key, item]) => [key, convert(item)]));
    return value;
  };
  return convert(result) as object;
}
