import { WeeklySummary } from "@/lib/api";
import { formatDay } from "@/lib/format";

type WeeklySummaryCardProps = {
  summary: WeeklySummary;
};

export default function WeeklySummaryCard({ summary }: WeeklySummaryCardProps) {
  return (
    <section className="glass glass-light p-5 sm:p-6">
      <h2 className="text-lg font-semibold text-mint">Last week in short</h2>
      <p className="mt-3 max-w-3xl">{summary.text}</p>
      <p className="mt-3 text-sm opacity-90">
        Week to {formatDay(summary.week_end)}. Text written by AI, every number checked against the database.
      </p>
    </section>
  );
}
