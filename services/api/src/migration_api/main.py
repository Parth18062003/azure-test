from fastapi import FastAPI,UploadFile,File,HTTPException
from pydantic import BaseModel
from .settings import get_settings
s=get_settings()
if s.applicationinsights_connection_string:
 from azure.monitor.opentelemetry import configure_azure_monitor
 configure_azure_monitor(connection_string=s.applicationinsights_connection_string)
from .container import container
app=FastAPI(title="Azure Enterprise Migration Lab",version="2.0.0")
class ChatRequest(BaseModel):tenant_id:str="demo";question:str
@app.get("/health")
def health():return {"ok":True,"mode":"local" if s.local_mode else "azure"}
@app.post("/v1/documents",status_code=202)
async def upload(tenant_id:str="demo",file:UploadFile=File(...)):
 data=await file.read()
 if len(data)>20_000_000:raise HTTPException(413,"20 MB limit")
 return container.documents.submit(tenant_id,file.filename or "upload",file.content_type or "application/octet-stream",data)
@app.get("/v1/jobs/{job_id}")
def get_job(job_id:str,tenant_id:str="demo"):
 j=container.jobs.get(job_id,tenant_id)
 if not j:raise HTTPException(404,"not found")
 return j
@app.post("/v1/chat")
def chat(r:ChatRequest):return container.queries.ask(r.tenant_id,r.question)
@app.get("/v1/features/{key}")
def feature(key:str):return {"key":key,"enabled":container.runtime.feature_enabled(key)}
