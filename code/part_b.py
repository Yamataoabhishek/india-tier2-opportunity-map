import sys
sys.path.insert(0, ".")

import pandas as pd
from helpers import fmt
from part_a import build_clean_data

INDICATORS = ["growth_pct", "literacy_pct", "internet_users_pct", "per_capita_income_INR"]

if __name__ == "__main__":
    _, tier2, _ = build_clean_data()

    # B.1 state table
    g = tier2.groupby("state")
    table = pd.DataFrame({
        "districts": g["district_id"].count(),
        "mean_growth_pct": g["growth_pct"].mean(),
        "mean_literacy_pct": g["literacy_pct"].mean(),
        "mean_internet_pct": g["internet_users_pct"].mean(),
    })
    table = table.sort_values(by="mean_growth_pct", ascending=False)
    table.to_csv("outputs/part_b_state_table.csv", index_label="state", float_format="%.4f")

    by_lit = table.sort_values(by="mean_literacy_pct", ascending=False)
    by_net = table.sort_values(by="mean_internet_pct", ascending=False)

    # B.2 correlation
    corr = tier2[INDICATORS].corr()
    corr.to_csv("outputs/part_b_correlation.csv", index_label="indicator", float_format="%.4f")

    pairs = []
    for i in range(len(INDICATORS)):
        for j in range(i + 1, len(INDICATORS)):
            if abs(corr.iloc[i, j]) > 0.70:
                pairs.append(f"{INDICATORS[i]} & {INDICATORS[j]}")

    res = [
        ("state_count_tier2", int(len(table))),
        ("top_state_by_growth", table.index[0]),
        ("top_state_growth_pct", float(table.iloc[0]["mean_growth_pct"])),
        ("top_state_by_literacy", by_lit.index[0]),
        ("top_state_literacy_pct", float(by_lit.iloc[0]["mean_literacy_pct"])),
        ("top_state_by_internet", by_net.index[0]),
        ("top_state_internet_pct", float(by_net.iloc[0]["mean_internet_pct"])),
        ("corr_growth_literacy", float(corr.loc["growth_pct", "literacy_pct"])),
        ("corr_growth_internet", float(corr.loc["growth_pct", "internet_users_pct"])),
        ("corr_literacy_internet", float(corr.loc["literacy_pct", "internet_users_pct"])),
        ("corr_internet_income", float(corr.loc["internet_users_pct", "per_capita_income_INR"])),
        ("corr_literacy_income", float(corr.loc["literacy_pct", "per_capita_income_INR"])),
        ("pairs_above_0_70", "; ".join(pairs) if pairs else "none"),
        ("pairs_above_0_70_count", int(len(pairs))),
    ]
    with open("outputs/part_b_results.txt", "w") as f:
        for k, v in res:
            f.write(f"{k} = {fmt(v)}\n")
    print(open("outputs/part_b_results.txt").read())
    print(open("outputs/part_b_state_table.csv").read())
    print(open("outputs/part_b_correlation.csv").read())
