from pydantic import BaseModel

class QueryRequest(BaseModel):
    task: str
    data: dict | None = None