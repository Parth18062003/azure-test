from azure.keyvault.secrets import SecretClient
from azure.appconfiguration import AzureAppConfigurationClient
from .identity import credential
class AzureRuntimeConfiguration:
 def __init__(self,vault_url,appconfig_endpoint):self.secrets=SecretClient(vault_url,credential());self.config=AzureAppConfigurationClient(appconfig_endpoint,credential())
 def secret_exists(self,name):return bool(self.secrets.get_secret(name).value)
 def feature_enabled(self,key):return self.config.get_configuration_setting(key_filter=key).value.lower() in {"true","1","yes"}
class LocalRuntimeConfiguration:
 def secret_exists(self,name):return False
 def feature_enabled(self,key):return False
