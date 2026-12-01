const { finalPrice } = require(process.env.IMPL);
describe('finalPrice', () => {
  describe('10% discount threshold', () => {
    test('no discount below ₹1000', () => { expect(finalPrice(999, 1, false)).toBe(999); expect(finalPrice(100, 5, false)).toBe(500); });
    test('10% off at exactly ₹1000', () => { expect(finalPrice(1000, 1, false)).toBe(900); expect(finalPrice(500, 2, false)).toBe(900); });
    test('10% off above ₹1000', () => { expect(finalPrice(2000, 1, false)).toBe(1800); });
  });
  describe('member discount', () => {
    test('member gets 5% on top of the 10%', () => { expect(finalPrice(2000, 1, true)).toBe(1710); });
    test('member at exactly ₹1000 gets both discounts', () => { expect(finalPrice(1000, 1, true)).toBe(855); });
    test('member below ₹1000 gets only 5%', () => { expect(finalPrice(500, 1, true)).toBe(475); });
  });
  describe('quantity validation', () => {
    test('quantity of 1 is allowed', () => { expect(finalPrice(100, 1, false)).toBe(100); });
    test('quantity of 0 throws', () => { expect(() => finalPrice(100, 0, false)).toThrow(); });
    test('negative quantity throws', () => { expect(() => finalPrice(100, -1, false)).toThrow(); });
  });
});
