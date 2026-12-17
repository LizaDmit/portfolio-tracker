import logging
import time

log = logging.getLogger(__name__)

def retry(func, *args, attempts=3, wait=1):
    for attempt in range(1, attempts + 1):
        try:
            return func(*args)
        except Exception as e:
            if attempt == attempts:
                raise
            log.warning("attempt %s failed: %s, retrying", attempt, e)
            time.sleep(wait*attempt)