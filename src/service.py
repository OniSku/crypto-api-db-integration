import aiohttp
import logging
from sqlalchemy import insert
from src.database import async_session
from src.models import CryptoPrice
from src.schemas import CryptoPriceSchema

logger = logging.getLogger(__name__)

API_URL = "https://api.coingecko.com/api/v3/coins/markets"
PARAMS = {
    "vs_currency": "usd",
    "ids": "bitcoin,ethereum,solana",  # Список интересующих монет
    "order": "market_cap_desc"
}


async def fetch_and_store_data():
    """Основная задача для планировщика"""
    try:
        async with aiohttp.ClientSession() as session:
            async with session.get(API_URL, params=PARAMS, timeout=10) as response:
                if response.status != 200:
                    logger.error(f"API Error: Status {response.status}")
                    return

                raw_data = await response.json()

        # Валидация через Pydantic
        validated_data = [CryptoPriceSchema(**item).model_dump() for item in raw_data]

        if not validated_data:
            logger.warning("No data received from API")
            return

        # Асинхронная запись в БД
        async with async_session() as db_session:
            async with db_session.begin():
                # Массовая вставка для производительности
                stmt = insert(CryptoPrice).values(validated_data)
                await db_session.execute(stmt)

            logger.info(f"Successfully synced {len(validated_data)} coins.")

    except Exception as e:
        logger.exception(f"Unexpected error in fetch_and_store_data: {e}")