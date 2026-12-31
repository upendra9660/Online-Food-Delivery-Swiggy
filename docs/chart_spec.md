# Chart specification

Three charts carry the decision. They are specified here, not drawn. Every value is copied from the committed files in `outputs/`.

## Chart 1: Which cuisines score highest?

- **Question:** which cuisines deserve investment, and how clear is the lead?
- **Type and rule:** horizontal bar chart, sorted by score. The rule is **comparison**: one number across twelve named categories is read most accurately from bar length on a shared baseline, and horizontal bars leave room for the names.
- **Vertical axis:** cuisine (no unit), highest score at the top.
- **Horizontal axis:** investment score (weighted sum of z-scores, no unit), from -0.6 to 1.0.
- **Baseline:** zero, with positive bars running right and negative bars left. Bar length carries the value, so any other baseline would distort the comparison and push the lie factor (size of the effect drawn ÷ size of the effect in the data) above 1, which means exaggeration.
- **Colour:** hue marks a category, the status of the pick: blue for the firm pick (Biryani), orange for the conditional picks (South Indian, Mughlai), grey for the rest. Blue and orange stay distinct for colour-blind readers, and the status is also written beside the bar.
- **Values** (`outputs/part_c_scores.csv`, `outputs/part_c_results.txt`):

| Cuisine | Score | Status |
| --- | --- | --- |
| Biryani | 0.8050 | Firm pick |
| South Indian | 0.3730 | Conditional pick |
| Mughlai | 0.2326 | Conditional pick |
| Desserts | 0.2063 | Not picked |
| Bakery | 0.1634 | Not picked |
| North Indian | 0.0914 | Not picked |
| Pizza | -0.1612 | Not picked |
| Healthy Bowls | -0.2448 | Not picked |
| Fast Food | -0.2628 | Not picked |
| Street Food | -0.2928 | Not picked |
| Chinese | -0.3842 | Not picked |
| Continental | -0.5259 | Not picked |

## Chart 2: Do the picks combine demand, rating and room to grow?

- **Question:** how do demand and rating relate across cuisines, and which cuisines are already crowded?
- **Type and rule:** bubble scatter plot, one labelled point per cuisine. The rule is **relationship**: two numeric measures are compared for the same items, and bubble area adds the third.
- **Horizontal axis:** mean orders per restaurant (orders per month), from 0 to 700.
- **Vertical axis:** mean customer rating (points on a 0 to 5 scale), from 3.7 to 4.6.
- **Bubble area:** number of listed restaurants. Area, not diameter, is proportional to the count; scaling the diameter would exaggerate large cuisines and give a lie factor above 1.
- **Baseline:** zero on the orders axis. The rating axis does not start at zero, which is acceptable because a scatter plot is read by position, not length; starting at zero would squeeze every point into a thin band. The axis title says "axis starts at 3.7".
- **Colour:** the same blue, orange and grey as Chart 1, so a cuisine keeps its meaning across the dashboard.
- **Values** (`outputs/part_b_cuisine_table.csv`):

| Cuisine | Mean orders | Mean rating | Restaurants |
| --- | --- | --- | --- |
| Biryani | 590.3534 | 4.1004 | 116 |
| North Indian | 508.3802 | 4.0635 | 192 |
| Fast Food | 465.7677 | 3.8124 | 155 |
| South Indian | 442.5410 | 4.1838 | 122 |
| Chinese | 380.2979 | 3.8902 | 141 |
| Mughlai | 332.2267 | 4.2032 | 75 |
| Pizza | 332.1134 | 4.0125 | 97 |
| Street Food | 282.4583 | 3.9636 | 72 |
| Bakery | 242.1571 | 4.3551 | 70 |
| Desserts | 219.3750 | 4.5202 | 96 |
| Continental | 160.9846 | 4.0751 | 65 |
| Healthy Bowls | 150.2679 | 4.2581 | 56 |

## Chart 3: At which price does each cuisine sell best?

- **Question:** inside a cuisine, which price tier has the highest orders per restaurant?
- **Type and rule:** heatmap table with the value printed in every cell. The rule is **comparison** across two categories at once; 26 separate bars would hide the cuisine-by-price pattern.
- **Horizontal axis:** price tier in INR for two people, in order: Budget (below INR 300), Mid (INR 300 to 599), Premium (INR 600 to 999), Luxe (INR 1000 or more).
- **Vertical axis:** cuisine, sorted by mean orders per restaurant.
- **Cell value:** mean orders per restaurant (orders per month).
- **Baseline:** there are no bars, so the colour scale takes the role of the axis. It starts at zero and rises evenly to 650; starting it at the lowest cell would make small differences look large (a lie factor above 1).
- **Colour:** saturation of a single blue, from pale (few orders) to dark (many), because the measure is an ordered amount. No rainbow scale, since its colours have no natural order. The single-hue scale and the printed numbers keep it readable for colour-blind readers.
- **Values** (`outputs/part_b_cell_table.csv`; the number of restaurants is in brackets, and a dash means fewer than 10 restaurants, not zero orders):

| Cuisine | Budget | Mid | Premium | Luxe |
| --- | --- | --- | --- | --- |
| Biryani | 514.5000 (22) | 627.2469 (81) | 488.8462 (13) | - |
| North Indian | 366.5417 (24) | 551.4215 (121) | 477.8478 (46) | - |
| Fast Food | 474.1220 (82) | 456.3836 (73) | - | - |
| South Indian | 442.4884 (86) | 442.6667 (36) | - | - |
| Chinese | 365.2286 (35) | 404.3370 (92) | 260.0000 (14) | - |
| Mughlai | - | 372.2857 (28) | 332.4595 (37) | - |
| Pizza | - | 343.6600 (50) | 337.9730 (37) | - |
| Street Food | 282.0290 (69) | - | - | - |
| Bakery | 261.6731 (52) | 185.7778 (18) | - | - |
| Desserts | 193.1842 (38) | 237.5893 (56) | - | - |
| Continental | - | - | 151.9524 (21) | 174.3889 (36) |
| Healthy Bowls | - | 123.7500 (16) | 171.6061 (33) | - |

## The dashboard

The three charts sit in a **tiled** layout, so nothing overlaps and the order of reading is fixed: Chart 1 across the top as the answer, Chart 2 below left as the reason, and Chart 3 below right as the detail on price. **Chart 1 acts as the filter:** clicking a cuisine highlights its bubble in Chart 2 and keeps only its row in Chart 3. The reader gets one visible filter, a multi-select **cuisine** list, set to all twelve at the start. Filtering only hides or highlights; the scores are not recalculated, because each z-score is measured against all twelve cuisines. A note on the dashboard says that the data is one monthly snapshot of Tier-1 cities.
