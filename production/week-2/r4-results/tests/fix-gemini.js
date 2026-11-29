function finalPrice(price, quantity, isMember) {
  if (typeof quantity !== 'number' || Number.isNaN(quantity) || quantity < 1) { throw new Error('Quantity must be at least 1'); }
  if (typeof price !== 'number' || Number.isNaN(price) || price < 0) { throw new Error('Price must be a non-negative number'); }
  let total = price * quantity;
  if (total >= 1000) total = total * 0.9;
  if (isMember) total = total * 0.95;
  return Math.round(total);
}
module.exports = { finalPrice };
