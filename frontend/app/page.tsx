import { Suspense } from "react";
import { connection } from "next/server";
import BenchmarkChart from "@/components/BenchmarkChart";
import CurrencySwitch from "@/components/CurrencySwitch";
import DrawdownChart from "@/components/DrawdownChart";
import HoldingsTable from "@/components/HoldingsTable";
import ProfitTable from "@/components/ProfitTable";
import SummaryCard from "@/components/SummaryCard";
import ValueChart from "@/components/ValueChart";
import WeeklySummaryCard from "@/components/WeeklySummaryCard";
import { getHoldings, getPerformance, getWeeklySummary } from "@/lib/api";
import { formatMoney, formatPercent } from "@/lib/format";

const START = "2026-12-01";

type SearchParams = PageProps<"/">["searchParams"];

async function getToday() {
  await connection();
  return new Date().toISOString().slice(0, 10);
}

async function getBase(searchParams: SearchParams) {
  const { base } = await searchParams;
  if (base === "USD" || base === "HKD") {
    return base;
  }
  return "EUR";
}

async function ValueCard({ searchParams }: { searchParams: SearchParams }) {
  const base = await getBase(searchParams);
  const perf = await getPerformance(START, await getToday(), base);
  const lastDay = perf.series[perf.series.length - 1];
  const color = perf.total_return < 0 ? "text-coral" : "text-mint";
  return (
    <section className="glass p-5 sm:p-7">
      <div className="flex flex-wrap items-start justify-between gap-3">
        <div>
          <h2 className="text-muted">Portfolio value</h2>
          <p className="text-4xl font-semibold tabular-nums">{formatMoney(lastDay.value, base)}</p>
        </div>
        <CurrencySwitch base={base} />
      </div>
      <ValueChart series={perf.series} base={base} />
      <div className="mt-4 grid grid-cols-3 gap-3">
        <SummaryCard title="Return" value={formatPercent(perf.total_return)} color={color} />
        <SummaryCard title="Max drop" value={formatPercent(perf.max_drawdown)} color="text-coral" />
        <SummaryCard title="Volatility" value={`${(perf.volatility * 100).toFixed(1)}%`} />
      </div>
    </section>
  );
}

async function Details({ searchParams }: { searchParams: SearchParams }) {
  const base = await getBase(searchParams);
  const today = await getToday();
  const perf = await getPerformance(START, today, base);
  const holdings = await getHoldings(today, base);
  const summary = await getWeeklySummary(base);
  return (
    <>
      {summary && <WeeklySummaryCard summary={summary} />}
      <div className="grid gap-6 lg:grid-cols-2">
        <BenchmarkChart series={perf.series} />
        <DrawdownChart series={perf.series} />
      </div>
      <ProfitTable holdings={holdings} base={base} />
      <HoldingsTable holdings={holdings} base={base} />
    </>
  );
}

export default function Home({ searchParams }: PageProps<"/">) {
  return (
    <main className="mx-auto max-w-6xl space-y-6 px-5 pb-16 sm:px-8">
      <div className="grid gap-10 pt-6 pb-10 lg:min-h-[720px] lg:grid-cols-[1fr_1.15fr] lg:pt-14">
        <div>
          <h1 className="text-5xl leading-tight font-semibold tracking-tight sm:text-6xl">
            Your portfolio,<span className="block text-mint">in any currency.</span>
          </h1>
          <p className="mt-5 max-w-sm text-lg">
            See how stock prices and exchange rates move the value of your investments.
          </p>
          <p className="mt-3 text-sm text-muted">Sample trades, real market prices, updated daily.</p>
        </div>
        <div>
          <Suspense fallback={<p className="glass p-7">Loading portfolio...</p>}>
            <ValueCard searchParams={searchParams} />
          </Suspense>
        </div>
      </div>
      <Suspense fallback={<p className="glass p-7">Loading charts...</p>}>
        <Details searchParams={searchParams} />
      </Suspense>
    </main>
  );
}
