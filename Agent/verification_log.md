# Verification log

## Claims checked (guided reply)

| # | Claim from the guided reply | File and value I checked it against | Verdict |
|---|---|---|---|
| 1 | Six of the ten districts hold their place under all four weightings | `outputs/part_c_results.txt`: `stable_in_all_four_count = 6` | supported |
| 2 | The table of ten districts, with scores from 1.9207 down to 0.8868 | `outputs/part_c_top10.csv`: all ten district_ids, names, states and scores match, in the same order | supported |
| 3 | Stable = 1225, 1130, 1150, 1146, 1123, 1148 | `outputs/part_c_results.txt`: `stable_in_all_four_ids = 1123; 1130; 1146; 1148; 1150; 1225` | supported |
| 4 | The 10th score is 0.8868, the 11th is 0.7915, a gap of 0.0953 | `part_c_results.txt`: `rank_10_score`, `rank_11_score`; 0.8868 − 0.7915 = 0.0953 | supported |
| 5 | Income correlates 0.8077 with internet use, so counting both would double count | `outputs/part_b_results.txt`: `corr_internet_income = 0.8077` | supported |
| 6 | Base weights are 40% growth, 30% literacy, 30% internet | Part C brief and `code/part_c.py` (`WEIGHTS["base"]`) | supported |
| 7 | "Per-district z-scores aren't in my data" | The z-scores exist in `outputs/part_c_top10.csv`, but I left them out of the grounding pack | supported for the pack, but it exposes a gap in my pack |

## Defects found

1. **Baseline: wrong definition of "safe".** It would call a district safe if it stays in the top ten under "nearly every scheme" and would use random weight draws. My project uses the three fixed alternative weight sets and requires the top ten under all four weightings. Its answer would not match my numbers, and it also had no way to know the data was about India.
2. **Baseline: no answer at all.** It refused to name districts because it had no data. That is honest (it invented nothing), but it gives leadership nothing to use.
3. **Guided: gap in my grounding pack.** The reply couldn't explain how each district earns its score because I left the z-scores out of the pack, even though guideline 4 tells it to read the score and the three z-scores together. That is my mistake, not the assistant's.
4. **Guided: no breakdown of why the borderline districts are borderline.** It can't say which alternative weighting removes which district, because my code never printed that and the pack doesn't have it.

I found no wrong or invented number in the guided reply. What I tested: every score, district_id, name and state against `part_c_top10.csv`,
the stable list and count against `part_c_results.txt`, the gap by subtraction, and the correlation against `part_b_results.txt`. 
I also checked that it made no cause claim.

## Baseline vs guided

The grounding pack changed the answer from "I need data" to a concrete shortlist with the right scores, 
the stable/borderline split, and the right caveats (soft cut-off, weights as judgement, income not scored). 
It also made the assistant use my definition of stable (top ten under all four weightings) and say "cause unknown". 
It did not make the assistant able to explain things I left out of the pack, such as z-scores or which weighting drops which district, and it still needs a person to verify the numbers and make the call.
