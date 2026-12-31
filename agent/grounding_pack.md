# Grounding pack

## 1. Grounding data

Treat these facts as true. The data is synthetic and covers one month.

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Restaurants in the analysis (clean, eight Tier-1 cities) | 1257 | `outputs/part_a_results.txt` |
| 2 | Monthly orders across those restaurants, and the mean per restaurant | 480255 and 382.0644 | `outputs/part_a_results.txt` |
| 3 | Data problems fixed: duplicate rows; blank ratings; ratings above 5; prices above INR 3000; negative order counts | 45; 109; 14; 13; 13 | `outputs/part_a_results.txt` |
| 4 | Cuisine with the most total orders | North Indian, 97609 orders from 192 restaurants | `outputs/part_b_cuisine_table.csv` |
| 5 | Cuisine with the highest mean orders per restaurant | Biryani, 590.3534 from 116 restaurants | `outputs/part_b_cuisine_table.csv` |
| 6 | Mean orders by price tier | Mid 433.1409; Budget 361.4941; Premium 325.3695; Luxe 172.4222 | `outputs/part_b_results.txt` |
| 7 | Best cuisine-and-price cell with at least 10 restaurants | Biryani in the Mid tier, 627.2469 mean orders | `outputs/part_b_results.txt` |
| 8 | Test 1, Premium against Mid (H1: Premium lower) | p-value 0.0000 to 4 decimals; reject H0 | `outputs/part_b_results.txt` |
| 9 | Test 2, Pizza against Mughlai (H1: Pizza lower) | means 332.1134 and 332.2267; p-value 0.4979; do not reject H0 | `outputs/part_b_results.txt` |
| 10 | Pick 1: Biryani | score 0.8050; mean orders 590.3534; mean rating 4.1004; 116 restaurants | `outputs/part_c_scores.csv`, `outputs/part_b_cuisine_table.csv` |
| 11 | Pick 2: South Indian | score 0.3730; mean orders 442.5410; mean rating 4.1838; 122 restaurants | `outputs/part_c_scores.csv`, `outputs/part_b_cuisine_table.csv` |
| 12 | Pick 3: Mughlai | score 0.2326; mean orders 332.2267; mean rating 4.2032; 75 restaurants | `outputs/part_c_scores.csv`, `outputs/part_b_cuisine_table.csv` |
| 13 | Fourth place: Desserts | score 0.2063 | `outputs/part_c_scores.csv` |
| 14 | Top three with more weight on demand | Biryani; North Indian; South Indian | `outputs/part_c_results.txt` |
| 15 | Top three with more weight on quality | Desserts; Bakery; Biryani | `outputs/part_c_results.txt` |
| 16 | Top three with more weight on headroom | Biryani; Mughlai; Bakery | `outputs/part_c_results.txt` |
| 17 | Picks in the top three under all four weight sets | Biryani only | `outputs/part_c_results.txt` |

The score is 0.50 × z of mean orders + 0.30 × z of mean rating − 0.20 × z of number of restaurants. More restaurants lowers the score, because a crowded cuisine has less room for new listings.

## 2. Decision guidelines

1. **Read a ranking with its gaps.** A small score gap is close to a tie, not a clear win.
2. **A pick is firm only if it is stable.** It must be in the top three under all four weight sets. Any other pick is conditional and is piloted before money is committed.
3. **A difference counts as real only if it was tested.** Use the one-tailed test at alpha 0.05. Failing to reject H0 means "not shown", never "equal".
4. **Never recommend on one number alone.** Look at mean orders, mean rating and number of restaurants together. Never rank by total orders, which rewards cuisines for having many restaurants.
5. **Do not turn correlation into cause.** One monthly snapshot of listings cannot show that adding restaurants adds orders, nor any trend.
6. **Ignore small groups.** Do not draw conclusions from a cuisine-and-price cell with fewer than 10 restaurants.
