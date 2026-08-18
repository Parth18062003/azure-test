from uuid import uuid4
from common.contracts import DocumentJob,JobStatus,AuditRecord
class DocumentService:
 def __init__(self,store,jobs,bus,events,audit):self.store=store;self.jobs=jobs;self.bus=bus;self.events=events;self.audit=audit
 def submit(self,tenant_id,filename,content_type,data):
  job=DocumentJob(id=str(uuid4()),tenant_id=tenant_id,filename=filename,content_type=content_type);self.jobs.save(job)
  job.blob_name=f"{tenant_id}/{job.id}/{filename}";_,job.etag=self.store.put(job.blob_name,data,content_type);job.status=JobStatus.STORED;self.jobs.save(job)
  self.bus.enqueue_job(job);job.status=JobStatus.QUEUED;self.jobs.save(job)
  self.events.publish("MigrationLab.DocumentUploaded",f"documents/{job.id}",job.model_dump(mode="json"))
  self.audit.append(AuditRecord(action="document.upload",tenant_id=tenant_id,subject_id=job.id));return job
