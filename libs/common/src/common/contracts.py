from datetime import datetime, timezone
from enum import StrEnum
from pydantic import BaseModel, Field
class JobStatus(StrEnum): ACCEPTED="accepted"; STORED="stored"; QUEUED="queued"; INDEXED="indexed"; FAILED="failed"
class DocumentJob(BaseModel):
    id:str; tenant_id:str; filename:str; content_type:str="application/octet-stream"; blob_name:str|None=None
    status:JobStatus=JobStatus.ACCEPTED; etag:str|None=None; error:str|None=None
    created_at:str=Field(default_factory=lambda:datetime.now(timezone.utc).isoformat())
class DocumentUploaded(BaseModel): job_id:str; tenant_id:str; blob_name:str; trace_id:str
class AuditRecord(BaseModel): action:str; tenant_id:str; subject_id:str; attributes:dict=Field(default_factory=dict)
