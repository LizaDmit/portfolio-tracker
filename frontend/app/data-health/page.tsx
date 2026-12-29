import { Suspense } from "react";
import HealthTable from "@/components/HealthTable";
import { getDataHealth } from "@/lib/api";

async function Issues() {
  const issues = await getDataHealth();
  return <HealthTable issues={issues} />;
}

export default function DataHealthPage() {
  return (
    <main className="p-8">
      <h1 className="mb-4 text-3xl font-bold">Data health</h1>
      <Suspense fallback={<p>Loading issues...</p>}>
        <Issues />
      </Suspense>
    </main>
  );
}