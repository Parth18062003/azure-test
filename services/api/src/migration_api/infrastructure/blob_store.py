from azure.storage.blob import BlobServiceClient,ContentSettings
from .identity import credential
class AzureBlobStore:
 def __init__(self,url:str,container:str): self.client=BlobServiceClient(url,credential=credential()).get_container_client(container)
 def put(self,name,data,content_type):
  try:self.client.create_container()
  except Exception:pass
  r=self.client.upload_blob(name,data,overwrite=True,content_settings=ContentSettings(content_type=content_type)); return self.client.get_blob_client(name).url,r.get("etag")
 def get(self,name): return self.client.download_blob(name).readall()
class MemoryBlobStore:
 def __init__(self):self.data={}
 def put(self,name,data,content_type):self.data[name]=data;return f"memory://{name}",None
 def get(self,name):return self.data[name]
