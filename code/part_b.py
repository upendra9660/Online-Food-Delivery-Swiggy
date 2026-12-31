"""Part B: where the order volume sits, and two claims tested.

Run from the repository root, after part_a.py:  python3 code/part_b.py
"""
import sys
sys.path.insert(0, ".")

import os

import pandas as pd

from helpers import welch_test
from part_a import load_clean_tier1, write_results

ALPHA = 0.05
MIN_CELL_SIZE = 10


def summarise(df, key):
    """Restaurants, total orders, mean orders and mean rating per value of one column."""
    groups = df.groupby(key)
    return pd.DataFrame({
        "restaurants": groups["monthly_orders"].count(),
        "total_orders": groups["monthly_orders"].sum(),
        "mean_orders": groups["monthly_orders"].mean(),
        "mean_rating": groups["rating"].mean(),
    })


def build_cuisine_table(df):
    """Full-precision cuisine table; Part C scores this one, not the rounded CSV."""
    return summarise(df, "cuisine").sort_values(by="total_orders", ascending=False)


def whole_number(x):
    return int(x) if x == int(x) else float(x)


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    tier1 = load_clean_tier1()

    cuisine = build_cuisine_table(tier1)
    cuisine.to_csv("outputs/part_b_cuisine_table.csv", index_label="cuisine",
                   float_format="%.4f", lineterminator="\n")

    tier = summarise(tier1, "price_tier")[["restaurants", "total_orders", "mean_orders"]]
    tier = tier.sort_values(by="mean_orders", ascending=False)
    tier.to_csv("outputs/part_b_tier_table.csv", index_label="price_tier",
                float_format="%.4f", lineterminator="\n")

    tier1["cell"] = tier1["cuisine"] + " | " + tier1["price_tier"]
    cell = summarise(tier1, "cell")[["restaurants", "mean_orders"]]
    cell = cell[cell["restaurants"] >= MIN_CELL_SIZE].sort_values(by="mean_orders", ascending=False)
    cell.to_csv("outputs/part_b_cell_table.csv", index_label="cell",
                float_format="%.4f", lineterminator="\n")

    by_mean = cuisine.sort_values(by="mean_orders", ascending=False)
    results = {
        "top_cuisine_by_total_orders": cuisine.index[0],
        "top_cuisine_total_orders": whole_number(cuisine["total_orders"].iloc[0]),
        "top_cuisine_by_mean_orders": by_mean.index[0],
        "top_cuisine_mean_orders": float(by_mean["mean_orders"].iloc[0]),
        "top_price_tier_by_mean_orders": tier.index[0],
    }
    for name in ["Budget", "Mid", "Premium", "Luxe"]:
        results["mean_orders_" + name] = float(tier.loc[name, "mean_orders"])
    results["cells_with_10_or_more"] = len(cell)
    results["best_cell"] = cell.index[0]
    results["best_cell_mean_orders"] = float(cell["mean_orders"].iloc[0])

    # H0: mean(a) >= mean(b) against H1: mean(a) < mean(b)
    tests = [
        ("test1", "price_tier", "Premium", "Mid"),
        ("test2", "cuisine", "Pizza", "Mughlai"),
    ]
    for name, column, group_a, group_b in tests:
        a = tier1[tier1[column] == group_a]["monthly_orders"]
        b = tier1[tier1[column] == group_b]["monthly_orders"]
        mean_a, mean_b, t, dof, p = welch_test(a, b)
        results[name + "_mean_a"] = float(mean_a)
        results[name + "_mean_b"] = float(mean_b)
        results[name + "_t"] = float(t)
        results[name + "_df"] = float(dof)
        results[name + "_p_one_tail"] = float(p)
        results[name + "_reject_h0"] = "yes" if p < ALPHA else "no"

    write_results("outputs/part_b_results.txt", results)
    print("Part B results and three tables written")
