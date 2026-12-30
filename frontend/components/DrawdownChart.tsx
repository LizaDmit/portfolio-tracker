"use client";

import { Area, AreaChart, CartesianGrid, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { formatDay } from "@/lib/format";
import { axis, grid, tooltipStyle } from "@/lib/chartStyle";

export default function DrawdownChart({ series }: { series: { day: string; drawdown: number }[] }) {
  return (
    <section className="glass p-5 sm:p-6">
      <h2 className="text-lg font-semibold">Drop from the peak</h2>
      <p className="mb-4 text-sm text-muted">How far the portfolio is below its best day</p>
      <ResponsiveContainer width="100%" height={240}>
        <AreaChart data={series}>
          <defs>
            <linearGradient id="dropFill" x1="0" y1="0" x2="0" y2="1">
              <stop offset="0" stopColor="#ff9d8a" stopOpacity={0} />
              <stop offset="1" stopColor="#ff9d8a" stopOpacity={0.4} />
            </linearGradient>
          </defs>
          <CartesianGrid {...grid} />
          <XAxis dataKey="day" tickFormatter={formatDay} minTickGap={36} {...axis} />
          <YAxis width={48} tickFormatter={(v) => `${(v * 100).toFixed(0)}%`} {...axis} />
          <Tooltip labelFormatter={(day) => formatDay(String(day))} formatter={(v) => `${(Number(v) * 100).toFixed(1)}%`} {...tooltipStyle} />
          <Area dataKey="drawdown" name="Drop" type="monotone" stroke="#ff9d8a" strokeWidth={2.5} fill="url(#dropFill)" />
        </AreaChart>
      </ResponsiveContainer>
    </section>
  );
}
