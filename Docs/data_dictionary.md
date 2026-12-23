# Data dictionary

There are two raw files: `demographics_raw.csv` (8 columns) and `digital_economy_raw.csv` (4 columns). below is what each column means and what could go wrong with it. The counts come from `outputs/part_a_results.txt`.

| Table | Column | What it means | Unit or allowed values | Owning team | What could go wrong |
|---|---|---|---|---|---|
| demographics | `district_id` | The district's ID number, used to join the two tables | Whole number, starting at 1001 | Data engineering | Some districts don't match across tables: 10 have indicators but no demographic record (`economy_only_rows` = 10), so we can't score them. |
| demographics | `state` | Which state the district is in | Text; 12 real states | Market research | Spelled all sorts of ways ("U.P.", "tamil nadu", "uttar pradesh "): 19 distinct spellings before cleaning, 12 after. |
| demographics | `district` | The district's name | Text | Market research | Names only make sense together with the state, so grouping or joining on the name alone could mix up different districts. |
| demographics | `city_tier` | Whether the district is Tier-1, Tier-2 or Tier-3 | `Tier-1`, `Tier-2`, `Tier-3` | Strategy | It's a label we were given, not one we worked out, so someone could argue a district is in the wrong tier. We only score the 107 Tier-2 rows left after cleaning. |
| demographics | `population_2011` | Population at the first census | People (whole number) | Market research | It's the bottom half of the growth formula, so any mistake here changes `growth_pct` for that district. |
| demographics | `population_2021` | Simulated 2021 population estimate | People (whole number); 0 means "not recorded" | Market research | 2 districts have a 0 here. A zero isn't a real population, so we dropped them because growth can't be worked out. |
| demographics | `literacy_pct` | Share of people who can read and write | Percent, 0 to 100 | Consumer insights | 3 values are above 100, which is impossible (probably a stray typed digit). We swapped them for the median of the valid values, 75.4000. |
| demographics | `urban_pct` | Share of people living in urban areas | Percent, 0 to 100 | Market research | We don't use it in the score, so we never checked it beyond its range. If someone adds it later, it needs a proper check first. |
| digital economy | `district_id` | The district's ID number, used to join the two tables | Whole number | Data engineering | Same issue as above: the same 10 unmatched districts (`economy_only_rows` = 10). |
| digital economy | `per_capita_income_inr` | Average income per person per year | INR per year (whole number) | Pricing and finance | It moves almost in step with internet use (correlation 0.8077), so weighting both would count the same thing twice. |
| digital economy | `internet_users_pct` | Share of people who use the internet | Percent, 0 to 100 | Digital channel | 14 cells were blank (14 / 246 = about 5.7%). We filled them with the average of the real values, 27.9530. |
| digital economy | `smartphone_users_pct` | Share of people who use a smartphone | Percent, 0 to 100 | Digital channel | 11 cells were blank. We filled them with the average of the real values, 25.1102. It isn't used in the score. |
