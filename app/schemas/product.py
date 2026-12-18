from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ProductPriceCreate(BaseModel):
    label: str = Field(min_length=1, max_length=100)
    price: float = Field(gt=0)


class ProductCreate(BaseModel):
    name: str = Field(min_length=2, max_length=255)
    unit: str = Field(default="unité", max_length=50)
    initial_stock: float = Field(ge=0)
    prices: list[ProductPriceCreate] = Field(min_length=1)


class ProductPriceRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    label: str
    price: float


class ProductRead(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    store_id: int
    name: str
    unit: str
    initial_stock: float
    current_stock: float
    created_at: datetime
    prices: list[ProductPriceRead]