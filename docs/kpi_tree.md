# KPI tree: monthly orders across Tier-1 listings

All values come from `outputs/part_a_results.txt`, `outputs/part_b_results.txt` or `outputs/part_b_cuisine_table.csv`. Ratios show their arithmetic.

## Tree

- **North Star: `total_monthly_orders` = 480255** (sum of `monthly_orders` over the clean Tier-1 rows)
  - = **`tier1_rows` = 1257** (how many restaurants are listed)
  - × **`mean_monthly_orders` = 382.0644** (how many orders each one receives on average)
    - moved by the **price mix**: Mid-tier share of listings = 0.4630, and Mid restaurants average 433.1409 orders
    - moved by the **cuisine mix**: Biryani averages 590.3534 orders per restaurant, on 116 listings
  - **Guardrails:** mean rating 4.0872, chain share 0.1949, blank-rating share 0.0673, North Indian share of orders 0.2032

**Arithmetic check:** 1257 × 382.0644 = 480254.9508. The North Star is 480255. The gap of 0.0492 exists only because the printed mean is rounded to 4 decimals.

## North Star and influencing metrics

| Metric | Formula or column | Value | How it moves the North Star | Owning team |
|---|---|---|---|---|
| Monthly orders (North Star) | sum of `monthly_orders`, Tier-1 rows (`total_monthly_orders`) | 480255 | It is the North Star. | Category management |
| Listed restaurants | count of Tier-1 rows (`tier1_rows`) | 1257 | At the same average, each extra listing adds about 382 orders a month. | Restaurant onboarding |
| Average orders per restaurant | mean of `monthly_orders` (`mean_monthly_orders`) | 382.0644 | One more order per restaurant adds 1257 orders a month in total. | Growth marketing |
| Mid-tier share of listings | `tier_Mid / tier1_rows` = 582 / 1257 | 0.4630 | Mid restaurants average more orders (433.1409) than any other tier, so a larger Mid share goes with a higher overall average. | Pricing and menu partnerships |
| Orders per Biryani restaurant | mean of `monthly_orders` for Biryani (`top_cuisine_mean_orders`) | 590.3534 | Biryani has the highest average of the twelve cuisines, so its listings add more orders each than those of any other cuisine. | Cuisine category managers |

## Guardrails

| Guardrail | Formula or column | Value | How pushing the North Star could damage it | Owning team |
|---|---|---|---|---|
| Mean rating | mean of cleaned `rating`, Tier-1 rows (`mean_rating_clean`) | 4.0872 | Onboarding quickly to add orders can let weaker kitchens in and pull the average rating down. | Restaurant quality |
| Chain share | `chain_restaurants / tier1_rows` = 245 / 1257 | 0.1949 | Chains are the quickest way to add many listings at once, which can crowd out independent restaurants. | Key accounts (chain partnerships) |
| Blank-rating share | `blank_rating / rows_after_dedupe` = 109 / 1620 (all cities) | 0.0673 | A rush of new listings arrives without ratings, so more of the catalog has to be judged on a filled-in average. | Data quality |
| North Indian share of orders | `top_cuisine_total_orders / total_monthly_orders` = 97609 / 480255 | 0.2032 | Chasing volume where it is already largest makes the catalog depend more heavily on one cuisine. | Catalog strategy |

## What kind of analysis this is

The tree is **descriptive**: it states what happened in one monthly snapshot. Part C adds a **prescriptive** step by scoring the cuisines and recommending where to invest; nothing in this pack is predictive.
