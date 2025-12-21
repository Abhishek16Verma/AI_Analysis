import os

try:
    from langchain_ollama import ChatOllama
except Exception:
    # Fallback for older setups
    from langchain_community.chat_models import ChatOllama


def get_llm():
    """Return a configured ChatOllama instance.

    Reads connection settings from environment variables so they can be
    overridden in `.env` or deployment env.
    """
    base_url = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
    model = os.getenv("OLLAMA_MODEL", "llama3.2")
    temperature = float(os.getenv("OLLAMA_TEMPERATURE", "0"))

    return ChatOllama(
        model=model,
        base_url=base_url,
        temperature=temperature,
    )
