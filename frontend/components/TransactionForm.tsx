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
    const total = side === "BUY" ? amount + Number(fee) : amount - Number(fee);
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
        <form className="glass grid max-w-md grid-cols-2 gap-x-4 gap-y-5 p-5 sm:p-7" onSubmit={handleSubmit}>
            <label className="col-span-2 text-sm text-muted">
                Stock
                <select
                    required
                    value={instrumentId}
                    onChange={(e) => setInstrumentId(e.target.value)}
                    className="field mt-1 text-base text-foreground"
                >
                    <option value="">Choose a stock</option>
                    {instruments.map((instrument) => (
                        <option key={instrument.id} value={instrument.id}>{instrument.symbol}</option>
                    ))}
                </select>
            </label>
            <label className="text-sm text-muted">
                Quantity
                <input
                    required
                    min="1"
                    type="number"
                    value={quantity}
                    onChange={(e) => setQuantity(e.target.value)}
                    className="field mt-1 text-base text-foreground"
                />
            </label>
            <label className="text-sm text-muted">
                Price
                <input
                    required
                    min="0.01"
                    type="number"
                    step="any"
                    value={price}
                    onChange={(e) => setPrice(e.target.value)}
                    className="field mt-1 text-base text-foreground"
                />
            </label>
            <label className="text-sm text-muted">
                Trade date
                <input
                    required
                    type="date"
                    value={tradeDate}
                    onChange={(e) => setTradeDate(e.target.value)}
                    className="field mt-1 text-base text-foreground"
                />
            </label>
            <label className="text-sm text-muted">
                Side
                <select
                    value={side}
                    onChange={(e) => setSide(e.target.value)}
                    className="field mt-1 text-base text-foreground"
                >
                    <option value="BUY">Buy</option>
                    <option value="SELL">Sell</option>
                </select>
            </label>
            <label className="text-sm text-muted">
                Fee
                <input
                    required
                    min="0"
                    type="number"
                    step="any"
                    value={fee}
                    onChange={(e) => setFee(e.target.value)}
                    className="field mt-1 text-base text-foreground"
                />
            </label>
            <p className="self-end pb-2 text-right">
                Total: <span className="font-semibold tabular-nums">{total.toFixed(2)}</span>
            </p>
            <button type="submit" className="col-span-2 rounded-full bg-mint px-4 py-3 font-semibold text-background hover:brightness-110">
                Save
            </button>
            <p role="status" className="col-span-2 text-sm empty:hidden">{message}</p>
        </form>
    );
}
