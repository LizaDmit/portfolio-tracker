"use client";

import { Area, AreaChart, ResponsiveContainer, Tooltip, XAxis, YAxis } from "recharts";
import { formatDay, formatMoney } from "@/lib/format";
import { axis, tooltipStyle } from "@/lib/chartStyle";

export default function ValueChart({ series, base }: { series: { day: string; value: number }[]; base: string }) {
  return (
    <ResponsiveContainer width="100%" height={210}>
      <AreaChart data={series} margin={{ top: 24, right: 8, bottom: 0, left: 8 }}>
        <defs>
          <linearGradient id="valueFill" x1="0" y1="0" x2="0" y2="1">
            <stop offset="0" stopColor="#a5f0ec" stopOpacity={0.45} />
            <stop offset="1" stopColor="#a5f0ec" stopOpacity={0} />
          </linearGradient>
        </defs>
        <XAxis dataKey="day" tickFormatter={formatDay} minTickGap={36} {...axis} />
        <YAxis hide domain={[0, "auto"]} />
        <Tooltip labelFormatter={(day) => formatDay(String(day))} formatter={(v) => formatMoney(Number(v), base)} {...tooltipStyle} />
        <Area dataKey="value" name="Value" type="monotone" stroke="#a5f0ec" strokeWidth={2.5} fill="url(#valueFill)" />
      </AreaChart>
    </ResponsiveContainer>
  );
}
