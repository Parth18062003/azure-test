import json
from azure.servicebus import ServiceBusClient,ServiceBusMessage
from .identity import credential
class AzureServiceBus:
 def __init__(self,fqdn,queue,topic):self.client=ServiceBusClient(fqdn,credential());self.queue=queue;self.topic=topic
 def enqueue_job(self,job):
  with self.client.get_queue_sender(self.queue) as s:s.send_messages(ServiceBusMessage(job.model_dump_json(),content_type="application/json",subject="document.process"))
 def publish_notification(self,event):
  with self.client.get_topic_sender(self.topic) as s:s.send_messages(ServiceBusMessage(json.dumps(event),content_type="application/json"))
class NullMessageBus:
 def enqueue_job(self,job):pass
 def publish_notification(self,event):pass
