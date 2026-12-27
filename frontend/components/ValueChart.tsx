"use client";

import { CartesianGrid, Line, LineChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";

export default function ValueChart({ series }: { series: { day: string; value: number }[] }) {
  return (
    <div className="mt-8">
      <h2 className="mb-2 text-xl font-semibold">Portfolio value (EUR)</h2>
      <ResponsiveContainer width="100%" height={300}>
        <LineChart data={series}>
          <CartesianGrid strokeDasharray="3 3" />
          <XAxis dataKey="day" />
          <YAxis domain={["auto", "auto"]} />
          <Tooltip />
          <Line dataKey="value" stroke="#2563eb" />
        </LineChart>
      </ResponsiveContainer>
    </div>
  );
}