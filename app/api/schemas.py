from pydantic import BaseModel

class QueryRequest(BaseModel):
    query: str

class JobResponse(BaseModel):
    job_id: str
