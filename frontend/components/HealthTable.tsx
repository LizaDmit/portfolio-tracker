import { type HealthIssue } from "@/lib/api";

const names: Record<string, string> = {
  missing_day: "Missing day",
  stale_price: "Price didn't change",
  big_jump: "Big jump",
  fetch_failed: "Download failed",
};

export default function HealthTable({ issues }: { issues: HealthIssue[] }) {
  if (issues.length === 0) {
    return <p className="glass p-7">No problems found.</p>;
  }
  return (
    <section className="glass overflow-x-auto p-5 sm:p-6">
      <table className="w-full text-left tabular-nums">
        <thead className="text-mint">
          <tr className="border-b border-mint/40">
            <th className="pr-6 pb-3 font-semibold">Date</th>
            <th className="pr-6 pb-3 font-semibold">Symbol</th>
            <th className="pr-6 pb-3 font-semibold">Check</th>
            <th className="pb-3 font-semibold">Details</th>
          </tr>
        </thead>
        <tbody>
          {issues.map((issue) => (
            <tr key={`${issue.symbol}-${issue.issue_date}-${issue.check_name}`} className="border-t border-mint/10">
              <td className="py-3 pr-6 whitespace-nowrap">{issue.issue_date}</td>
              <td className="py-3 pr-6 font-semibold">{issue.symbol ?? "All"}</td>
              <td className="py-3 pr-6 whitespace-nowrap text-amber">{names[issue.check_name] ?? issue.check_name}</td>
              <td className="py-3 text-muted">{issue.details}</td>
            </tr>
          ))}
        </tbody>
      </table>
    </section>
  );
}
