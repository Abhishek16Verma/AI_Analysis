from fastapi import APIRouter, Depends, Request
from slowapi import Limiter
from slowapi.util import get_remote_address

from app.api.schemas import QueryRequest
from app.services.job_service import submit_job
from app.services.status_services import get_status
from app.core.security import verify_api_key

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.post("/query")
@limiter.limit("5/minute")
def query_agent(payload: QueryRequest, request: Request, api=Depends(verify_api_key)):
    job_id = submit_job(payload.query)
    return {"job_id": job_id}

@router.get("/status/{job_id}")
def status(job_id: str, request: Request, api=Depends(verify_api_key)):
    return get_status(job_id)
