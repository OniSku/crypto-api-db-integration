from pydantic import BaseModel, Field

class CryptoPriceSchema(BaseModel):
    symbol: str = Field(alias="id")
    price_usd: float = Field(alias="current_price")

    class Config:
        populate_by_name = True