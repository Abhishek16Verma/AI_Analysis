from fastapi import APIRouter, Depends
from slowapi import Limiter
from slowapi.util import get_remote_address

from api.schemas import QueryRequest
from services.job_service import submit_job
from services.status_services import get_status
from core.security import verify_api_key

router = APIRouter()
limiter = Limiter(key_func=get_remote_address)

@router.post("/query")
@limiter.limit("5/minute")
def query_agent(payload: QueryRequest, api=Depends(verify_api_key)):
    job_id = submit_job(payload.query)
    return {"job_id": job_id}

@router.get("/status/{job_id}")
def status(job_id: str, api=Depends(verify_api_key)):
    return get_status(job_id)
