# Grounding pack

## 1. Grounding data (treat as true)

| # | Fact | Value | Source file |
|---|---|---|---|
| 1 | Raw demographic rows, and duplicate rows removed | 248 rows, 12 duplicates, 236 after dedupe | `outputs/part_a_results.txt` |
| 2 | Distinct state spellings before cleaning, and after | 19 before, 12 after | `outputs/part_a_results.txt` |
| 3 | Impossible literacy values (above 100), replaced with the median of valid values | 3 values, median 75.4000 | `outputs/part_a_results.txt` |
| 4 | Blank internet values, filled with the observed mean | 14 of 246 rows, mean 27.9530 | `outputs/part_a_results.txt` |
| 5 | Districts lost to the join, and to the zero-population rule | 10 economy-only rows; 2 dropped for zero 2021 population (236 to 234) | `outputs/part_a_results.txt` |
| 6 | Size of the Tier-2 pool | 107 districts across 12 states | `outputs/part_a_results.txt`, `outputs/part_b_results.txt` |
| 7 | Tier-2 pool means | growth 11.3003%, literacy 75.5271%, internet 27.3951%, income INR 85338.1682 | `outputs/part_a_results.txt` |
| 8 | Only correlation above 0.70 | internet use and per-capita income, 0.8077, so income gets no weight | `outputs/part_b_results.txt` |
| 9 | Top states | growth: Tamil Nadu 15.7766%; literacy: Tamil Nadu 81.8444%; internet: Kerala 46.9667% | `outputs/part_b_results.txt` |
| 10 | Base score formula | 0.40 x z_growth + 0.30 x z_literacy + 0.30 x z_internet | `outputs/part_c_results.txt` and the Part C brief |
| 11 | Shortlist (district_id, name, state, score) | 1225 Jainagar, West Bengal, 1.9207; 1130 Jaigarh, Tamil Nadu, 1.5845; 1150 Surnagar, Kerala, 1.5521; 1146 Shivgarh, Kerala, 1.3984; 1123 Devora, Tamil Nadu, 1.2279; 1148 Devganj, Kerala, 1.1946; 1210 Bhaur, Odisha, 1.0724; 1125 Lakpally, Tamil Nadu, 1.0523; 1142 Laknagar, Kerala, 0.9229; 1167 Ramwada, Punjab, 0.8868 | `outputs/part_c_top10.csv` |
| 12 | Overlap of the base top ten with each alternative weighting | growth 9, literacy 9, digital 7 (out of 10) | `outputs/part_c_results.txt` |
| 13 | Stable districts (top ten under all four weightings) | 6: 1123, 1130, 1146, 1148, 1150, 1225 | `outputs/part_c_results.txt` |
| 14 | Score of the 10th and 11th district | 0.8868 and 0.7915 (gap 0.0953) | `outputs/part_c_results.txt` |
| 15 | States covered by the shortlist | 5 (Kerala 4 districts, Tamil Nadu 3, West Bengal 1, Odisha 1, Punjab 1) | `outputs/part_c_results.txt`, `outputs/part_c_top10.csv` |

## 2. Decision guidelines

1. **Read the ranking with the stability check.** A district is "stable" only if it is in the top ten under the base weights and all three alternatives. The other four are "borderline" and need a closer look or a small pilot first.
2. **A small score gap isn't a real difference.** The gap between the 10th and 11th district is only 0.0953, so the cut-off is soft and shouldn't be defended as exact.
3. **Never double count indicators.** If two indicators correlate above 0.70 in absolute value, only one gets a weight. Income is a guardrail, not a scoring criterion.
4. **Never recommend on one number alone.** Look at the score, the three z-scores and the stability together.
5. **Weights are a judgement, not a finding.** Always say that different reasonable weights can change the list.
6. **Correlation is not causation.** Say "cause unknown" when the data can't show a cause.
