# Part C recommendation: three cuisines for more catalog investment

**Invest in Biryani now. Treat South Indian and Mughlai as conditional picks and pilot them first.** Biryani is the only pick that survives every set of weights tested.

Numbers come from `outputs/part_c_scores.csv`, `outputs/part_c_results.txt` and `outputs/part_b_cuisine_table.csv`.

## (a) The three picks

| Rank | Cuisine | `mean_orders` | `mean_rating` | `restaurants` | `score` | Status |
|---|---|---|---|---|---|---|
| 1 | Biryani | 590.3534 | 4.1004 | 116 | 0.8050 | Firm |
| 2 | South Indian | 442.5410 | 4.1838 | 122 | 0.3730 | Conditional |
| 3 | Mughlai | 332.2267 | 4.2032 | 75 | 0.2326 | Conditional |

The picks earn their places for different reasons. Biryani has the highest demand per restaurant of all twelve cuisines. South Indian has above-average demand and an above-average rating. Mughlai's orders per restaurant are below the Tier-1 average (332.2267 against 382.0644), so it is chosen for its rating and its small number of listings, not for demand.

## (b) How stable the picks are

| Weight set | Top three |
|---|---|
| Base | Biryani; South Indian; Mughlai |
| `demand` | Biryani; North Indian; South Indian |
| `quality` | Desserts; Bakery; Biryani |
| `headroom` | Biryani; Mughlai; Bakery |

- **Biryani is stable:** it is in the top three of all four sets.
- **South Indian is not stable:** it stays under `demand` and drops out under `quality` and `headroom`.
- **Mughlai is not stable:** it stays under `headroom` and drops out under `demand` and `quality`.

An unstable pick depends on what the category lead values, not only on the data. I would therefore ask the lead to agree the weights first, then onboard a small pilot group in South Indian and Mughlai. Each would be expanded only if the new listings at least match that cuisine's current average orders (442.5410 and 332.2267). If the lead puts rating or headroom first, Bakery should be reviewed as the alternative, because it appears in both of those top threes.

## (c) The gap between third and fourth

Mughlai (0.2326) leads fourth-placed Desserts (0.2063) by only 0.2326 − 0.2063 = 0.0263, far less than the gap of 0.8050 − 0.3730 = 0.4320 between first and second, so third place is close to a tie and should not be read as a clear win.

## (d) Caveat and limitation

- **Caveat:** the score uses averages of restaurants that are already listed. High orders go together with these cuisines, but the data does not show that adding listings causes more orders; new restaurants might only take orders from existing ones.
- **Limitation:** the data is a single monthly snapshot of listings, so it cannot show growth, seasonality or whether a cuisine is rising or falling.
