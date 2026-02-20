import asyncio
import logging
from apscheduler.schedulers.asyncio import AsyncIOScheduler
from src.service import fetch_and_store_data
from src.database import engine

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    handlers=[
        logging.FileHandler("app.log"),
        logging.StreamHandler()
    ]
)
logger = logging.getLogger(__name__)

async def main():
    scheduler = AsyncIOScheduler()
    scheduler.add_job(
        fetch_and_store_data,
        'interval',
        seconds=60,
        id='crypto_sync_job'
    )
    scheduler.start()
    logger.info("Scheduler started. Task 'crypto_sync_job' is running every 60s.")

    try:
        while True:
            await asyncio.sleep(1)
    except (KeyboardInterrupt, SystemExit):
        logger.info("Service stopping...")
    finally:
        scheduler.shutdown()
        await engine.dispose()

if __name__ == "__main__":
    asyncio.run(main())