class QueryService:
 def __init__(self,search,llm,audit):self.search=search;self.llm=llm;self.audit=audit
 def ask(self,tenant_id,question):
  docs=self.search.query(question,tenant_id);return {"answer":self.llm.answer(question,docs),"sources":[d.get("source") for d in docs]}
