from azure.eventhub import EventHubProducerClient,EventData
from .identity import credential
class AzureEventHubAuditSink:
 def __init__(self,fqdn,name):self.client=EventHubProducerClient(fqdn,name,credential=credential())
 def append(self,event):
  with self.client:
   b=self.client.create_batch();b.add(EventData(event.model_dump_json()));self.client.send_batch(b)
class NullAuditSink:
 def append(self,event):pass
