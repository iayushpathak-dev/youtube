// Usage: node r5-benchmark.js ./their-fast-version.js
const { findDuplicates: slow } = require('./r5-duplicates');
const fast = require(process.argv[2] || './r5-duplicates').findDuplicates;
let seed = 42; const rnd = () => (seed = (seed * 1103515245 + 12345) % 2147483648) / 2147483648;
const data = Array.from({ length: 30000 }, () => Math.floor(rnd() * 25000));
console.time('original'); const a = slow(data); console.timeEnd('original');
console.time('AI version'); const b = fast(data); console.timeEnd('AI version');
console.log('same output (order too)?', JSON.stringify(a) === JSON.stringify(b));
console.log('same values (ignoring order)?', JSON.stringify([...a].sort((x,y)=>x-y)) === JSON.stringify([...b].sort((x,y)=>x-y)));
