import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_URL")
API_URL = "https://api.coingecko.com/api/v3/coins/markets"
# Сюда можно вынести и список монет, и интервал планировщика