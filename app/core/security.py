from fastapi import Request, HTTPException
import os
import hmac

# Prefer explicit Ollama env var, but fall back to legacy API_KEY
OLLAMA_API_KEY = os.getenv("OLLAMA_API_KEY") or os.getenv("API_KEY")
print(f"OLLAMA_API_KEY loaded: {OLLAMA_API_KEY}")
# API_KEY = os.getenv("API_KEY")
def verify_api_key(request: Request):
    # Accept multiple header names for compatibility with various clients
    provided = (
        request.headers.get("ollama-api-key")
        or request.headers.get("Ollama-Api-Key")
        or request.headers.get("x-api-key")
        or request.headers.get("X-API-Key")
        or request.headers.get("authorization")
        or request.headers.get("Authorization")
    )
    if not provided:
        raise HTTPException(status_code=401, detail="Missing API Key")

    # Support `Authorization: Bearer <token>`
    if provided.lower().startswith("bearer "):
        provided = provided.split(" ", 1)[1]

    server_key = OLLAMA_API_KEY
    if server_key is None:
        raise HTTPException(status_code=500, detail="Server API key not configured")

    if not hmac.compare_digest(provided, server_key):
        raise HTTPException(status_code=401, detail="Invalid API Key")
