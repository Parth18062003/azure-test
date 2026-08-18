from openai import AzureOpenAI
from .identity import credential
class AzureOpenAiLlm:
 def __init__(self,endpoint,version,deployment):
  self.deployment=deployment;self.client=AzureOpenAI(azure_endpoint=endpoint,api_version=version,azure_ad_token_provider=lambda:credential().get_token("https://cognitiveservices.azure.com/.default").token)
 def answer(self,question,documents):
  context="\n\n".join(d.get("content","")[:5000] for d in documents)
  r=self.client.chat.completions.create(model=self.deployment,messages=[{"role":"system","content":"Answer only from supplied context."},{"role":"user","content":f"Context:\n{context}\n\nQuestion: {question}"}]);return r.choices[0].message.content or ""
class LocalLlm:
 def answer(self,question,documents):return f"Local response from {len(documents)} document(s): "+" ".join(d.get('content','')[:200] for d in documents)
