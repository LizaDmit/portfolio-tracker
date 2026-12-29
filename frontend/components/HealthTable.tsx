import { type HealthIssue } from "@/lib/api";

export default function HealthTable({ issues }: { issues: HealthIssue[] }) {
  if (issues.length === 0) {
    return <p>No issues found.</p>;
  }
  return (
    <table className="w-full text-left">
      <thead>
        <tr className="border-b">
          <th>Date</th>
          <th>Symbol</th>
          <th>Check</th>
          <th>Details</th>
        </tr>
      </thead>
      <tbody>
        {issues.map((issue) => (
          <tr key={`${issue.symbol}-${issue.issue_date}-${issue.check_name}`} className="border-b">
            <td>{issue.issue_date}</td>
            <td>{issue.symbol ?? "All"}</td>
            <td>{issue.check_name}</td>
            <td>{issue.details}</td>
          </tr>
        ))}
      </tbody>
    </table>
  );
}