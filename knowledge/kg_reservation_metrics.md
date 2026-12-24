# Reservation metrics

## What counts as a reservation?

A reservation records a user's intent to buy a product during a campaign. Each daily snapshot in `dm_reservation_subject_df` has one row per user, campaign, product and site. The demo represents the site with `fcountry_code`.

## What counts as an order?

A qualifying order matches the same user, product and site. It must follow the reservation and fall within the campaign’s launch window. The upstream warehouse uses a Spark SQL time-window join to set the order flag. An order outside that window does not count toward conversion.

## How are users counted?

Use the same snapshot, campaign, product scope and market for each count. Count each person once per metric, even if that person placed multiple qualifying orders.

| Metric | Definition | Mart field |
|---|---|---|
| `reserved_users` | Distinct users who reserved | `freserve_flag = 1` |
| `ordered_users` | Distinct reserved users who placed a qualifying order | `forder_flag = 1` |
| `reserved_not_ordered` | Distinct users who reserved but did not place a qualifying order | `ftag_reserved_not_paid = 1` |

The legacy field name `ftag_reserved_not_paid` means reserved without a qualifying order. It does not independently measure payment status.

## How is reservation-to-order conversion calculated?

Divide the number of distinct reserved users who placed a qualifying order by the number of distinct reserved users. Multiply by 100 to express the result as a percentage.

The presentation illustrates the formula with 1,815 converted users out of 8,642 reserved users, or 21.00%. These are illustrative figures. For a campaign result, query the data mart.

If nobody reserved, the rate is undefined. The reference SQL returns NULL. The Python service displays 0.00% for this case.

## How are campaign filters checked?

Validate stable IDs directly. Look up country and product names when provided, then identify a single campaign. If there is insufficient context, ask for details. If multiple candidates match, ask the user to select one ID. If a campaign name has no match, suggest campaigns that started in the past three months for the same verified product and market. The user must confirm an ID in a new request before the metric query runs. If no alternatives exist or an explicit ID is invalid, report that the lookup failed and stop.

## Which results can the agent return?

The knowledge path explains definitions. The analytics path returns counts, conversion rates or a summary. Detail requests for `reserved_not_ordered` can return up to 100 matching rows with `fuser_id_hash`. The response excludes raw `fuser_id` values.
