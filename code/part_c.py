import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt, count_distinct
from part_a import build_clean_data

WEIGHTS = {
    "base": (0.40, 0.30, 0.30),
    "growth": (0.60, 0.20, 0.20),
    "literacy": (0.20, 0.50, 0.30),
    "digital": (0.25, 0.25, 0.50),
}


def score_with(df, w):
    return w[0] * df["z_growth"] + w[1] * df["z_literacy"] + w[2] * df["z_internet"]


if __name__ == "__main__":
    _, tier2, _ = build_clean_data()
    df = tier2.copy()

    # C.1 z-scores (pandas std() as is) and base score
    df["z_growth"] = (df["growth_pct"] - df["growth_pct"].mean()) / df["growth_pct"].std()
    df["z_literacy"] = (df["literacy_pct"] - df["literacy_pct"].mean()) / df["literacy_pct"].std()
    df["z_internet"] = (df["internet_users_pct"] - df["internet_users_pct"].mean()) / df["internet_users_pct"].std()
    df["score"] = score_with(df, WEIGHTS["base"])

    ranked = df.sort_values(by="score", ascending=False)
    top10 = ranked.head(10)
    cols = ["district_id", "state", "district", "z_growth", "z_literacy", "z_internet", "score"]
    top10[cols].to_csv("outputs/part_c_top10.csv", index=False, float_format="%.4f")

    # C.2 sensitivity
    base_ids = set(top10["district_id"])
    overlaps = {}
    stable = set(base_ids)
    for name in ("growth", "literacy", "digital"):
        alt = df.copy()
        alt["alt_score"] = score_with(alt, WEIGHTS[name])
        alt_ids = set(alt.sort_values(by="alt_score", ascending=False).head(10)["district_id"])
        overlaps[name] = int(len(base_ids & alt_ids))
        stable &= alt_ids
    stable_ids = sorted(int(i) for i in stable)

    res = [
        ("rank_1_district_id", int(ranked.iloc[0]["district_id"])),
        ("rank_1_score", float(ranked.iloc[0]["score"])),
        ("rank_2_district_id", int(ranked.iloc[1]["district_id"])),
        ("rank_2_score", float(ranked.iloc[1]["score"])),
        ("rank_3_district_id", int(ranked.iloc[2]["district_id"])),
        ("rank_3_score", float(ranked.iloc[2]["score"])),
        ("rank_10_district_id", int(ranked.iloc[9]["district_id"])),
        ("rank_10_score", float(ranked.iloc[9]["score"])),
        ("rank_11_score", float(ranked.iloc[10]["score"])),
        ("overlap_with_base_growth", overlaps["growth"]),
        ("overlap_with_base_literacy", overlaps["literacy"]),
        ("overlap_with_base_digital", overlaps["digital"]),
        ("stable_in_all_four_count", int(len(stable_ids))),
        ("stable_in_all_four_ids", "; ".join(str(i) for i in stable_ids) if stable_ids else "none"),
        ("top10_states_distinct", count_distinct(top10["state"])),
    ]
    with open("outputs/part_c_results.txt", "w") as f:
        for k, v in res:
            f.write(f"{k} = {fmt(v)}\n")
    print(open("outputs/part_c_results.txt").read())
    print(open("outputs/part_c_top10.csv").read())
