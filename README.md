# India Tier-2 Opportunity Map

Decision Pack scoring Tier-2 districts for a consumer-brand launch shortlist (BITSoM, Business Analytics with Gen & Agentic AI). All data is synthetic, produced by `generate_data.py`.

## How to run (from the repository root)

```
pip install -r requirements.txt
python3 generate_data.py
python3 code/part_a.py
python3 code/part_b.py
python3 code/part_c.py
```

## Fingerprint

```
demographics_raw.csv rows = 248
digital_economy_raw.csv rows = 246
sum of population_2011 = 375457282
sum of per_capita_income_inr = 20888529
```

## Part A: cleaning rules and why

1. **Duplicates:** exact duplicate demographic rows are dropped (first kept) because a district counted twice would double its weight in every average; a duplicate adds no information, unlike a blank, which is a missing value in a real record.
2. **Defect counts:** defects are counted after deduplication and before any replacement, so the counts describe the data that will actually be repaired.
3. **State names:** spellings are standardised with a strip, lower-case and a synonym map, because "U.P." and "uttar pradesh " are the same state and would otherwise split one state into several groups.
4. **Impossible literacy:** values above 100 are replaced with the median of the valid values, which resists outliers. That median was computed on the de-duplicated table before anything was replaced.
5. **Blank digital indicators:** blanks are filled with the mean of the observed values rather than dropped, which keeps the district in the pool. The means were computed on the whole digital-economy table as read, before the join and before filling.
6. **Join:** an inner join keeps only districts present in both tables, since a score needs both demographic and digital indicators. Unmatched economy rows are counted as `economy_only_rows`.
7. **Zero population:** districts with a 2021 population of 0 are dropped because a growth rate cannot be computed from a value that really means "not recorded".
8. **Growth:** `growth_pct = (population_2021 - population_2011) / population_2011 * 100`, the standard percentage change over the census interval.
9. **Tier-2 pool:** the brief concerns Tier-2 launches, so all later analysis uses `city_tier == "Tier-2"`.

## AI help

An AI assistant (Claude) drafted the scripts in `code/` and the first versions of the documents in `docs/`. I ran every script myself in Google Colab, checked the outputs against the brief's arithmetic, and can explain the scripts.
