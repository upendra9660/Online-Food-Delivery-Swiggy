"""Part A: load the raw extract, record its fingerprint, clean it and write the Part A results.

Run from the repository root:  python3 code/part_a.py
"""
import sys
sys.path.insert(0, ".")

import os

from helpers import count_distinct, drop_exact_duplicates, fmt, load_csv

RAW_PATH = "data/restaurants_raw.csv"
TIER1 = ["Mumbai", "Delhi", "Bengaluru", "Hyderabad", "Chennai", "Kolkata", "Pune", "Ahmedabad"]
CITY_SYNONYMS = {
    "bangalore": "Bengaluru",
    "new delhi": "Delhi",
    "bombay": "Mumbai",
    "calcutta": "Kolkata",
    "madras": "Chennai",
}


def clean_city(value):
    key = value.strip().lower()
    return CITY_SYNONYMS.get(key, key.title())


def clean_cuisine(value):
    key = value.strip().lower().replace("-", " ")
    if key == "fastfood":
        key = "fast food"
    return key.title()


def clean_chain(value):
    return 1 if value.strip().lower() in ("yes", "y") else 0


def price_tier(price):
    if price < 300:
        return "Budget"
    if price < 600:
        return "Mid"
    if price < 1000:
        return "Premium"
    return "Luxe"


def clean_restaurants(raw):
    """Apply the seven pinned cleaning rules in order.

    Returns (tier1, results, extra): the clean Tier-1 table, the Part A results keys in
    the required order, and the supporting counts used only by the data dictionary.
    """
    # Rule 1: drop exact duplicates, keep the first occurrence, keep the file order.
    df = drop_exact_duplicates(raw).copy()

    # Rule 2: count the defects before anything is changed.
    bad_rating = df["rating"] > 5
    bad_price = df["price_for_two"] > 3000
    bad_orders = df["monthly_orders"] < 0
    blank_rating = int(df["rating"].isna().sum())
    city_spellings = count_distinct(df["city"])
    cuisine_spellings = count_distinct(df["cuisine"])
    chain_nonstandard = int(((df["is_chain"] != "Yes") & (df["is_chain"] != "No")).sum())

    # Rule 3: standardise the text columns.
    df["city"] = df["city"].map(clean_city)
    df["cuisine"] = df["cuisine"].map(clean_cuisine)
    df["is_chain"] = df["is_chain"].map(clean_chain)

    # Rule 4: compute all three medians of the valid values first, then replace.
    # A blank rating fails "rating <= 5", so blanks are ignored here and stay blank.
    median_rating = float(df[df["rating"] <= 5]["rating"].median())
    median_price = float(df[df["price_for_two"] <= 3000]["price_for_two"].median())
    median_orders = float(df[df["monthly_orders"] >= 0]["monthly_orders"].median())
    df["rating"] = df["rating"].mask(bad_rating, median_rating)
    df["price_for_two"] = df["price_for_two"].astype(float).mask(bad_price, median_price)
    df["monthly_orders"] = df["monthly_orders"].astype(float).mask(bad_orders, median_orders)

    # Rule 5: compute the mean of the non-blank ratings, then fill the blanks with it.
    mean_rating_observed = float(df["rating"].mean())
    df["rating"] = df["rating"].fillna(mean_rating_observed)

    # Rule 6: keep the eight Tier-1 cities only.
    tier1 = df[df["city"].isin(TIER1)].copy()

    # Rule 7: price tier from the cleaned price.
    tier1["price_tier"] = tier1["price_for_two"].map(price_tier)

    results = {
        "raw_rows": len(raw),
        "duplicate_rows": len(raw) - len(df),
        "rows_after_dedupe": len(df),
        "blank_rating": blank_rating,
        "impossible_rating": int(bad_rating.sum()),
        "impossible_price": int(bad_price.sum()),
        "negative_orders": int(bad_orders.sum()),
        "distinct_city_spellings_before": city_spellings,
        "distinct_cuisine_spellings_before": cuisine_spellings,
        "distinct_city_after": count_distinct(df["city"]),
        "distinct_cuisine_after": count_distinct(df["cuisine"]),
        "median_valid_rating": median_rating,
        "median_valid_price": median_price,
        "median_valid_orders": median_orders,
        "mean_rating_observed": mean_rating_observed,
        "tier1_rows": len(tier1),
        "tier2_rows_excluded": len(df) - len(tier1),
        "chain_restaurants": int(tier1["is_chain"].sum()),
    }
    for tier in ["Budget", "Mid", "Premium", "Luxe"]:
        results["tier_" + tier] = int((tier1["price_tier"] == tier).sum())
    total = float(tier1["monthly_orders"].sum())
    results["total_monthly_orders"] = int(total) if total == int(total) else total
    results["mean_monthly_orders"] = float(tier1["monthly_orders"].mean())
    results["mean_rating_clean"] = float(tier1["rating"].mean())

    extra = {"is_chain_nonstandard_spellings": chain_nonstandard}
    return tier1, results, extra


def load_clean_tier1():
    """The cleaned Tier-1 table, for Parts B and C."""
    return clean_restaurants(load_csv(RAW_PATH))[0]


def write_results(path, results):
    with open(path, "w", newline="\n", encoding="utf-8") as f:
        for key, value in results.items():
            f.write(f"{key} = {fmt(value)}\n")


if __name__ == "__main__":
    os.makedirs("outputs", exist_ok=True)
    raw_table = load_csv(RAW_PATH)

    fingerprint = [
        f"restaurants_raw.csv rows = {len(raw_table)}",
        f"sum of monthly_orders = {int(raw_table['monthly_orders'].sum())}",
        f"sum of price_for_two = {int(raw_table['price_for_two'].sum())}",
    ]
    with open("outputs/fingerprint.txt", "w", newline="\n", encoding="utf-8") as f:
        f.write("\n".join(fingerprint) + "\n")
    print("\n".join(fingerprint))

    _, part_a_results, part_a_extra = clean_restaurants(raw_table)
    write_results("outputs/part_a_results.txt", part_a_results)
    write_results("outputs/part_a_extra.txt", part_a_extra)
    print("Part A results written")
