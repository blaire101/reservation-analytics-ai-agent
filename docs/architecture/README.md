# Architecture diagrams

The ten figures follow the final presentation in page order. Choose PNG for a quick preview or SVG to zoom in.

| Page | Topic | Diagram |
|---|---|---|
| 01 | [AI agent for reservation analytics](../PROJECT_STORY.md) | [PNG](../architecture/01-end-to-end.png) · [SVG](../architecture/01-end-to-end.svg) |
| 02 | [How LangGraph routes questions](../01_CORE_AI.md) | [PNG](../architecture/02-core-ai.png) · [SVG](../architecture/02-core-ai.svg) |
| 03 | [Two sample chats](../PROJECT_STORY.md) | [PNG](../architecture/03-sample-chats.png) · [SVG](../architecture/03-sample-chats.svg) |
| 04 | [How the agent finds a definition](../02_KNOWLEDGE_RAG.md) | [PNG](../architecture/03-llamaindex-faiss.png) · [SVG](../architecture/03-llamaindex-faiss.svg) |
| 05 | [Selecting an approved query](../03_SQL_ANALYTICS.md) | [PNG](../architecture/04-sql-analytics.png) · [SVG](../architecture/04-sql-analytics.svg) |
| 06 | [Analytics (SQL) — Validating and resolving business entities](../05_ENTITY_RESOLUTION.md) | [PNG](../architecture/06-filter-checks.png) · [SVG](../architecture/06-filter-checks.svg) |
| 07 | [Linking reservations to orders](../03_SQL_ANALYTICS.md) | [PNG](../architecture/07-reservation-mart.png) · [SVG](../architecture/07-reservation-mart.svg) |
| 08 | [Verifying the conversion rate](../03_SQL_ANALYTICS.md) | [PNG](../architecture/08-conversion.png) · [SVG](../architecture/08-conversion.svg) |
| 09 | [Python modules](../06_CODE_WALKTHROUGH.md) | [PNG](../architecture/09-python-modules.png) · [SVG](../architecture/09-python-modules.svg) |
| 10 | [Kubernetes deployment](../04_SERVING_BACKENDS.md) | [PNG](../architecture/06-production-design-icons.png) · [SVG](../architecture/06-production-design-icons.svg) |

## 01 · AI agent for reservation analytics

[![Operations staff ask the enterprise chatbot about campaign definitions and results.](01-end-to-end.png)](01-end-to-end.svg)

Operations staff ask the enterprise chatbot about campaign definitions and results.

## 02 · How LangGraph routes questions

[![The extraction node identifies intent, metric and filters. LangGraph selects RAG or analytics.](02-core-ai.png)](02-core-ai.svg)

The extraction node identifies intent, metric and filters. LangGraph selects RAG or analytics.

## 03 · Two sample chats

[![A definition and a campaign result require different evidence.](03-sample-chats.png)](03-sample-chats.svg)

A definition and a campaign result require different evidence.

## 04 · How the agent finds a definition

[![LlamaIndex retrieves the three closest chunks using FAISS.](03-llamaindex-faiss.png)](03-llamaindex-faiss.svg)

LlamaIndex retrieves the three closest chunks using FAISS.

## 05 · Selecting an approved query

[![The application checks the metric and builds SQL with verified IDs.](04-sql-analytics.png)](04-sql-analytics.svg)

The application checks the metric and builds SQL with verified IDs.

## 06 · Analytics (SQL) — Validating and resolving business entities

[![An unknown campaign name can trigger recent suggestions. The user chooses an ID before the metric query runs.](06-filter-checks.png)](06-filter-checks.svg)

An unknown campaign name can trigger recent suggestions. The user chooses an ID before the metric query runs.

## 07 · Linking reservations to orders

[![The warehouse matches user, product, site and time before building the daily snapshot.](07-reservation-mart.png)](07-reservation-mart.svg)

The warehouse matches user, product, site and time before building the daily snapshot.

## 08 · Verifying the conversion rate

[![The sample gives 50%. The full illustrative snapshot gives 14.66%.](08-conversion.png)](08-conversion.svg)

The sample gives 50%. The full illustrative snapshot gives 14.66%.

## 09 · Python modules

[![Follow POST /ask through the extraction node to either service.](09-python-modules.png)](09-python-modules.svg)

Follow POST /ask through the extraction node to either service.

## 10 · Kubernetes deployment

[![The deployment places FastAPI behind an Ingress and a Service.](06-production-design-icons.png)](06-production-design-icons.svg)

The deployment places FastAPI behind an Ingress and a Service.

[Query backend adapters](05-data-backends.md) covers additional implementation detail.
