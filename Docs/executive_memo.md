# Memo: Tier-2 launch shortlist

**To:** Leadership team  **From:** Strategy team  **Date:** 23 December 2026

**The problem.** We plan to launch in new Indian cities next year and need ten Tier-2 districts to start with. A weak pick wastes launch money, so we scored all 107 Tier-2 districts on growth, literacy and internet use.

**The challenge.** The raw data was messy. It had 12 duplicate rows, 19 spellings of 12 states, and 14 of 246 internet values blank, which we filled with the average. Statistically, income and internet use move almost together (correlation 0.8077), so weighting both would count the same thing twice. Income got no weight and is tracked as a guardrail. Why they move together is cause unknown.

**The resolution.** We recommend the ten districts in `outputs/part_c_top10.csv`, led by Jainagar (West Bengal, score 1.9207). Six of them are in the top ten under every weighting we tried (1123, 1130, 1146, 1148, 1150, 1225), so we suggest starting there. The other four (1210, 1125, 1142, 1167) are borderline and fit a small pilot. The cut-off is soft: the tenth score is 0.8868 and the eleventh is 0.7915. Seven of the ten are in Kerala and Tamil Nadu, so state-level risk is concentrated.

**The caveat that could change it.** The weights are our judgement. Under the digital-heavy weighting only 7 of the ten stay, so a different view of what matters could swap three districts. The data is simulated district averages, not shopper-level data.

**Next step.** The Head of market expansion strategy will review the six stable districts with regional teams by 29 January 2027.
