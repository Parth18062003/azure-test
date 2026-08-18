from azure.cosmos import CosmosClient,PartitionKey
from common.contracts import DocumentJob
from .identity import credential
class CosmosJobRepository:
 def __init__(self,endpoint,key,database,container):
  c=CosmosClient(endpoint,credential=key or credential());db=c.create_database_if_not_exists(database)
  self.c=db.create_container_if_not_exists(container,partition_key=PartitionKey(path="/tenant_id"))
 def save(self,job): self.c.upsert_item(job.model_dump(mode="json"));return job
 def get(self,id,tenant_id):
  try:return DocumentJob.model_validate(self.c.read_item(id,partition_key=tenant_id))
  except Exception:return None
class MemoryJobRepository:
 def __init__(self):self.data={}
 def save(self,j):self.data[(j.id,j.tenant_id)]=j.model_copy(deep=True);return j
 def get(self,id,tenant_id):return self.data.get((id,tenant_id))
