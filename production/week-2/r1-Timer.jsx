// R1 — "Fix my bug". Give the AI this file + the prompt from the kit.
// Bug: counter gets stuck at 1 (stale closure: count is always 0 inside the interval).
import { useState, useEffect } from "react";

export default function Timer() {
  const [count, setCount] = useState(0);

  useEffect(() => {
    const id = setInterval(() => {
      setCount(count + 1);
    }, 1000);
    return () => clearInterval(id);
  }, []);

  return <h1>{count}</h1>;
}
