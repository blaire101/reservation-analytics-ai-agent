# Analytics (SQL) — Validating and resolving business entities

[![An unknown campaign name can trigger recent suggestions. Multiple matches require clarification.](architecture/06-filter-checks.png)](architecture/06-filter-checks.svg)

The [validator](../app/analytics/validation/validator.py) checks for at least one business clue. Without one, the agent asks for clarification. The [resolver](../app/analytics/resolution/service.py) checks country and product when provided, then looks up the campaign. It checks supplied IDs directly and looks up names in dimension tables.

| Campaign lookup | Outcome | What happens next |
|---|---|---|
| Unknown name with recent alternatives | `clarification` | Suggest recent campaigns for the same product and market. Wait for a new request with one ID. |
| Invalid explicit ID or no alternatives | `not_found` | Stop before the metric query. |
| Multiple matches | `clarification` | Return up to eight candidates. The user retries with one ID. |
| One match | `resolved` | Pass the verified context to the [metric check](03_SQL_ANALYTICS.md). |

## Recent campaign suggestions

If the name lookup fails, both product and market must already be verified. The agent lists up to eight campaigns that started in the past three calendar months, newest first. It shows the name, start date and ID. Even a single suggestion requires confirmation. An explicit campaign ID always gets an exact lookup.

Remote backends use the UTC date. The bundled SQLite demo uses the latest campaign snapshot date so the example remains reproducible. Try an unknown campaign name with `P001` and `DE`, then repeat the question with the chosen ID and the same filters.

For the slide example, Mi 17 Launch Campaign maps to **CMP001**, Mi Phone 17 to **P001** and Germany to **DE**. The [local demo](../README.md#check-the-numbers) uses different names for those IDs.

Dimension lookups can execute SQL during resolution. The metric query waits until the campaign is unambiguous and the metric is approved.
