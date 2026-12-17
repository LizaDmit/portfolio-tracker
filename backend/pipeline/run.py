import logging
from pipeline.fetch_prices import fetch_prices
from pipeline.fetch_fx import fetch_fx
from pipeline.load import load_prices, load_fx

logging.basicConfig(level=logging.INFO, format="%(asctime)s %(levelname)s %(message)s")
logging.getLogger("httpx").setLevel(logging.WARNING)
log = logging.getLogger(__name__)

SYMBOLS = ["AAPL", "0700.HK", "SAP.DE", "SPY", "FAKE123"]

def main():
    for symbol in SYMBOLS:
        try:
            rows = fetch_prices(symbol, "2026-12-07", "2026-12-12")
            load_prices(rows)
            log.info("%s: loaded %s rows", symbol, len(rows))
        except Exception as e:
            log.error("%s: failed: %s", symbol, e)

    try:
        fx_rows = fetch_fx("2026-12-10")
        load_fx(fx_rows)
        log.info("FX: loaded %s rows", len(fx_rows))
    except Exception as e:
        log.error("FX: failed: %s", symbol, e)

if __name__ == "__main__":
    main()