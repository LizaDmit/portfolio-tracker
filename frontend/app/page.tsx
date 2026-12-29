import { Suspense } from "react";
import { connection } from "next/server";
import SummaryCard from "@/components/SummaryCard";
import HoldingsTable from "@/components/HoldingsTable";
import { getHoldings, getInstruments, getPerformance } from "@/lib/api";
import ValueChart from "@/components/ValueChart";
import DrawdownChart from "@/components/DrawdownChart";
import BenchmarkChart from "@/components/BenchmarkChart";
import TransactionForm from "@/components/TransactionForm";

const START = "2026-12-01";

async function getToday() {
  await connection();
  return new Date().toISOString().slice(0, 10);
}

async function SummaryCards() {
  const perf = await getPerformance(START, await getToday());
  const lastDay = perf.series[perf.series.length - 1];
  return (
    <div className="grid grid-cols-3 gap-4">
      <SummaryCard title="Portfolio value" value={`€${lastDay.value.toFixed(2)}`} />
      <SummaryCard title="Total return" value={`${(perf.total_return * 100).toFixed(1)}%`} />
      <SummaryCard title="Max drawdown" value={`${(perf.max_drawdown * 100).toFixed(1)}%`} />
    </div>
  );
}

async function Holdings() {
  const holdings = await getHoldings(await getToday());
  return <HoldingsTable holdings={holdings} />;
}

async function Instruments() {
  const instruments = await getInstruments();
  return <TransactionForm instruments={instruments} />;
}

async function Chart() {
  const perf = await getPerformance(START, await getToday());
  return (
  <div>
    <ValueChart series={perf.series} />
    <DrawdownChart series={perf.series} />
    <BenchmarkChart series={perf.series} />
  </div>
);
}

export default function Home() {
  return (
    <main className="p-8">
      <h1 className="mb-4 text-3xl font-bold">Portfolio Tracker</h1>
      <Suspense fallback={<p>Loading...</p>}>
        <SummaryCards />
      </Suspense>
      <Suspense fallback={<p>Loading chart...</p>}>
        <Chart />
      </Suspense>
      <Suspense fallback={<p>Loading holdings...</p>}>
        <Holdings />
      </Suspense>
    <Suspense fallback={<p>Loading form...</p>}>
        <Instruments />
    </Suspense>
    </main>
  );
}