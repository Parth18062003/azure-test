# Azure Enterprise Migration Lab v2

This version is intentionally split into **domain, application, infrastructure, API, worker, contracts, tests, and infrastructure-as-code**. Each Azure product has its own adapter module so a migrator must perform realistic cross-file transformations rather than replace one large provider class.

## Workloads

1. FastAPI command/query API for Container Apps.
2. Service Bus-triggered Azure Function for document indexing.
3. Event Grid-triggered Azure Function for event ingestion.
4. Shared Pydantic contracts package.
5. Bicep infrastructure for Storage, Cosmos DB, Service Bus queue/topic, Event Hubs, Key Vault, App Configuration, and Application Insights.

## Azure-to-GCP seams

- `blob_store.py` -> Cloud Storage
- `cosmos_jobs.py` -> Firestore
- `service_bus.py` -> Pub/Sub
- `event_grid.py` -> Eventarc/Pub/Sub
- `event_hub.py` -> Pub/Sub/Dataflow
- `search.py` -> Vertex AI Search
- `openai_llm.py` -> Vertex AI Gemini
- `configuration.py` -> Secret Manager plus chosen config service
- `identity.py` -> Application Default Credentials
- Function apps -> Cloud Functions or Cloud Run workers
- Container Apps -> Cloud Run
- Azure Monitor OpenTelemetry -> Google Cloud Operations exporters

## Run

```bash
cp .env.example .env
python -m venv .venv
source .venv/bin/activate
pip install -e '.[dev]'
export PYTHONPATH="$PWD/services/api/src:$PWD/libs/common/src"
uvicorn migration_api.main:app --reload
pytest
```

Use `http://localhost:8000/docs`. Local mode uses in-memory adapters. Set `LOCAL_MODE=false`, provision resources with `azd up`, configure endpoints, and assign data-plane RBAC to the workload identity for Azure mode.
