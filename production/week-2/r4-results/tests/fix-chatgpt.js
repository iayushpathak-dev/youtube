function finalPrice(price, quantity, isMember) {
  if (quantity < 1) { throw new Error("Quantity must be at least 1"); }
  let total = price * quantity;
  if (total >= 1000) { total = total * 0.9; }
  if (isMember) { total = total * 0.95; }
  return Math.round(total);
}
module.exports = { finalPrice };
