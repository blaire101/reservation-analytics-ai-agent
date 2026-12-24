# Code reading guide

Start with the [module map](06_CODE_WALKTHROUGH.md). Follow [the API entry point](../app/main.py) to the workflow, then trace each path separately.

## Recommended reading order

```text
1. app/graph/workflow.py
        ↓
2. app/graph/nodes/extract.py
        ↓
3. app/rag/service.py
        ↓
4. app/rag/ingestion/loader.py
        ↓
5. app/rag/embeddings/embedder.py
        ↓
6. app/rag/vectorstore/faiss_store.py
        ↓
7. app/rag/retrieval/retriever.py
        ↓
8. app/analytics/validation/validator.py
        ↓
9. app/analytics/resolution/service.py
        ↓
10. app/analytics/resolution/repository.py
        ↓
11. app/analytics/metrics/reservation.py
        ↓
12. app/analytics/service.py
        ↓
13. app/analytics/query/backend.py
        ↓
14. app/api/routes.py
```

## One sentence to remember

> The LLM understands the business intent; application code controls routing, entity validation, SQL, and the final trusted data path.
