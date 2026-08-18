from azure.identity import DefaultAzureCredential
_credential=None
def credential():
 global _credential
 if _credential is None: _credential=DefaultAzureCredential(exclude_interactive_browser_credential=False)
 return _credential
