from pydantic import BaseModel
from typing import Optional


class UploadResponse(BaseModel):
    task_id: str
    filename: str
    status: str


class StatusResponse(BaseModel):
    task_id: str
    status: str
    result: Optional[dict]