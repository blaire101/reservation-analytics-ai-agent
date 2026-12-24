# From a reservation question to a verified rate

## Select an approved query

[![The application checks the metric and builds SQL with verified IDs.](architecture/04-sql-analytics.png)](architecture/04-sql-analytics.svg)

The presentation asks how many people in Germany reserved the Mi Phone 17 during the Mi 17 Launch Campaign. [Entity resolution](05_ENTITY_RESOLUTION.md) confirms the scope as `DE`, `P001` and `CMP001`.

[AnalyticsService](../app/analytics/service.py) checks the [metric registry](../app/analytics/metrics/registry.py). The [SQL builders](../app/analytics/metrics/reservation.py) use verified IDs. The query backend returns counts and Python formats the requested result.

| Request | Result |
|---|---|
| `reserved_users`, `ordered_users`, `reserved_not_ordered` | Distinct user counts based on the corresponding mart flags |
| `conversion_rate` | Ordered users divided by reserved users, expressed as a percentage |
| `summary` | All three counts and the conversion rate |
| `reserved_not_ordered` with details requested | Up to 100 matching rows with hashed user IDs |

## How an order qualifies

[![The warehouse matches user, product, site and time before building the daily snapshot.](architecture/07-reservation-mart.png)](architecture/07-reservation-mart.svg)

The upstream Spark SQL job matches a reservation and an order on **user, product and site**. The order must come after the reservation and fall within the campaign’s launch window. The daily snapshot contains one row per **user × campaign × product × site**.

The agent queries the prepared flags in `dm_reservation_subject_df`. The upstream join is part of the warehouse design. The local demo loads a single snapshot from CSV. The current summary SQL has no date predicate, so a multi-day source needs a snapshot filter or a view scoped to one day.

## Verify the result

[![The sample gives 50%. The full illustrative snapshot gives 21.00%.](architecture/08-conversion.png)](architecture/08-conversion.svg)

- **Five sample rows.** U01 and U02 match the filters and reserved. Only U01 ordered, so the sample rate is 1/2 = **50%**.
- **Full example for April 30, 2026.** 1,815 of 8,642 people converted, giving **21.00%**.
- **No reservations.** The reference SQL uses `NULLIF` and returns `NULL`. The Python service displays **0.00%**.

### Reproduce the SQLite example

The local dataset uses different product and campaign names. Run this query against the seeded SQLite database for **8 reserved** and **5 ordered**, or **62.50%**.

```sql
SELECT COUNT(DISTINCT CASE WHEN freserve_flag = 1 THEN fuser_id END) AS reserved,
       COUNT(DISTINCT CASE WHEN forder_flag = 1 THEN fuser_id END) AS ordered
FROM dm_reservation_subject_df
WHERE fcampaign_id = 'CMP001'
  AND fproduct_id = 'P001'
  AND fcountry_code = 'DE';
```
