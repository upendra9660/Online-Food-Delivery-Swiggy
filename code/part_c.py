"""Part C: score the twelve cuisines and test how stable the top three are.

Run from the repository root, after part_b.py:  python3 code/part_c.py
"""
import sys
sys.path.insert(0, ".")

import os

from part_a import load_clean_tier1, write_results
from part_b import build_cuisine_table

# (weight on z_mean_orders, weight on z_mean_rating, weight on z_restaurants)
BASE = (0.50, 0.30, -0.20)
ALTERNATIVES = {
    "demand": (0.70, 0.20, -0.10),
    "quality": (0.30, 0.50, -0.20),
    "headroom": (0.40, 0.20, -0.40),
}


def z_score(column):
    return (column - column.mean()) / column.std()


def weighted_score(z, weights):
    return (weights[0] * z["z_mean_orders"]
            + weights[1] * z["z_mean_rating"]
            + weights[2] * z["z_restaurants"])


def top_three(scores):
    return list(scores.sort_values(ascending=False).head(3).index)


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    cuisine = build_cuisine_table(load_clean_tier1())

    z = cuisine[[]].copy()
    for column in ["mean_orders", "mean_rating", "restaurants"]:
        z["z_" + column] = z_score(cuisine[column])
    z["score"] = weighted_score(z, BASE)
    ranked = z.sort_values(by="score", ascending=False)
    ranked.to_csv("outputs/part_c_scores.csv", index_label="cuisine",
                  float_format="%.4f", lineterminator="\n")

    picks = list(ranked.index[:3])
    results = {}
    for i, pick in enumerate(picks, start=1):
        results[f"pick_{i}"] = pick
    for i, pick in enumerate(picks, start=1):
        results[f"pick_{i}_score"] = float(ranked.loc[pick, "score"])

    alternative_picks = {}
    for name, weights in ALTERNATIVES.items():
        alternative_picks[name] = top_three(weighted_score(z, weights))
        results["top3_" + name] = "; ".join(alternative_picks[name])

    stable = [p for p in picks if all(p in top for top in alternative_picks.values())]
    results["stable_in_all_four"] = "; ".join(stable) if stable else "none"
    results["count_stable_in_all_four"] = len(stable)

    write_results("outputs/part_c_results.txt", results)
    print("Part C results and scores written")
