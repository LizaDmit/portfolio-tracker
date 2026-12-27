import { type Holding } from "@/lib/api";

export default function HoldingsTable({ holdings }: { holdings: Holding[] }) {
  return (
    <table className="mt-8 w-full text-left">
      <thead>
        <tr className="border-b">
          <th>Symbol</th>
          <th>Quantity</th>
          <th>Price (local currency)</th>
          <th>Value (EUR)</th>
        </tr>
      </thead>
      <tbody>
        {holdings.map((holding) => (
            <tr key={holding.symbol} className="border-b">
                <td>{holding.symbol}</td>
                <td>{holding.quantity}</td>
                <td>{holding.close.toFixed(2)}</td>
                <td>{holding.value.toFixed(2)}</td>
            </tr>
        ))}
      </tbody>
    </table>
  );
}