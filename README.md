# Crypto API DB Integration

An asynchronous Python service that periodically fetches cryptocurrency price data from the CoinGecko public API and persists it to a PostgreSQL database. The project demonstrates a clean, minimal pipeline: scheduled HTTP polling, Pydantic-based validation, and async bulk inserts via SQLAlchemy 2.x.

---

## Tech Stack

| Layer | Technology |
|---|---|
| Language | Python 3.11+ |
| HTTP client | aiohttp 3.9 |
| ORM | SQLAlchemy 2.0 (asyncio) |
| DB driver | asyncpg |
| Validation | Pydantic v2 (pydantic-settings) |
| Scheduler | APScheduler 3.10 |
| Migrations | Alembic |
| Database | PostgreSQL |
| Config | python-dotenv |

---

## Architecture / Folder Structure

```
.
├── src/
│   ├── config.py       # Environment variable loading (DATABASE_URL, API_URL)
│   ├── database.py     # Async engine + session factory
│   ├── models.py       # SQLAlchemy ORM model: CryptoPrice
│   ├── schemas.py      # Pydantic schema for CoinGecko response validation
│   ├── service.py      # Core task: fetch from API, validate, bulk-insert to DB
│   └── main.py         # Entry point: APScheduler setup and event loop
├── migrations/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── 518d54decf16_initial_schema.py   # Initial crypto_prices table
├── alembic.ini
├── requirements.txt
└── .env.example
```

---

## Key Features

- Polls the [CoinGecko Markets API](https://api.coingecko.com/api/v3/coins/markets) every 60 seconds via `APScheduler`
- Tracks Bitcoin, Ethereum, and Solana prices in USD by default (configurable)
- Validates raw API responses with a Pydantic schema before any DB write
- Performs async bulk inserts for throughput efficiency
- Full Alembic migration history — schema changes are versioned and repeatable
- Structured logging to both console and `app.log`

---

## Database Schema

**Table: `crypto_prices`**

| Column | Type | Description |
|---|---|---|
| `id` | INTEGER (PK) | Auto-increment primary key |
| `symbol` | VARCHAR (indexed) | Coin identifier (e.g. `bitcoin`) |
| `price_usd` | NUMERIC(18, 8) | Price in USD at snapshot time |
| `timestamp` | TIMESTAMPTZ | Server-side `now()` on insert |

---

## Installation & Setup

**1. Clone and install dependencies**

```bash
git clone https://github.com/OniSku/crypto-api-db-integration.git
cd crypto-api-db-integration
pip install -r requirements.txt
```

**2. Configure environment**

Copy `.env.example` to `.env` and fill in your database connection string:

```bash
cp .env.example .env
```

**Environment variables**

| Variable | Description | Example |
|---|---|---|
| `DATABASE_URL` | PostgreSQL connection string (asyncpg driver) | `postgresql+asyncpg://user:pass@localhost:5432/crypto_db` |

**3. Apply database migrations**

```bash
alembic upgrade head
```

**4. Run the service**

```bash
python -m src.main
```

The scheduler starts immediately and syncs prices every 60 seconds.

---

## Customizing Tracked Coins

Edit the `PARAMS["ids"]` list in `src/service.py`:

```python
PARAMS = {
    "vs_currency": "usd",
    "ids": "bitcoin,ethereum,solana",  # add or remove coin IDs here
    "order": "market_cap_desc"
}
```

Valid coin IDs can be found via `GET https://api.coingecko.com/api/v3/coins/list`.

---

> ⚠️ **Disclaimer**: This repository serves as a code showcase for demonstration purposes. It does not contain a fully runnable production environment or all proprietary backend dependencies.

> **NDA Notice**: The source code in this repository is a sanitized showcase version. The complete implementation, business logic, and client-specific configurations are proprietary and covered by a non-disclosure agreement.
