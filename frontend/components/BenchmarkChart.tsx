"use client";

import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis, Legend } from "recharts";

export default function BenchmarkChart({ series }: { series: { day: string; portfolio_growth: number; benchmark_growth: number | null }[] }) {
    return (
        <div className="mt-8">
            <h2 className="mb-2 text-xl font-semibold">Portfolio vs S&P 500 (SPY)</h2>
            <ResponsiveContainer width="100%" height={300}>
                <LineChart data={series}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="day" />
                    <YAxis domain={["auto", "auto"]} tickFormatter={(v) => v.toFixed(2)} />
                    <Tooltip formatter={(v) => Number(v).toFixed(3)} />
                    <Legend />
                    <Line dataKey="portfolio_growth" name="Portfolio" stroke="#2563eb" />
                    <Line dataKey="benchmark_growth" name="S&P 500" stroke="#f59e0b" />
                </LineChart>
            </ResponsiveContainer>
        </div>
    );
}