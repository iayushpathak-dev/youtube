const { finalPrice } = require(process.env.IMPL);
describe("finalPrice", () => {
  test("should return original price when total is below 1000", () => { expect(finalPrice(500, 1, false)).toBe(500); });
  test("should apply 10% discount when total is exactly 1000", () => { expect(finalPrice(1000, 1, false)).toBe(900); });
  test("should apply 10% discount when total is above 1000", () => { expect(finalPrice(2000, 1, false)).toBe(1800); });
  test("should apply additional 5% discount for members", () => { expect(finalPrice(2000, 1, true)).toBe(1710); });
  test("should apply member discount even when total is below 1000", () => { expect(finalPrice(500, 1, true)).toBe(475); });
  test("should calculate discount based on price multiplied by quantity", () => { expect(finalPrice(500, 2, false)).toBe(900); });
  test("should throw error when quantity is 0", () => { expect(() => finalPrice(500, 0, false)).toThrow(); });
  test("should throw error when quantity is negative", () => { expect(() => finalPrice(500, -1, false)).toThrow(); });
  test("should round the final price", () => { expect(finalPrice(333, 1, true)).toBe(316); });
});
