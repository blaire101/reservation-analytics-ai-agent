# Configuration

The project keeps environment behavior separate from secrets.

## Files

| File | Purpose |
|---|---|
| `local.env` | Default SQLite learning mode |
| `aws.env` | AWS Athena |
| `internal.env` | Internal SQL Gateway backend |

## Common Keys

```text
APP_ENV
DATA_BACKEND
KNOWLEDGE_DIR
DATA_REGION
DATA_CLUSTER
DATA_DATABASE
OPENAI_MODEL
OPENAI_EMBEDDING_MODEL
```

Backend-specific keys:

```text
SQLite:      SQLITE_PATH
Athena: ATHENA_WORKGROUP, ATHENA_OUTPUT_LOCATION
SQL Gateway: SQL_GATEWAY_ENDPOINT
```

## Secrets

Do not place real secrets in `config/*.env`.

Create a root `.env` file from `.env.example`:

```bash
test -f .env || cp .env.example .env
```

Typical secrets:

```text
OPENAI_API_KEY
SQL_GATEWAY_USER_ID
SQL_GATEWAY_TOKEN
```

The loader reads the selected `config/*.env` file first, then `.env`, and finally applies process environment variables as the highest-priority values.

## Examples

```python
load_settings("config/local.env")
load_settings("config/aws.env")
load_settings("config/internal.env")
```

To switch the internal route from Singapore to Europe, edit only:

```text
DATA_REGION=eu
DATA_CLUSTER=eu-prod
SQL_GATEWAY_ENDPOINT=https://sql-gateway-eu.example.internal/query
```

## Entity names

The [dimension repository](../app/analytics/resolution/repository.py) checks IDs and looks up names using SQL. Use a stored name such as Germany or a stable code such as DE. If several candidates match, retry with one ID. See [filter checks](../docs/05_ENTITY_RESOLUTION.md).
