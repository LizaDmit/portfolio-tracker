import { type Holding } from "@/lib/api";
import { formatMoney } from "@/lib/format";

export default function HoldingsTable({ holdings, base }: { holdings: Holding[]; base: string }) {
  let total = 0;
  for (const holding of holdings) {
    total += holding.value;
  }
  return (
    <section className="glass overflow-x-auto p-5 sm:p-6">
      <h2 className="mb-4 text-lg font-semibold">Holdings</h2>
      <table className="w-full text-left tabular-nums">
        <thead className="text-mint">
          <tr className="border-b border-mint/40">
            <th className="pb-3 font-semibold">Symbol</th>
            <th className="pb-3 text-right font-semibold">Shares</th>
            <th className="hidden pb-3 text-right font-semibold sm:table-cell">Price (local currency)</th>
            <th className="pb-3 text-right font-semibold">Value ({base})</th>
            <th className="hidden pb-3 pl-12 font-semibold sm:table-cell">Share of portfolio</th>
          </tr>
        </thead>
        <tbody>
          {holdings.map((holding) => {
            const share = total > 0 ? (holding.value / total) * 100 : 0;
            return (
              <tr key={holding.symbol} className="border-t border-mint/10">
                <td className="py-3 font-semibold">{holding.symbol}</td>
                <td className="py-3 text-right">{holding.quantity}</td>
                <td className="hidden py-3 text-right sm:table-cell">{holding.close.toFixed(2)}</td>
                <td className="py-3 text-right">{formatMoney(holding.value, base)}</td>
                <td className="hidden w-1/3 py-3 pl-12 sm:table-cell">
                  <div className="flex items-center gap-3">
                    <div className="h-2 flex-1 rounded-full bg-mint/10">
                      <div className="h-2 rounded-full bg-mint" style={{ width: `${share}%` }} />
                    </div>
                    <span className="w-10 text-right text-sm">{share.toFixed(0)}%</span>
                  </div>
                </td>
              </tr>
            );
          })}
        </tbody>
      </table>
    </section>
  );
}
