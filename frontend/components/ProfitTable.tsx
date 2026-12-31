import { type Holding } from "@/lib/api";
import { formatProfit } from "@/lib/format";

export default function ProfitTable({ holdings, base }: { holdings: Holding[]; base: string }) {
  let unrealised = 0;
  let currency = 0;
  let realised = 0;
  for (const holding of holdings) {
    unrealised += holding.unrealised;
    currency += holding.currency; 
    realised += holding.realised; 
  }
  return (
    <section className="glass overflow-x-auto p-5 sm:p-6">
      <h2 className="text-lg font-semibold">Profit and loss ({base})</h2>
      <p className="mt-1 mb-4 text-sm text-muted">Before fees. Stock price + currency = shares you hold.</p>
      <table className="w-full text-left whitespace-nowrap tabular-nums">
        <thead className="text-mint">
          <tr className="border-b border-mint/40">
            <th className="pb-3 font-semibold">Symbol</th>
            <th className="pb-3 pl-4 text-right font-semibold">From stock price</th>
            <th className="pb-3 pl-4 text-right font-semibold">From currency</th>
            <th className="pb-3 pl-4 text-right font-semibold">Shares you hold</th>
            <th className="pb-3 pl-4 text-right font-semibold">Shares you sold</th>
          </tr>
        </thead>
        <tbody>
          {holdings.map((holding) => (
            <tr key={holding.symbol} className="border-t border-mint/10">
              <td className="py-3 font-semibold">{holding.symbol}</td>
              <td className="py-3 pl-4 text-right">{formatProfit(holding.unrealised - holding.currency, base)}</td>
              <td className="py-3 pl-4 text-right">{formatProfit(holding.currency, base)}</td>
              <td className="py-3 pl-4 text-right">{formatProfit(holding.unrealised, base)}</td>
              <td className="py-3 pl-4 text-right">{formatProfit(holding.realised, base)}</td>
            </tr>
          ))}
          <tr className="border-t border-mint/40 font-semibold">
            <td className="py-3">Total</td>
            <td className="py-3 pl-4 text-right">{formatProfit(unrealised - currency, base)}</td>
            <td className="py-3 pl-4 text-right">{formatProfit(currency, base)}</td>
            <td className="py-3 pl-4 text-right">{formatProfit(unrealised, base)}</td>
            <td className="py-3 pl-4 text-right">{formatProfit(realised, base)}</td>
          </tr>
        </tbody>
      </table>
    </section>
  );
}
