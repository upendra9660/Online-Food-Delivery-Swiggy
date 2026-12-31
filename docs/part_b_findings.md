# Part B findings: where the orders are

Numbers come from `outputs/part_b_results.txt` and the three `outputs/part_b_*_table.csv` files. They cover the 1257 clean Tier-1 restaurants in one month.

## (a) Which cuisine leads

**North Indian** is first by total orders, with 97609. **Biryani** is first by mean orders per restaurant, with 590.3534 against 508.3802 for North Indian. The two differ because a total is the number of restaurants times the average: North Indian has 192 restaurants and Biryani 116, so North Indian wins on size while Biryani wins per restaurant.

## (b) Which price tier and which cell lead

The **Mid** tier (INR 300 to 599) leads with 433.1409 mean orders, followed by Budget (361.4941), Premium (325.3695) and Luxe (172.4222). The best cuisine-and-price cell is **Biryani | Mid**, with 627.2469 mean orders across 81 restaurants. It ranks first of the 26 cells that have at least 10 restaurants.

## (c) Test 1: "premium restaurants are where the volume is"

- **H0:** mean orders of Premium restaurants ≥ mean orders of Mid restaurants.
- **H1:** mean orders of Premium restaurants < mean orders of Mid restaurants.
- **Significance level:** alpha = 0.05, one-tailed.
- **Result:** Premium 325.3695, Mid 433.1409, t = -6.6342, df = 414.6393, one-tailed p-value = 0.0000 as printed to 4 decimals (that is, below 0.00005, not exactly zero).
- **Decision:** reject H0, because the p-value is below 0.05.

The data contradicts the manager's claim. Premium restaurants average 433.1409 − 325.3695 = 107.7714 fewer orders than Mid ones. Premium also brings a small part of the total volume: 66050 / 480255 = 0.1375.

A **Type I error** here would mean concluding that Premium restaurants get fewer orders than Mid ones when in truth they do not. The team would then wrongly move onboarding effort away from Premium restaurants.

## (d) Test 2: "Pizza and Mughlai are equally popular"

- **H0:** mean orders of Pizza restaurants ≥ mean orders of Mughlai restaurants.
- **H1:** mean orders of Pizza restaurants < mean orders of Mughlai restaurants.
- **Significance level:** alpha = 0.05, one-tailed.
- **Result:** Pizza 332.1134, Mughlai 332.2267, t = -0.0053, df = 159.8311, one-tailed p-value = 0.4979.
- **Decision:** fail to reject H0, because the p-value is above 0.05.

The sample means are only 332.2267 − 332.1134 = 0.1133 orders apart. Even so, failing to reject H0 is **not proof** that Pizza does at least as well as Mughlai, nor that the two cuisines are equal. It says only that this sample (97 Pizza and 75 Mughlai restaurants) gives no convincing evidence that Pizza is lower. A real difference could still be hidden by the spread between restaurants.

A **Type II error** here would mean that Pizza restaurants truly receive fewer orders than Mughlai ones and the test missed it. The team would then treat the two as interchangeable and pass over the stronger cuisine.

## (e) A lurking variable

**Cuisine** could explain the price-tier pattern without price causing it: 36 of the 45 Luxe restaurants serve Continental food, which averages only 160.9846 orders, so a low Luxe average may reflect what is cooked rather than what it costs. The data shows correlation, not causation.
