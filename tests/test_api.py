import os
os.environ["LOCAL_MODE"]="true"
from fastapi.testclient import TestClient
from migration_api.main import app
c=TestClient(app)
def test_end_to_end():
 r=c.post('/v1/documents?tenant_id=t1',files={'file':('a.txt',b'portable cloud workload','text/plain')});assert r.status_code==202
 job=r.json();assert c.get(f"/v1/jobs/{job['id']}?tenant_id=t1").status_code==200
