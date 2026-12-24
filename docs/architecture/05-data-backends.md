# Query backend adapters

The query engine on [page 10](../04_SERVING_BACKENDS.md) can use different adapters. Entity resolution and analytics both call `backend.execute(sql)`.

| Configuration | Adapter | Use |
|---|---|---|
| `config/local.env` | SQLite | Rebuild the local tables from sample CSV files. |
| `config/aws.env` | Athena | Submit SQL to the configured AWS workgroup. |
| `config/internal.env` | SQL Gateway | Send SQL to a configured internal endpoint. |

[Backend factory](../../app/analytics/query/backend.py) · [Configuration](../../config/README.md)

The following supplemental diagram expands the query engine from the deployment.

[![Backend adapters](05-data-backends.png)](05-data-backends.svg)
