import { Suspense } from "react";
import { connection } from "next/server";
import TransactionForm from "@/components/TransactionForm";
import { getInstruments } from "@/lib/api";

async function Instruments() {
  await connection();
  const instruments = await getInstruments();
  return <TransactionForm instruments={instruments} />;
}

export default function AddTransactionPage() {
  return (
    <main className="mx-auto max-w-6xl px-5 pt-10 pb-16 sm:px-8">
      <div className="mx-auto max-w-lg">
        <h1 className="text-center text-4xl font-semibold tracking-tight">Add transaction</h1>
        <p className="mt-3 mb-8 text-center text-balance text-muted">
          The public demo is read-only. Saving works when you run the app on your own computer.
        </p>
        <Suspense fallback={<p className="glass p-7">Loading form...</p>}>
          <Instruments />
        </Suspense>
      </div>
    </main>
  );
}
