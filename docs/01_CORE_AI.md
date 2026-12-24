# How LangGraph routes questions

[![The extraction node identifies intent, metric and filters. LangGraph selects RAG or analytics.](architecture/02-core-ai.png)](architecture/02-core-ai.svg)

1. [FastAPI](../app/api/routes.py) accepts a question and invokes the shared agent.
2. [The extraction node](../app/graph/nodes/extract.py) uses a language model to populate an [ExtractedRequest](../app/analytics/models/request.py). Pydantic checks its fields and types.
3. [LangGraph](../app/graph/workflow.py) reads the intent and selects a path.

| Intent | Nodes | When the path ends |
|---|---|---|
| Knowledge | `extract → knowledge` | [RAG](02_KNOWLEDGE_RAG.md) answers from retrieved chunks. |
| Analytics | `extract → validate → resolve → analytics` | [Filter checks](05_ENTITY_RESOLUTION.md) can stop the request early. Otherwise the analytics service runs an approved query. |

The model extracts what the user asked for. Application code verifies IDs, checks the metric and builds SQL.
