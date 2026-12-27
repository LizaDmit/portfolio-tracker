"use client";

import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export default function DrawdownChart({ series }: { series: { day: string; drawdown: number }[] }) {
  return (
    <div className="mt-8">
      <h2 className="mb-2 text-xl font-semibold">Drawdown</h2>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={series}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="day" />
          <YAxis tickFormatter={(v) => `${(v * 100).toFixed(1)}%`} />
          <Tooltip formatter={(v) => `${(Number(v) * 100).toFixed(1)}%`} />
          <Line dataKey="drawdown" stroke="#dc2626" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}