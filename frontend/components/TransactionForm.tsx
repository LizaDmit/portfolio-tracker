"use client";

import { useState } from "react";
import { type Instrument } from "@/lib/api";

export default function TransactionForm({ instruments }: { instruments: Instrument[] }) {
    const [quantity, setQuantity] = useState("");
    const [price, setPrice] = useState("");
    const [instrumentId, setInstrumentId] = useState("");
    const [tradeDate, setTradeDate] = useState("");
    const [side, setSide] = useState("BUY");
    const [fee, setFee] = useState("0");
    const amount = Number(quantity) * Number(price);

    return (
        <form className="mt-8 flex max-w-sm flex-col gap-2">
            <h2 className="text-xl font-semibold">Add transaction</h2>
            <label>
                Stock
                <select
                    value={instrumentId}
                    onChange={(e) => setInstrumentId(e.target.value)}
                    className="ml-2 border px-2"
                >
                    <option value="">Choose a stock</option>
                    {instruments.map((instrument) => (
                        <option key={instrument.id} value={instrument.id}>{instrument.symbol}</option>
                    ))}
                </select>
            </label>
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
            <label>
                Trade Date
                <input
                    type="date"
                    value={tradeDate}
                    onChange={(e) => setTradeDate(e.target.value)}
                    className="ml-2 border px-2"
                />
            </label>
            <label>
                Side
                <select
                    value={side}
                    onChange={(e) => setSide(e.target.value)}
                    className="ml-2 border px-2"
                >
                    <option value="BUY">Buy</option>
                    <option value="SELL">Sell</option>
                </select>
            </label>
            <label>
                Fee
                <input
                    type="number"
                    step="any"
                    value={fee}
                    onChange={(e) => setFee(e.target.value)}
                    className="ml-2 border px-2"
                />
            </label>
            <p>Total: {side === "BUY" ? amount + Number(fee) : amount - Number(fee)}</p>
        </form>
    );
}
