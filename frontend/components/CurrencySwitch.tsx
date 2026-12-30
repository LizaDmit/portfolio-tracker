import Link from "next/link";
import { CURRENCIES } from "@/lib/format";

export default function CurrencySwitch({ base }: { base: string }) {
  return (
    <div className="flex rounded-full border border-mint/30 p-1 text-sm" aria-label="Currency">
      {CURRENCIES.map((currency) => (
        <Link
          key={currency}
          href={`/?base=${currency}`}
          scroll={false}
          aria-current={currency === base ? "true" : undefined}
          className={`rounded-full px-3 py-1 ${currency === base ? "bg-mint font-semibold text-background" : "hover:text-mint"}`}
        >
          {currency}
        </Link>
      ))}
    </div>
  );
}
