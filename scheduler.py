import logging
import time
import schedule
from main import run_pipeline

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[logging.FileHandler("output/scheduler.log", encoding="utf-8"), logging.StreamHandler()],
)
log = logging.getLogger("scheduler")


def job():
    try:
        log.info("Pipeline shuru")
        run_pipeline(upload=True)
        log.info("Pipeline poora")
    except Exception:
        log.exception("Pipeline fail hua")


# Ye times aapke local system ke time zone ke hisaab se hain
schedule.every().day.at("09:00").do(job)
schedule.every().day.at("19:00").do(job)

if __name__ == "__main__":
    log.info("Scheduler chal raha hai")
    while True:
        schedule.run_pending()
        time.sleep(30)
