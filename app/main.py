from fastapi import FastAPI
from slowapi import Limiter
from slowapi.util import get_remote_address
from slowapi.errors import RateLimitExceeded
from slowapi.middleware import SlowAPIMiddleware
from fastapi.responses import JSONResponse

from api.routes import router
from core.config import settings

limiter = Limiter(key_func=get_remote_address)

app = FastAPI(title=settings.APP_NAME)
state.limiter = limiter
add_middleware(SlowAPIMiddleware)

@exception_handler(RateLimitExceeded)
def rate_limit_handler(request, exc):
    return JSONResponse(status_code=429, content={"error": "Rate limit exceeded"})

include_router(router)
