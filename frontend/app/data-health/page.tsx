import { Suspense } from "react";
import HealthTable from "@/components/HealthTable";
import { getDataHealth } from "@/lib/api";

async function Issues() {
  const issues = await getDataHealth();
  return <HealthTable issues={issues} />;
}

export default function DataHealthPage() {
  return (
    <main className="mx-auto max-w-6xl px-5 pt-10 pb-16 sm:px-8">
      <h1 className="text-4xl font-semibold tracking-tight">Data health</h1>
      <p className="mt-3 mb-8 text-muted">Problems found by the daily checks on prices.</p>
      <Suspense fallback={<p className="glass p-7">Loading issues...</p>}>
        <Issues />
      </Suspense>
    </main>
  );
}
