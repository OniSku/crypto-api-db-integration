# Crypto API DB Integration

Асинхронный Python-сервис, который с заданным интервалом запрашивает данные о ценах криптовалют через публичный API CoinGecko и сохраняет их в базу данных PostgreSQL. Проект демонстрирует минималистичный, но законченный пайплайн: периодический HTTP-опрос, валидация через Pydantic и асинхронная пакетная запись с помощью SQLAlchemy 2.x.

---

## Технический стек

| Слой | Технология |
|---|---|
| Язык | Python 3.11+ |
| HTTP-клиент | aiohttp 3.9 |
| ORM | SQLAlchemy 2.0 (asyncio) |
| Драйвер БД | asyncpg |
| Валидация | Pydantic v2 (pydantic-settings) |
| Планировщик | APScheduler 3.10 |
| Миграции | Alembic |
| База данных | PostgreSQL |
| Конфигурация | python-dotenv |

---

## Архитектура / Структура проекта

```
.
├── src/
│   ├── config.py       # Загрузка переменных окружения (DATABASE_URL, API_URL)
│   ├── database.py     # Асинхронный движок + фабрика сессий
│   ├── models.py       # ORM-модель SQLAlchemy: CryptoPrice
│   ├── schemas.py      # Pydantic-схема для валидации ответа CoinGecko
│   ├── service.py      # Основная задача: запрос API, валидация, запись в БД
│   └── main.py         # Точка входа: инициализация APScheduler и event loop
├── migrations/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── 518d54decf16_initial_schema.py   # Начальная таблица crypto_prices
├── alembic.ini
├── requirements.txt
└── .env.example
```

---

## Ключевые возможности

- Опрос [CoinGecko Markets API](https://api.coingecko.com/api/v3/coins/markets) каждые 60 секунд через `APScheduler`
- По умолчанию отслеживаются цены Bitcoin, Ethereum и Solana в USD (список настраивается)
- Валидация сырых ответов API через Pydantic-схему до записи в БД
- Асинхронная пакетная вставка для повышения производительности
- Полная история миграций Alembic — изменения схемы версионированы и воспроизводимы
- Структурированное логирование в консоль и в файл `app.log`

---

## Схема базы данных

**Таблица: `crypto_prices`**

| Столбец | Тип | Описание |
|---|---|---|
| `id` | INTEGER (PK) | Автоинкрементный первичный ключ |
| `symbol` | VARCHAR (индекс) | Идентификатор монеты (например, `bitcoin`) |
| `price_usd` | NUMERIC(18, 8) | Цена в USD на момент снимка |
| `timestamp` | TIMESTAMPTZ | Время записи (`now()` на стороне сервера) |

---

## Установка и настройка

**1. Клонирование репозитория и установка зависимостей**

```bash
git clone https://github.com/OniSku/crypto-api-db-integration.git
cd crypto-api-db-integration
pip install -r requirements.txt
```

**2. Конфигурация окружения**

Скопируйте `.env.example` в `.env` и заполните строку подключения к базе данных:

```bash
cp .env.example .env
```

**Переменные окружения**

| Переменная | Описание | Пример |
|---|---|---|
| `DATABASE_URL` | Строка подключения к PostgreSQL (драйвер asyncpg) | `postgresql+asyncpg://user:pass@localhost:5432/crypto_db` |

**3. Применение миграций**

```bash
alembic upgrade head
```

**4. Запуск сервиса**

```bash
python -m src.main
```

Планировщик стартует немедленно и синхронизирует цены каждые 60 секунд.

---

## Настройка списка монет

Отредактируйте список `PARAMS["ids"]` в файле `src/service.py`:

```python
PARAMS = {
    "vs_currency": "usd",
    "ids": "bitcoin,ethereum,solana",  # добавьте или удалите ID монет здесь
    "order": "market_cap_desc"
}
```

Актуальные идентификаторы монет можно получить через `GET https://api.coingecko.com/api/v3/coins/list`.

---

> ⚠️ **Дисклеймер**: Этот репозиторий является витриной кода (showcase) для демонстрации. Он не содержит полноценной рабочей среды и всех проприетарных зависимостей.

> **NDA**: Исходный код в этом репозитории является витринной версией. Полная реализация, бизнес-логика и конфигурации, специфичные для заказчика, являются проприетарными и охраняются соглашением о неразглашении.
