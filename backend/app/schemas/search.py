from typing import Literal

from pydantic import BaseModel, Field


class SearchRequest(BaseModel):
    query: str = Field(min_length=3, max_length=1000)

    max_price: float | None = Field(
        default=None,
        gt=0
    )

    currency: Literal["USD"] = "USD"

    prefer_small_business: bool = False
    preferred_color: str | None = Field(default=None, min_length=3, max_length=50)
    preferred_size: str | None = Field(default=None, min_length=1, max_length=10)