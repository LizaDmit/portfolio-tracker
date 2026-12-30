"use client";

import { useOptimistic, useTransition } from "react";
import Link from "next/link";
import { useRouter } from "next/navigation";
import { CURRENCIES } from "@/lib/format";

export default function CurrencySwitch({ base }: { base: string }) {
  const router = useRouter();
  const [isLoading, startTransition] = useTransition();
  // Shows the clicked currency straight away, before the new numbers arrive
  const [selected, setSelected] = useOptimistic(base);

  function changeCurrency(currency: string) {
    startTransition(() => {
      setSelected(currency);
      router.push(`/?base=${currency}`, { scroll: false });
    });
  }

  return (
    <div className="relative">
      <div className="flex rounded-full border border-mint/30 p-1 text-sm" aria-label="Currency">
        {CURRENCIES.map((currency) => (
          <Link
            key={currency}
            href={`/?base=${currency}`}
            scroll={false}
            onNavigate={(event) => {
              event.preventDefault();
              changeCurrency(currency);
            }}
            aria-current={currency === selected ? "true" : undefined}
            className={`rounded-full px-3 py-1 ${currency === selected ? "bg-mint font-semibold text-background" : "hover:text-mint"} ${isLoading && currency === selected ? "animate-pulse" : ""}`}
          >
            {currency}
          </Link>
        ))}
      </div>
      <p role="status" className="absolute top-full right-3 mt-1 text-xs text-muted">
        {isLoading ? "Updating..." : ""}
      </p>
    </div>
  );
}
