# Part C findings

## (a) The shortlist

| Rank | district_id | District | State | Score |
|---|---|---|---|---|
| 1 | 1225 | Jainagar | West Bengal | 1.9207 |
| 2 | 1130 | Jaigarh | Tamil Nadu | 1.5845 |
| 3 | 1150 | Surnagar | Kerala | 1.5521 |
| 4 | 1146 | Shivgarh | Kerala | 1.3984 |
| 5 | 1123 | Devora | Tamil Nadu | 1.2279 |
| 6 | 1148 | Devganj | Kerala | 1.1946 |
| 7 | 1210 | Bhaur | Odisha | 1.0724 |
| 8 | 1125 | Lakpally | Tamil Nadu | 1.0523 |
| 9 | 1142 | Laknagar | Kerala | 0.9229 |
| 10 | 1167 | Ramwada | Punjab | 0.8868 |

Score = 0.40 × z_growth + 0.30 × z_literacy + 0.30 × z_internet. Income isn't scored because of the overlapping with internet use (explained in Part B).

## (b) Stable vs borderline

Six districts stay in the top ten under the base weights and all three alternative weight sets (`stable_in_all_four_count` = 6): 1123, 1130, 1146, 1148, 1150 and 1225. They're also the top six ranks, so for me these are the first launch candidates.

The other four (1210, 1125, 1142, 1167) are borderline, because each one fell out of the top ten under at least one alternative weighting. I'd use them differently: a smaller pilot, or a local check first, before putting real money in.

The `digital` weighting shakes the list up the most (overlap 7 out of 10, versus 9 for `growth` and 9 for `literacy`). Three of the four borderline districts are around or below average on internet use (1210: −0.8608, 1167: −0.3687, 1125: 0.0490), so they lean mostly on growth and literacy.

## (c) The cut-off

The tenth score is 0.8868 and the eleventh is 0.7915, a gap of 0.0953. That's smaller than the gap between rank 1 and rank 2 (1.9207 − 1.5845 = 0.3362). So the cut-off at ten is pretty soft, since district 11 is almost as good as district 10 and a small change in the inputs could swap them.

## (d) How spread out is it?

The shortlist covers 5 states (`top10_states_distinct` = 5). Kerala has 4 districts, Tamil Nadu has 3, and West Bengal, Odisha and Punjab have 1 each. The business risk is concentration: 7 of the 10 districts (4 + 3) are in just two states, so one state-level problem, like a regulation change or a strong local competitor, could hit most of the list. The three single-district states would also need their own logistics and marketing for just one district.

## (e) Caveats

- **The weights are a judgement, not a finding.** I picked 0.40, 0.30, 0.30 myself. The alternative weights give different lists, which is why only 6 districts are stable.
- **Correlation isn't causation.** Growth, literacy and internet use go together with a good-looking market in my scoring, but the data doesn't show any of them causes sales. The cause is unknown.
- **Data limits.** These are district averages, from one census interval, and the values are simulated. So the ranking shows relative position in this dataset and isn't a forecast.
