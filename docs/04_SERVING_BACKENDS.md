# Serving the agent

[FastAPI](../app/main.py) registers two [routes](../app/api/routes.py). The first question creates a shared agent that subsequent requests reuse.

| Endpoint | Purpose |
|---|---|
| `GET /health` | Check that the web application responds. |
| `POST /ask` | Accept a nonempty `question` and return `answer`, `route`, `status` and `candidates`. |

The [query backend](../app/analytics/query/backend.py) exposes `execute(sql)` for both dimension lookups and analytics. See [SQLite, Athena and SQL Gateway](architecture/05-data-backends.md) for configuration.

## Kubernetes deployment

[![The deployment places FastAPI behind an Ingress and a Service.](architecture/06-production-design-icons.png)](architecture/06-production-design-icons.svg)

The [Dockerfile](../Dockerfile) packages the API. In the deployment, Ingress and a Kubernetes Service would route chatbot requests to a Pod. The RAG path would use FAISS and an external language model. The analytics path would send application-controlled SQL through the query engine.

A ConfigMap would hold settings, Secrets would supply credentials and monitoring would track errors and latency. The repository contains the application and Dockerfile. Deployment manifests are outside this example.
