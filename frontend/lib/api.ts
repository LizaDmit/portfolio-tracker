const API_URL = process.env.API_URL ?? process.env.NEXT_PUBLIC_API_URL ?? "http://127.0.0.1:8000";

export type Performance = {
  series: {
    day: string;
    value: number;
    drawdown: number;
    portfolio_growth: number;
    benchmark_growth: number | null;
  }[];
  total_return: number;
  max_drawdown: number;
  volatility: number;
};

export async function getPerformance(start: string, end: string, base: string): Promise<Performance> {
  const response = await fetch(`${API_URL}/performance?start=${start}&end=${end}&base=${base}`);
  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }
  return response.json();
}

export type Holding = {
  symbol: string;
  quantity: number;
  close: number;
  value: number;
  realised: number;
  unrealised: number;
  currency: number;
};

export async function getHoldings(day: string, base: string): Promise<Holding[]> {
  const response = await fetch(`${API_URL}/holdings?day=${day}&base=${base}`);
  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }
  return response.json();
}

export type HealthIssue = {
  symbol: string | null;
  issue_date: string;
  check_name: string;
  details: string;
};

export async function getDataHealth(): Promise<HealthIssue[]> {
  const response = await fetch(`${API_URL}/data-health`);
  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }
  return response.json();
}

export type Instrument = {
  symbol: string;
  id: number;
};

export async function getInstruments(): Promise<Instrument[]> {
  const response = await fetch(`${API_URL}/instruments`);
  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }
  return response.json();
}

export type NewTransaction = {
  instrument_id: number;
  trade_date: string;
  side: string;
  quantity: number;
  price: number;
  fee: number;
};

export async function createTransaction(tx: NewTransaction) {
  const response = await fetch(`${API_URL}/transactions`, {
    method: "POST",
    headers: { "Content-Type": "application/json" },
    body: JSON.stringify(tx),
  });
  if (!response.ok) {
    throw new Error(`API error: ${response.status}`);
  }
}

export type WeeklySummary = {
  week_end: string;
  base: string;
  text: string;
};

export async function getWeeklySummary(base: string): Promise<WeeklySummary | null> {
  const response = await fetch(`${API_URL}/weekly-summary?base=${base}`);
  if (!response.ok) {
    return null;
  }
  return response.json();
}
