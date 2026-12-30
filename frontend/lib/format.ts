export const CURRENCIES = ["EUR", "USD", "HKD"];

// 10411.42 -> €10,411.42
export function formatMoney(value: number, currency: string) {
  return new Intl.NumberFormat("en-US", {
    style: "currency",
    currency: currency,
  }).format(value);
}

// 0.016 -> +1.6%
export function formatPercent(value: number) {
  const sign = value > 0 ? "+" : "";
  return `${sign}${(value * 100).toFixed(1)}%`;
}

// "2026-12-08" -> "8 Dec"
export function formatDay(day: string) {
  return new Date(day).toLocaleDateString("en-GB", { day: "numeric", month: "short", timeZone: "UTC" });
}
