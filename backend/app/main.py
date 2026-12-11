import logging

from fastapi import FastAPI, HTTPException
from groq import APIError, RateLimitError
from pydantic import ValidationError

from app.schemas.search import SearchRequest
from app.ai.intent_extractor import extract_search_intent


logger = logging.getLogger(__name__)

app = FastAPI(
    title="Flip The Tag API",
    description="AI-powered fashion search engine",
    version="0.2.0"
)


@app.get("/")
def root():
    return {
        "message": "Welcome to Flip The Tag"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "service": "flip-the-tag-api"
    }


@app.post("/api/v1/search")
def search_products(request: SearchRequest):

    try:
        intent = extract_search_intent(request.query)

        if request.max_price is not None:
            intent.max_price = request.max_price

        if request.preferred_color:
            intent.colors = [request.preferred_color]

        if request.preferred_size:
            intent.size = request.preferred_size

        if request.prefer_small_business:
            intent.prefer_small_business = True

        intent.currency = request.currency

        return {
            "status": "success",
            "search": request.model_dump(),
            "intent": intent.model_dump(),
            "products": []
        }

    except RateLimitError:
        raise HTTPException(
            status_code=429,
            detail="AI service rate limit reached."
        )

    except (ValidationError, ValueError):
        logger.warning("Invalid AI output")

        raise HTTPException(
            status_code=502,
            detail="Unable to process search requirements."
        )

    except APIError:
        logger.error("AI provider request failed")

        raise HTTPException(
            status_code=503,
            detail="AI service temporarily unavailable."
        )