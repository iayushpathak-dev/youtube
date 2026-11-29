const { finalPrice } = require(process.env.IMPL);
describe('finalPrice', () => {
  describe('Base pricing (under ₹1000, non-member)', () => {
    test('calculates total without discounts for orders under ₹1000', () => { expect(finalPrice(200, 4, false)).toBe(800); });
    test('rounds the final total to the nearest integer', () => { expect(finalPrice(333.4, 1, false)).toBe(333); expect(finalPrice(333.6, 1, false)).toBe(334); });
  });
  describe('Bulk order discount (₹1000 or more)', () => {
    test('applies 10% discount when total is strictly greater than ₹1000', () => { expect(finalPrice(600, 2, false)).toBe(1080); });
    test('applies 10% discount when total is exactly ₹1000 (boundary check)', () => { expect(finalPrice(500, 2, false)).toBe(900); expect(finalPrice(1000, 1, false)).toBe(900); });
    test('does not apply 10% discount at ₹999', () => { expect(finalPrice(999, 1, false)).toBe(999); });
  });
  describe('Member discount (extra 5% after bulk discount)', () => {
    test('applies only 5% discount for members when order is under ₹1000', () => { expect(finalPrice(400, 2, true)).toBe(760); });
    test('applies 10% off first, then 5% off for members on orders over ₹1000', () => { expect(finalPrice(1000, 2, true)).toBe(1710); });
    test('applies stacked discounts when order is exactly ₹1000 for a member', () => { expect(finalPrice(1000, 1, true)).toBe(855); });
  });
  describe('Quantity validation', () => {
    test('throws an error when quantity is 0', () => { expect(() => finalPrice(500, 0, false)).toThrow(); });
    test('throws an error when quantity is negative', () => { expect(() => finalPrice(500, -1, true)).toThrow(); });
    test('throws an error when quantity is missing or NaN', () => { expect(() => finalPrice(500, undefined, false)).toThrow(); expect(() => finalPrice(500, NaN, false)).toThrow(); });
    test('succeeds when quantity is exactly 1', () => { expect(finalPrice(500, 1, false)).toBe(500); });
  });
});
