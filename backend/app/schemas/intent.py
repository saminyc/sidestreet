from pydantic import BaseModel, ConfigDict


class SearchIntent(BaseModel):
    model_config = ConfigDict(extra="forbid")

    category: str | None
    colors: list[str]
    fit: str | None
    style: list[str]
    pattern: str | None
    preferred_materials: list[str]
    excluded_materials: list[str]
    max_price: float | None
    currency: str
    size: str | None
    reference_brand: str | None
    prefer_small_business: bool
    prefer_minority_owned: bool
    search_keywords: list[str]