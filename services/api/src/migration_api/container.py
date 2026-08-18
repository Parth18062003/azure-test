from .settings import get_settings
from .infrastructure.blob_store import AzureBlobStore,MemoryBlobStore
from .infrastructure.cosmos_jobs import CosmosJobRepository,MemoryJobRepository
from .infrastructure.service_bus import AzureServiceBus,NullMessageBus
from .infrastructure.event_grid import AzureEventGridPublisher,NullEventPublisher
from .infrastructure.event_hub import AzureEventHubAuditSink,NullAuditSink
from .infrastructure.search import AzureSearchIndex,MemorySearchIndex
from .infrastructure.openai_llm import AzureOpenAiLlm,LocalLlm
from .infrastructure.configuration import AzureRuntimeConfiguration,LocalRuntimeConfiguration
from .application.document_service import DocumentService
from .application.query_service import QueryService
class Container:
 def __init__(self):
  s=get_settings()
  if s.local_mode:
   self.store=MemoryBlobStore();self.jobs=MemoryJobRepository();self.bus=NullMessageBus();self.events=NullEventPublisher();self.audit=NullAuditSink();self.search=MemorySearchIndex();self.llm=LocalLlm();self.runtime=LocalRuntimeConfiguration()
  else:
   self.store=AzureBlobStore(s.storage_account_url,s.storage_container);self.jobs=CosmosJobRepository(s.cosmos_endpoint,s.cosmos_key,s.cosmos_database,s.cosmos_jobs_container)
   self.bus=AzureServiceBus(s.servicebus_fqdn,s.servicebus_jobs_queue,s.servicebus_notifications_topic);self.events=AzureEventGridPublisher(s.eventgrid_endpoint,s.eventgrid_key);self.audit=AzureEventHubAuditSink(s.eventhub_fqdn,s.eventhub_name)
   self.search=AzureSearchIndex(s.search_endpoint,s.search_index);self.llm=AzureOpenAiLlm(s.azure_openai_endpoint,s.azure_openai_api_version,s.azure_openai_chat_deployment);self.runtime=AzureRuntimeConfiguration(s.keyvault_url,s.appconfig_endpoint)
  self.documents=DocumentService(self.store,self.jobs,self.bus,self.events,self.audit);self.queries=QueryService(self.search,self.llm,self.audit)
container=Container()
