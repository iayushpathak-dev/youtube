// RULES (give these to the AI exactly):
// - Orders of ₹1000 or more get 10% off.
// - Members get an extra 5% off (after the 10%).
// - Quantity must be at least 1, otherwise throw an error.
function finalPrice(price, quantity, isMember) {
  let total = price * quantity;
  if (total > 1000) total = total * 0.9;
  if (isMember) total = total * 0.95;
  return Math.round(total);
}
module.exports = { finalPrice };
