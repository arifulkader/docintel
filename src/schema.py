from datetime import date
from decimal import Decimal

from pydantic import BaseModel, Field


class LineItem(BaseModel):
    name: str
    quantity: Decimal | None = None
    unit_price: Decimal | None = None
    total_price: Decimal
    discount: Decimal | None = None


class Receipt(BaseModel):
    vendor_name: str | None = None
    vendor_address: str | None = None
    transaction_date: date | None = None
    transaction_time: str | None = None
    items: list[LineItem] = Field(default_factory=list)
    subtotal: Decimal | None = None
    tax: Decimal | None = None
    service_charge: Decimal | None = None
    discount: Decimal | None = None
    total: Decimal
    payment_method: str | None = None
    currency: str | None = None
