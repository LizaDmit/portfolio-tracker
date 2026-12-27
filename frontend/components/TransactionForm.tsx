"use client";

import { useState } from "react";

export default function TransactionForm() {
  const [quantity, setQuantity] = useState("");
  const [price, setPrice] = useState("");

  return (
    <form className="mt-8 flex max-w-sm flex-col gap-2">
      <h2 className="text-xl font-semibold">Add transaction</h2>
      <label>
        Quantity
        <input
          type="number"
          value={quantity}
          onChange={(e) => setQuantity(e.target.value)}
          className="ml-2 border px-2"
        />
      </label>
      <label>
        Price
        <input
          type="number"
          step="any"
          value={price}
          onChange={(e) => setPrice(e.target.value)}
          className="ml-2 border px-2"
        />
      </label>
      <p>Total: {Number(quantity) * Number(price)}</p>
    </form>
  );
}
