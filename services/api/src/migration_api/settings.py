from functools import lru_cache
from pydantic_settings import BaseSettings,SettingsConfigDict
class Settings(BaseSettings):
 model_config=SettingsConfigDict(env_file=".env",extra="ignore")
 local_mode:bool=True; storage_account_url:str=""; storage_container:str="documents"; cosmos_endpoint:str=""; cosmos_key:str=""
 cosmos_database:str="migrationlab"; cosmos_jobs_container:str="jobs"; servicebus_fqdn:str=""; servicebus_jobs_queue:str="document-jobs"
 servicebus_notifications_topic:str="notifications"; eventgrid_endpoint:str=""; eventgrid_key:str=""; eventhub_fqdn:str=""; eventhub_name:str="audit"
 keyvault_url:str=""; appconfig_endpoint:str=""; search_endpoint:str=""; search_index:str="documents"; azure_openai_endpoint:str=""
 azure_openai_api_version:str="2024-10-21"; azure_openai_chat_deployment:str="gpt-4o-mini"; applicationinsights_connection_string:str=""
@lru_cache
def get_settings(): return Settings()
