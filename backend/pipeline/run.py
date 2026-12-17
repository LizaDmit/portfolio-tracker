import logging
from pipeline.fetch_prices import fetch_prices
from pipeline.fetch_fx import fetch_fx
from pipeline.load import load_prices, load_fx, start_run, finish_run
from pipeline.retry import retry

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
log = logging.getLogger(__name__)

SYMBOLS = ["AAPL", "0700.HK", "SAP.DE", "SPY", "FAKE123"]

def main():
    run_id = start_run()
    total = 0                       
    errors = []
    for symbol in SYMBOLS:
        try:
            rows = retry(fetch_prices, symbol, "2026-12-07", "2026-12-12")
            load_prices(rows)
            total += len(rows)
            log.info("%s: loaded %s rows", symbol, len(rows))
        except Exception as e:
            errors.append(f"{symbol}: {e}")
            log.error("%s: failed: %s", symbol, e)

    try:
        fx_rows = retry(fetch_fx, "2026-12-10")
        load_fx(fx_rows)
        total += len(fx_rows)
        log.info("FX: loaded %s rows", len(fx_rows))
    except Exception as e:
        errors.append(f"FX: {e}")
        log.error("FX: failed: %s", e)

    status = "success" if not errors else "failed"
    finish_run(run_id, status, total, "; ".join(errors) or None)
    log.info("run %s finished: %s, %s rows", run_id, status, total)

if __name__ == "__main__":
    main()