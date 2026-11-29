const { finalPrice } = require('./r4-finalPrice');
// Planted bug 1: exactly ₹1000 should get 10% off -> expected 900
console.log('1000 x1 non-member ->', finalPrice(1000, 1, false), '(should be 900)');
// Planted bug 2: quantity 0 / negative should throw
try { console.log('qty 0 ->', finalPrice(500, 0, false), '(should throw)'); } catch(e){ console.log('qty 0 threw'); }
try { console.log('qty -2 ->', finalPrice(500, -2, false), '(should throw)'); } catch(e){ console.log('qty -2 threw'); }
console.log('2000 x1 member ->', finalPrice(2000, 1, true), '(1710 correct)');
