from app.ai.client import get_groq_client, MODEL_NAME
from app.ai.prompts import INTENT_EXTRACTION_PROMPT
from app.schemas.intent import SearchIntent

# AI intent extraction engine
def extract_search_intent(query: str) -> SearchIntent:

    client = get_groq_client()

    response = client.chat.completions.create(
        model=MODEL_NAME,

        messages=[
            {
                "role": "system",
                "content": INTENT_EXTRACTION_PROMPT
            },
            {
                "role": "user",
                "content": query
            }
        ],

        temperature=0.2,
        max_completion_tokens=1024,

        response_format={
            "type": "json_schema",
            "json_schema": {
                "name": "search_intent",
                "strict": True,
                "schema": SearchIntent.model_json_schema()
            }
        }
    )

    choice = response.choices[0]

    if choice.finish_reason != "stop":
        raise ValueError("Incomplete model response")

    content = choice.message.content

    if not content:
        raise ValueError("Empty response from LLM")

    intent = SearchIntent.model_validate_json(content)

    if intent.max_price is not None and intent.max_price <= 0:
        raise ValueError("Invalid extracted budget")

    return intent