from langchain.chat_models import init_chat_model
from config import settings

llm = init_chat_model(
    "google_genai:gemini-3.5-flash-lite",
    api_key=settings.google_api_key.get_secret_value(),
    temperature=0.7,
    max_tokens=500,
    timeout=30,
    max_retries=2,
)
