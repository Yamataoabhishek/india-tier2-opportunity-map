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

##**Part A: Cleaning rules and why**
1. **Duplicates**: I removed exact duplicate demographic rows and kept the first copy. If the same district appeared twice, it could affect the averages more than it should. A duplicate does not add new information, while a blank may represent missing information in a real record.
2. **Defect counts**: I counted the data issues after removing duplicates but before fixing anything. This way, the counts show what needed to be corrected in the data.
3. **State names**: I cleaned up state names by removing extra spaces, using lowercase, and matching common shortened names to the full name. For example, “U.P.” and “uttar pradesh ” refer to the same state, so standardising them keeps them together.
4. **Impossible literacy values**: I replaced literacy values above 100 with the median of the valid values. The median is less affected by unusually high or low values. I calculated it after removing duplicates and before replacing any values.
5. **Blank digital indicators**: I filled blank digital indicator values with the mean of the available values instead of removing those districts. I calculated each mean from the original digital economy table, before joining the tables or filling blanks.
6. **Joining the tables**: I used an inner join to keep districts that appear in both tables, since the score needs both demographic and digital information. I counted economy rows without a matching demographic record as economy_only_rows.
7. **Zero population**: I removed districts with a 2021 population of zero because a population growth rate cannot be calculated reliably using a zero starting value. In this dataset, zero may mean the population was not recorded.
8. **Growth**: I calculated population growth using the standard percentage-change formula:
   growth_pct = (population_2021 - population_2011) / population_2011 * 100
9. **Tier-2 pool**: Since the brief is about Tier-2 launches, I used only records where city_tier == "Tier-2" for the later analysis.

## AI help

An AI assistant (Claude) drafted the scripts in `code/` and the first versions of the documents in `docs/`. I ran every script myself in Google Colab,then checked the outputs against the brief's arithmetic, and I can explain the scripts.
