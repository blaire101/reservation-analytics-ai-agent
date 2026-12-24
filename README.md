# AI agent for reservation analytics

> This repository contains a rewritten version of the original project. Sensitive details have been removed or anonymized.

The operations team reviewed product reservation campaigns. They had to look up metric definitions and often submitted tickets to the data team for ad hoc campaign analysis. The AI agent lets them get definitions and results directly through the enterprise chatbot.

[![Operations staff ask the enterprise chatbot about campaign definitions and results.](docs/architecture/01-end-to-end.png)](docs/architecture/01-end-to-end.svg)

[Start here](START_HERE.md) · [All ten diagrams](docs/architecture/README.md) · [Code walkthrough](docs/06_CODE_WALKTHROUGH.md) · [Run locally](#run-locally)

## Two questions from the same campaign review

| Question | How the agent answers |
|---|---|
| How do we define conversion? | **Knowledge.** Retrieve the definition from the Markdown knowledge base. A qualifying order follows the reservation and falls within the campaign’s launch window. |
| What was the Mi Phone 17 conversion rate in Germany for CMP001? | **Analytics.** Check the filters, resolve names to IDs and run approved SQL. In the presentation, 1,815 of 8,642 people who reserved placed a qualifying order, giving **21.00%**. |

## From question to answer

[![The extraction node identifies intent, metric and filters. LangGraph selects RAG or analytics.](docs/architecture/02-core-ai.png)](docs/architecture/02-core-ai.svg)

FastAPI accepts a question at `POST /ask`. The language model extracts the intent, metric and filters into a Pydantic model. LangGraph routes the request by intent.

- **[Knowledge retrieval](docs/02_KNOWLEDGE_RAG.md)** uses LlamaIndex and FAISS to retrieve three relevant chunks. The language model uses those chunks to explain the rule.
- **[Analytics](docs/03_SQL_ANALYTICS.md)** verifies supplied IDs and looks up names in dimension tables. If several campaigns match, the user chooses an ID. For an unknown campaign name, the agent can suggest recent campaigns for the same product and market. Application code selects the SQL and Python calculates conversion from distinct counts.

## Check the numbers

The final presentation uses illustrative data. The repository ships a smaller SQLite example with different names and dates. Both use `CMP001`, `P001` and `DE`.

| Source | Campaign and product | Reserved | Ordered | Conversion |
|---|---|---:|---:|---:|
| Slide 8, five example rows | Mi 17 Launch Campaign · Mi Phone 17 | 2 | 1 | 50.00% |
| Slides 3 and 8, full example | Mi 17 Launch Campaign · Mi Phone 17 | 8,642 | 1,815 | 21.00% |
| [Local CSV data](sample_data/) | Mi 17 Launch · Phone Mi 17 Pro | 8 | 5 | 62.50% |

The [warehouse design](docs/03_SQL_ANALYTICS.md) uses one row per user, campaign, product and site in each daily snapshot. The local data represents the site with `fcountry_code`. Use the same snapshot and filters when comparing results.

## Run locally

Use Python 3.10 or later. From the repository root, create an environment and install the dependencies.

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python -m pytest -q
test -f .env || cp .env.example .env
```

Set `OPENAI_API_KEY` in your local `.env` for question extraction and RAG. Start the API with `python -m uvicorn app.main:app --reload`. In another terminal, try the local example.

```bash
curl http://127.0.0.1:8000/health
curl -X POST http://127.0.0.1:8000/ask \
  -H 'Content-Type: application/json' \
  -d '{"question":"What was the conversion rate for CMP001, product P001, in Germany?"}'
```

The SQLite adapter rebuilds demo tables from [sample_data](sample_data/) on initialization. Use a dedicated demo database. The health endpoint does not exercise the model or database.

## Explore the implementation

- [Python modules](docs/06_CODE_WALKTHROUGH.md) and [reading guide](docs/07_CODE_READING_GUIDE.md)
- [Filter checks and ambiguous names](docs/05_ENTITY_RESOLUTION.md)
- [FastAPI, query backends and Kubernetes deployment](docs/04_SERVING_BACKENDS.md)
- [Configuration](config/README.md) and [learning notebooks](notebooks/README.md)
