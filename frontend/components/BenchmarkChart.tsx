"use client";

import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { formatDay, formatPercent } from "@/lib/format";
import { axis, grid, tooltipStyle } from "@/lib/chartStyle";

type Point = { day: string; portfolio_growth: number; benchmark_growth: number | null };

export default function BenchmarkChart({ series }: { series: Point[] }) {
  return (
    <section className="glass p-5 sm:p-6">
      <div className="flex flex-wrap justify-between gap-2">
        <h2 className="text-lg font-semibold">Compared with the S&P 500</h2>
        <p className="flex gap-4 text-sm">
          <span className="text-mint">● Portfolio</span>
          <span className="text-amber">● S&P 500 (SPY)</span>
        </p>
      </div>
      <p className="mb-4 text-sm text-muted">Growth since the first day, in the same currency</p>
      <ResponsiveContainer width="100%" height={240}>
        <LineChart data={series}>
          <CartesianGrid {...grid} />
          <XAxis dataKey="day" tickFormatter={formatDay} minTickGap={36} {...axis} />
          <YAxis width={48} domain={["auto", "auto"]} tickFormatter={(v) => `${((v - 1) * 100).toFixed(0)}%`} {...axis} />
          <Tooltip labelFormatter={(day) => formatDay(String(day))} formatter={(v) => formatPercent(Number(v) - 1)} {...tooltipStyle} />
          <Line dataKey="benchmark_growth" name="S&P 500" type="monotone" stroke="#ffd08a" strokeWidth={2} dot={false} />
          <Line dataKey="portfolio_growth" name="Portfolio" type="monotone" stroke="#a5f0ec" strokeWidth={2.5} dot={false} />
        </LineChart>
      </ResponsiveContainer>
    </section>
  );
}
