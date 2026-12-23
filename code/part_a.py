import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import load_csv, drop_exact_duplicates, count_distinct, fmt

STATE_SYNONYMS = {
    "m.p.": "Madhya Pradesh",
    "u.p.": "Uttar Pradesh",
    "tamilnadu": "Tamil Nadu",
    "w. bengal": "West Bengal",
}


def clean_state(value):
    """Strip spaces, lower-case, apply synonyms, otherwise title-case."""
    text = str(value).strip().lower()
    if text in STATE_SYNONYMS:
        return STATE_SYNONYMS[text]
    return text.title()


def build_clean_data():
    """Apply the pinned cleaning rules in order.
    Returns (joined, tier2, stats). `joined` is the table after step 8, `tier2` is step 9."""
    stats = {}

    demo_raw = load_csv("data/demographics_raw.csv")
    econ = load_csv("data/digital_economy_raw.csv")

    # Rule 1: duplicates (demographic table only), keep first, count before dropping
    stats["raw_demographic_rows"] = int(len(demo_raw))
    demo = drop_exact_duplicates(demo_raw).copy()
    stats["demographic_rows_after_dedupe"] = int(len(demo))
    stats["duplicate_rows"] = stats["raw_demographic_rows"] - stats["demographic_rows_after_dedupe"]

    # Rule 2: count the defects (after dedupe, before any replacement)
    stats["distinct_state_spellings_before"] = count_distinct(demo["state"])
    stats["impossible_literacy"] = int((demo["literacy_pct"] > 100).sum())
    stats["zero_population_2021"] = int((demo["population_2021"] == 0).sum())

    # Values needed for rules 4 and 5, computed BEFORE anything is replaced
    median_valid_literacy = demo.loc[demo["literacy_pct"] <= 100, "literacy_pct"].median()
    mean_internet = econ["internet_users_pct"].mean()      # mean() skips blanks
    mean_smartphone = econ["smartphone_users_pct"].mean()
    stats["median_valid_literacy"] = float(median_valid_literacy)
    stats["blank_internet"] = int(econ["internet_users_pct"].isna().sum())
    stats["blank_smartphone"] = int(econ["smartphone_users_pct"].isna().sum())
    stats["mean_internet_observed"] = float(mean_internet)
    stats["mean_smartphone_observed"] = float(mean_smartphone)

    # Rule 3: standardise state
    demo["state"] = demo["state"].map(clean_state)
    stats["distinct_state_after"] = count_distinct(demo["state"])
    assert stats["distinct_state_after"] == 12, "expected exactly 12 states after standardising"

    # Rule 4: impossible literacy -> median of valid values
    demo["literacy_pct"] = demo["literacy_pct"].map(
        lambda v: median_valid_literacy if v > 100 else v)

    # Rule 5: blank digital indicators -> observed mean
    econ = econ.copy()
    econ["internet_users_pct"] = econ["internet_users_pct"].fillna(mean_internet)
    econ["smartphone_users_pct"] = econ["smartphone_users_pct"].fillna(mean_smartphone)

    # Rule 6: inner join
    joined = pd.merge(demo, econ, on="district_id", how="inner")
    stats["economy_rows"] = int(len(econ))
    stats["inner_merge_rows"] = int(len(joined))
    stats["economy_only_rows"] = stats["economy_rows"] - stats["inner_merge_rows"]

    # Rule 7: drop zero 2021 population
    joined = joined[joined["population_2021"] > 0].copy()
    stats["rows_after_dropping_zero_population"] = int(len(joined))

    # Rule 8: growth
    joined["growth_pct"] = ((joined["population_2021"] - joined["population_2011"])
                            / joined["population_2011"] * 100)

    # Rule 9: the Tier-2 pool
    for n in (1, 2, 3):
        stats[f"districts_Tier_{n}"] = int((joined["city_tier"] == f"Tier-{n}").sum())
    tier2 = joined[joined["city_tier"] == "Tier-2"].copy()
    stats["tier2_mean_growth_pct"] = float(tier2["growth_pct"].mean())
    stats["tier2_mean_literacy_pct"] = float(tier2["literacy_pct"].mean())
    stats["tier2_mean_internet_pct"] = float(tier2["internet_users_pct"].mean())
    stats["tier2_mean_income_INR"] = float(tier2["per_capita_income_INR"].mean())

    return joined, tier2, stats


KEYS = [
    "raw_demographic_rows", "duplicate_rows", "demographic_rows_after_dedupe",
    "distinct_state_spellings_before", "distinct_state_after", "impossible_literacy",
    "zero_population_2021", "median_valid_literacy", "blank_internet", "blank_smartphone",
    "mean_internet_observed", "mean_smartphone_observed", "economy_rows", "inner_merge_rows",
    "economy_only_rows", "rows_after_dropping_zero_population", "districts_Tier_1",
    "districts_Tier_2", "districts_Tier_3", "tier2_mean_growth_pct", "tier2_mean_literacy_pct",
    "tier2_mean_internet_pct", "tier2_mean_income_INR",
]


if __name__ == "__main__":
    # Fingerprint (raw files, as generated)
    d = load_csv("data/demographics_raw.csv")
    e = load_csv("data/digital_economy_raw.csv")
    fingerprint = [
        f"demographics_raw.csv rows = {len(d)}",
        f"digital_economy_raw.csv rows = {len(e)}",
        f"sum of population_2011 = {int(d['population_2011'].sum())}",
        f"sum of per_capita_income_INR = {int(e['per_capita_income_INR'].sum())}",
    ]
    with open("outputs/fingerprint.txt", "w") as f:
        f.write("\n".join(fingerprint) + "\n")
    print("\n".join(fingerprint))

    _, _, stats = build_clean_data()
    with open("outputs/part_a_results.txt", "w") as f:
        for k in KEYS:
            f.write(f"{k} = {fmt(stats[k])}\n")
    print()
    print(open("outputs/part_a_results.txt").read())
