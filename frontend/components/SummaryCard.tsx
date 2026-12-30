type SummaryCardProps = {
  title: string;
  value: string;
  color?: string;
};

export default function SummaryCard({ title, value, color = "" }: SummaryCardProps) {
  return (
    <div className="tile px-3 py-3 sm:px-4">
      <p className="text-xs text-muted sm:text-sm">{title}</p>
      <p className={`mt-1 text-lg font-semibold tabular-nums sm:text-xl ${color}`}>{value}</p>
    </div>
  );
}
