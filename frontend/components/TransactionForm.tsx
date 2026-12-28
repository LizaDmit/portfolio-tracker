"use client";

import { useState, type SyntheticEvent } from "react";
import { createTransaction, type Instrument } from "@/lib/api";
import { useRouter } from "next/navigation";

export default function TransactionForm({ instruments }: { instruments: Instrument[] }) {
    const [quantity, setQuantity] = useState("");
    const [price, setPrice] = useState("");
    const [instrumentId, setInstrumentId] = useState("");
    const [tradeDate, setTradeDate] = useState("");
    const [side, setSide] = useState("BUY");
    const [fee, setFee] = useState("0");
    const amount = Number(quantity) * Number(price);
    const [message, setMessage] = useState("");
    const router = useRouter();

    async function handleSubmit(e: SyntheticEvent) {
        e.preventDefault();
        try {
            await createTransaction({
                instrument_id: Number(instrumentId),
                trade_date: tradeDate,
                side: side,
                quantity: Number(quantity),
                price: Number(price),
                fee: Number(fee),
            });
            setMessage("Transaction saved.");
            router.refresh();
        } catch {
            setMessage("Could not save the transaction.");
        }
    }

    return (
        <form className="mt-8 flex max-w-sm flex-col gap-2" onSubmit={handleSubmit}>
            <h2 className="text-xl font-semibold">Add transaction</h2>
            <label>
                Stock
                <select
                    required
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
                    required
                    min="1"
                    type="number"
                    value={quantity}
                    onChange={(e) => setQuantity(e.target.value)}
                    className="ml-2 border px-2"
                />
            </label>
            <label>
                Price
                <input
                    required
                    min="0.01"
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
                    required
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
                    required
                    min="0"
                    type="number"
                    step="any"
                    value={fee}
                    onChange={(e) => setFee(e.target.value)}
                    className="ml-2 border px-2"
                />
            </label>
            <p>Total: {side === "BUY" ? amount + Number(fee) : amount - Number(fee)}</p>
            <button type="submit" className="rounded bg-blue-600 px-4 py-2 text-white">Save</button>
            <p >{message}</p>
        </form>
    );
}
