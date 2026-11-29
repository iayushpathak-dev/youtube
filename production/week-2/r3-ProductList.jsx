// R3 — "Explain this error to a beginner".
// Error shown on screen: TypeError: Cannot read properties of undefined (reading 'map')
// Cause: products is undefined on the first render (before fetch finishes).
import { useState, useEffect } from "react";

export default function ProductList() {
  const [products, setProducts] = useState();

  useEffect(() => {
    fetch("/api/products")
      .then((r) => r.json())
      .then(setProducts);
  }, []);

  return (
    <ul>
      {products.map((p) => (
        <li key={p.id}>{p.name}</li>
      ))}
    </ul>
  );
}
