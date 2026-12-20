import { describe, expect, it } from "vitest";
import parity from "../../../contracts/examples/interval-stable.json";
import { computeIntervalCells, rationalLabel, serializable } from "./intervalCells";

describe("Adaptive Exact Gap Cells", () => {
  it("adversarial: BigInt cells match exact parity fixtures and fail closed beyond limits", () => {
    const stable = computeIntervalCells("3/10", "31/100", 3);
    expect(stable.status).toBe("stable");
    expect(stable.cells).toHaveLength(1);
    expect(stable.cells[0].ordering).toEqual(parity.cells[0].ordering);
    expect(stable.cells[0].gaps.map((gap) => ({
      startIndex: gap.startIndex,
      endIndex: gap.endIndex,
      slope: gap.slope,
      intercept: gap.intercept,
      minimum: rationalLabel(gap.minimum),
      maximum: rationalLabel(gap.maximum),
    }))).toEqual(parity.cells[0].gaps.map((gap) => ({
      startIndex: gap.startIndex,
      endIndex: gap.endIndex,
      slope: gap.slope,
      intercept: gap.intercept,
      minimum: `${gap.minimum.numerator}/${gap.minimum.denominator}`,
      maximum: `${gap.maximum.numerator}/${gap.maximum.denominator}`,
    })));
    expect(() => JSON.stringify(serializable(stable))).not.toThrow();

    const crossing = computeIntervalCells("3845/10000", "3847/10000", 14);
    expect(crossing.status).toBe("partitioned");
    expect(crossing.events.map(rationalLabel)).toContain("5/13");

    for (const result of [
      computeIntervalCells("0.3", "0.31", 121),
      computeIntervalCells("9007199254740992/1", "9007199254740993/1", 3),
      computeIntervalCells("0.01", "0.99", 120),
    ]) {
      expect(result.status).toBe("refused");
      expect(result.cells).toEqual([]);
    }
  });
});
