# Chart specification

I'm not drawing these, only describing them. Together they cover the decision: which ten, how the indicators relate, and where the districts sit.

## Chart 1: Shortlist scores

- **Question:** Which ten districts score highest, and which are stable?
- **Type and rule:** Horizontal bar chart. The rule is comparison (comparing one number across categories).
- **Axes:** Y axis is the district (name and id); X axis is the launch score (no unit, it's a weighted z-score).
- **Baseline:** Zero. Bars encode length, so cutting the axis would exaggerate small differences (lie factor above 1).
- **Colour:** Hue shows the category: one colour for the 6 stable districts and another for the 4 borderline ones, from a colour-blind-friendly palette (for example blue and orange). No rainbow.

| district_id | District | State | Score | Status |
|---|---|---|---|---|
| 1225 | Jainagar | West Bengal | 1.9207 | stable |
| 1130 | Jaigarh | Tamil Nadu | 1.5845 | stable |
| 1150 | Surnagar | Kerala | 1.5521 | stable |
| 1146 | Shivgarh | Kerala | 1.3984 | stable |
| 1123 | Devora | Tamil Nadu | 1.2279 | stable |
| 1148 | Devganj | Kerala | 1.1946 | stable |
| 1210 | Bhaur | Odisha | 1.0724 | borderline |
| 1125 | Lakpally | Tamil Nadu | 1.0523 | borderline |
| 1142 | Laknagar | Kerala | 0.9229 | borderline |
| 1167 | Ramwada | Punjab | 0.8868 | borderline |

## Chart 2: Do the indicators overlap?

- **Question:** Which indicators measure nearly the same thing?
- **Type and rule:** Heatmap of the correlation matrix. The rule is relationship (how two variables move together).
- **Axes:** Both axes list the four indicators (growth, literacy, internet use, income); each cell shows a correlation (no unit, from -1 to 1).
- **Baseline:** No zero-based bar here, but the colour scale is fixed from -1 to 1 with 0 in the middle, so a weak correlation never looks strong (keeps the lie factor near 1).
- **Colour:** Saturation shows the size of the correlation (stronger colour, stronger relationship). I'd use a colour-blind-friendly diverging scale (blue for negative, orange for positive) with a visible label on any cell above 0.70.

| indicator | growth_pct | literacy_pct | internet_users_pct | per_capita_income_INR |
|---|---|---|---|---|
| growth_pct | 1.0000 | 0.1664 | -0.0237 | 0.0356 |
| literacy_pct | 0.1664 | 1.0000 | 0.4018 | 0.3111 |
| internet_users_pct | -0.0237 | 0.4018 | 1.0000 | 0.8077 |
| per_capita_income_INR | 0.0356 | 0.3111 | 0.8077 | 1.0000 |

## Chart 3: State view of the Tier-2 pool

- **Question:** Which states have the highest mean growth, and is one state dominating?
- **Type and rule:** Vertical bar chart sorted high to low. The rule is comparison (one number across categories).
- **Axes:** X axis is the state; Y axis is mean growth in percent.
- **Baseline:** Zero, because bar length carries the value and a cut axis would make Tamil Nadu look far ahead of the rest.
- **Colour:** One single hue for all bars, with saturation showing mean literacy (darker means higher). A colour-blind-friendly sequential scale, no rainbow.

| state | districts | mean_growth_pct | mean_literacy_pct | mean_internet_pct |
|---|---|---|---|---|
| Tamil Nadu | 9 | 15.7766 | 81.8444 | 33.1392 |
| Odisha | 9 | 13.3074 | 76.6111 | 21.3281 |
| West Bengal | 9 | 12.2599 | 76.3333 | 29.6111 |
| Madhya Pradesh | 8 | 11.7846 | 73.1000 | 20.8625 |
| Rajasthan | 9 | 11.0295 | 70.6889 | 18.9556 |
| Kerala | 9 | 10.8830 | 81.6444 | 46.9667 |
| Punjab | 9 | 10.7597 | 73.3111 | 32.7562 |
| Gujarat | 9 | 10.4663 | 73.8333 | 30.2111 |
| Uttar Pradesh | 9 | 9.9677 | 76.0778 | 23.3111 |
| Karnataka | 9 | 9.9246 | 74.8778 | 26.2778 |
| Maharashtra | 9 | 9.7517 | 73.5667 | 29.1066 |
| Bihar | 9 | 9.7468 | 74.1667 | 15.4889 |

## How they sit on one dashboard

I'd use a tiled layout, so nothing overlaps and each chart gets its own fixed space: the state chart (3) on the left, the shortlist bars (1) on the right, 
and the correlation heatmap (2) underneath as a small reference panel. 
The state chart acts as the filter for the others: clicking a state highlights its districts in the shortlist chart. 
The reader also gets a stable/borderline filter, so they can look at only the six safe districts or only the four that need a closer look.
