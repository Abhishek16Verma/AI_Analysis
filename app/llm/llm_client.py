from langchain_ollama import ChatOllama
import os


def get_llm():
    """Return a configured Ollama chat model.

    Uses the environment variables:
      - OLLAMA_MODEL (default: "llama3.1")
      - LLM_TEMPERATURE (default: "0")
    """
    model = os.getenv("OLLAMA_MODEL", "llama3.1")
    temperature = float(os.getenv("LLM_TEMPERATURE", "0"))
    return ChatOllama(
        model=model,
        temperature=temperature,
        validate_model_on_init=False,
    )
