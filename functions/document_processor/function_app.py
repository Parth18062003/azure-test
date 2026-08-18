import json,os,azure.functions as func
from common.contracts import DocumentJob,JobStatus
from migration_api.container import container
app=func.FunctionApp()
@app.service_bus_queue_trigger(arg_name="message",queue_name="%SERVICEBUS_JOBS_QUEUE%",connection="SERVICEBUS_CONNECTION")
def process(message:func.ServiceBusMessage):
 job=DocumentJob.model_validate_json(message.get_body().decode());raw=container.store.get(job.blob_name);text=raw.decode("utf-8",errors="replace")
 container.search.upsert(job.id,job.tenant_id,job.filename,text);job.status=JobStatus.INDEXED;container.jobs.save(job)
 container.bus.publish_notification({"type":"document.indexed","job_id":job.id,"tenant_id":job.tenant_id})
 container.events.publish("MigrationLab.DocumentIndexed",f"documents/{job.id}",job.model_dump(mode="json"))
