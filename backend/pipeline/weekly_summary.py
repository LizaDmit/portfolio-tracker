import os
from datetime import date, timedelta
import httpx
import psycopg
from analytics.number_check import unknown_numbers
from analytics.weekly import weekly_facts

URL = "https://hkust.azure-api.net/hkust-genai/v1/chat/completions"

PROMPT = """
You write a short weekly summary for a portfolio dashboard.

You get the total profit or loss of the last week, then the profit or loss of each stock.

Write 2 or 3 short sentences in plain English: the total, what helped most,
and what lost money, if anything did.

Rules:
- Copy every number exactly as given, with its + or - sign and the currency.
- Use no other numbers: no percentages, dates, counts or sums of your own.
- Write stock symbols exactly as given.
- Don't explain why a price moved, and give no advice.
- Return only the summary, as plain text.
"""


def ask_llm(facts):
    base = facts["base"]
    lines = [f"Total: {facts['total_profit']:+.2f} {base}"]
    for d in facts["drivers"]:
        lines.append(f"{d['symbol']}: {d['profit']:+.2f} {base}")

    response = httpx.post(
        URL,
        headers={"api-key": os.environ["HKUST_API_KEY"]},
        json={
            "model": "gpt-5-mini",
            "messages": [
                {"role": "system", "content": PROMPT},
                {"role": "user", "content": "\n".join(lines)},
            ],
        },
        timeout=60,
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def write_summary(facts):
    for attempt in range(3):
        text = ask_llm(facts)
        if unknown_numbers(text, facts) == []:
            return text
    raise ValueError("The LLM used wrong numbers 3 times")

def save_summary(conn, week_end, base, text):
    conn.execute("""
        INSERT INTO weekly_summaries (week_end, base_currency, summary_text)
        VALUES (%s, %s, %s)
        ON CONFLICT (week_end, base_currency)
        DO UPDATE SET summary_text = EXCLUDED.summary_text, created_at = now()
    """, (week_end, base, text))
    conn.commit()

def last_friday(day):
    while day.weekday() != 4:
        day = day - timedelta(days=1)
    return day


def main():
    week_end = last_friday(date.today())
    with psycopg.connect(os.environ["DATABASE_URL"]) as conn:
        for base in ["EUR", "USD", "HKD"]:
            facts = weekly_facts(conn, week_end, base)
            text = write_summary(facts)
            save_summary(conn, week_end, base, text)
            print(week_end, base, text)


if __name__ == "__main__":
    main()