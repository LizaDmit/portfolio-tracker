import logging
import argparse
from datetime import date, timedelta

from pipeline.fetch_prices import fetch_prices
from pipeline.fetch_fx import fetch_fx
from pipeline.load import load_prices, load_fx, start_run, finish_run, get_symbols
from pipeline.retry import retry
from pipeline.quality_checks import run_all_checks

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
log = logging.getLogger(__name__)

def parse_args():
    parser = argparse.ArgumentParser(description="Load prices and FX rates")
    parser.add_argument("--start", default=str(date.today() - timedelta(days=1)))
    parser.add_argument("--end", default=str(date.today()))
    return parser.parse_args()

def main(start, end):
    run_id = start_run()
    total = 0                       
    errors = []
    SYMBOLS = get_symbols()

    for symbol in SYMBOLS:
        try:
            rows = retry(fetch_prices, symbol, start, end)
            load_prices(rows)
            total += len(rows)
            log.info("%s: loaded %s rows", symbol, len(rows))
        except Exception as e:
            errors.append(f"{symbol}: {e}")
            log.error("%s: failed: %s", symbol, e)

    day = date.fromisoformat(start)
    while day < date.fromisoformat(end):
        try:
            fx_rows = retry(fetch_fx, str(day))
            load_fx(fx_rows)
            total += len(fx_rows)
        except Exception as e:
            errors.append(f"FX {day}: {e}")
            log.error("FX %s: failed: %s", day, e)
        day += timedelta(days=1)

    status = "success" if not errors else "failed"

    run_all_checks(run_id, start, date.fromisoformat(end) - timedelta(days=1))
    finish_run(run_id, status, total, "; ".join(errors) or None)
    log.info("\nrun %s finished: %s, %s rows", run_id, status, total)

    if errors:
        raise SystemExit(1)

if __name__ == "__main__":
    args = parse_args()
    main(args.start, args.end)
    