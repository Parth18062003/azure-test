from google.cloud import storage
import os
class AzureBlobStore:
 def __init__(self,bucket_name:str): self.client=storage.Client(); self.bucket=self.client.bucket(bucket_name)
 def put(self,name,data,content_type):
  blob=self.bucket.blob(name)
  blob.upload_from_string(data,content_type=content_type)
  return blob.public_url,blob.etag
 def get(self,name): return self.bucket.blob(name).download_as_bytes()
 def get(self,name): return self.client.download_blob(name).readall()
class MemoryBlobStore:
 def __init__(self):self.data={}
 def put(self,name,data,content_type):self.data[name]=data;return f"memory://{name}",None
 def get(self,name):return self.data[name]
