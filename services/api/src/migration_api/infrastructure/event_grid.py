from azure.eventgrid import EventGridPublisherClient,EventGridEvent
from azure.core.credentials import AzureKeyCredential
class AzureEventGridPublisher:
 def __init__(self,endpoint,key):self.client=EventGridPublisherClient(endpoint,AzureKeyCredential(key))
 def publish(self,event_type,subject,data):self.client.send([EventGridEvent(subject=subject,event_type=event_type,data=data,data_version="1.0")])
class NullEventPublisher:
 def publish(self,event_type,subject,data):pass
