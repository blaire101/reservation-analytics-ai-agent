# Follow one question through the Python modules

[![Follow POST /ask through the extraction node to either service.](architecture/09-python-modules.png)](architecture/09-python-modules.svg)

| Step | Source | Responsibility |
|---|---|---|
| Receive | [main.py](../app/main.py) and [api/routes.py](../app/api/routes.py) | Accept `POST /ask` and invoke the agent. |
| Extract | [graph/nodes/extract.py](../app/graph/nodes/extract.py) and [llm/client.py](../app/llm/client.py) | Extract a typed request with intent, metric and filters. |
| Route | [graph/workflow.py](../app/graph/workflow.py) and [graph/state.py](../app/graph/state.py) | Select a path and share state between nodes. |
| Knowledge | [rag/service.py](../app/rag/service.py) | Retrieve three chunks and explain a definition. |
| Analytics | [validation](../app/analytics/validation/validator.py), [resolution](../app/analytics/resolution/service.py) and [analytics/service.py](../app/analytics/service.py) | Check context, resolve IDs and run SQL for an approved metric. |

[Detailed reading order](07_CODE_READING_GUIDE.md) · [Application directory](../app/README.md)
