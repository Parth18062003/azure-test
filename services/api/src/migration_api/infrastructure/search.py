from azure.search.documents import SearchClient
from azure.search.documents.indexes import SearchIndexClient
from azure.search.documents.indexes.models import SearchIndex,SimpleField,SearchableField
from .identity import credential
class AzureSearchIndex:
 def __init__(self,endpoint,index):self.endpoint=endpoint;self.index=index;self.ensure()
 def ensure(self):
  fields=[SimpleField(name="id",type="Edm.String",key=True),SimpleField(name="tenant_id",type="Edm.String",filterable=True),SearchableField(name="content",type="Edm.String"),SimpleField(name="source",type="Edm.String")]
  SearchIndexClient(self.endpoint,credential()).create_or_update_index(SearchIndex(name=self.index,fields=fields))
 def upsert(self,id,tenant_id,source,content):SearchClient(self.endpoint,self.index,credential()).upload_documents([{"id":id,"tenant_id":tenant_id,"source":source,"content":content}])
 def query(self,text,tenant_id,top=5):return [dict(x) for x in SearchClient(self.endpoint,self.index,credential()).search(text,filter=f"tenant_id eq '{tenant_id}'",top=top)]
class MemorySearchIndex:
 def __init__(self):self.docs={}
 def upsert(self,id,tenant_id,source,content):self.docs[id]={"id":id,"tenant_id":tenant_id,"source":source,"content":content}
 def query(self,text,tenant_id,top=5):return [d for d in self.docs.values() if d['tenant_id']==tenant_id][:top]
