# KPI tree: how good is our shortlist?

## The North Star

**Launch attractiveness of the shortlist** is the average score of our ten shortlisted districts. It's the mean of the ten scores in `outputs/part_c_top10.csv`, and right now it's **1.2813**.

Owner: Head of market expansion strategy.

## What moves it

The score of each district is 0.40 × z_growth + 0.30 × z_literacy + 0.30 × z_internet, so the North Star depends on how our ten districts do on those three things.

| Metric | Where it comes from | Value | How it moves the North Star | Owner |
|---|---|---|---|---|
| Average growth z-score | mean of `z_growth` over the ten rows of `part_c_top10.csv` | 1.5227 | Growth has the biggest weight (0.40), so fast-growing districts lift the score the most. | Market research analyst |
| Average literacy z-score | mean of `z_literacy` over the ten rows | 1.2624 | More literate districts add to the score through a 0.30 weight. | Consumer insights lead |
| Average internet z-score | mean of `z_internet` over the ten rows | 0.9782 | Higher internet use adds to the score through a 0.30 weight. | Digital channel manager |

**Quick check that it adds up:**
0.40 × 1.5227 + 0.30 × 1.2624 + 0.30 × 0.9782 = 0.6091 + 0.3787 + 0.2935 = 1.2813, which is exactly the North Star.

**Why can't we just raise the pool averages?** Because z-scores are centred on the pool means (`tier2_mean_growth_pct` = 11.3003, `tier2_mean_literacy_pct` = 75.5271, `tier2_mean_internet_pct` = 27.3951). If those averages went up, the zero point would move up with them, so only how a district compares with the pool moves its score.

## What we must not break (guardrails)

While we push the North Star up, these need to stay healthy:

| Guardrail | Value right now | How chasing the North Star could hurt it | Owner |
|---|---|---|---|
| Average income, `tier2_mean_income_inr` | INR 85338.1682 | Income isn't in the score (it's 0.8077 correlated with internet use), so we could end up picking districts where people simply can't afford the product. | Costing and finance analyst |
| Share of internet values we had to fill in: `blank_internet / economy_rows` | 14 / 246 = 0.0569 (about 5.7%) | Filled-in values are just the average, so a district's internet score might come from a guess instead of a real measurement. | owner of Data quality |
| Districts lost in the join: `economy_only_rows` | 10 | If we keep cutting unmatched districts to get cleaner data, we may throw away places that would have scored well. | Data engineering lead |
| Districts lost to the zero-population rule: `inner_merge_rows − rows_after_dropping_zero_population` | 236 − 234 = 2 | Dropping districts with a 2021 population of 0 removes them from the race, even though they might be good markets. | Owner of Data quality |

## What kind of tree
It's a descriptive tree, because it explains how the score of the ten chosen districts came out of data we already have. 
Part C goes a step further and becomes prescriptive: it recommends which ten districts to launch in and tests which of them hold up when the weights change (6 stable, 4 borderline).
