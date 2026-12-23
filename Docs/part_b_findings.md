# Part B findings

## (a) Which states come out on top?

Tamil Nadu is top for both growth (15.7766%) and literacy (81.8444%). Kerala is top for internet use (46.9667%). So no single state wins everything. Kerala is only 0.2000 points behind Tamil Nadu on literacy (81.8444 − 81.6444), but it's only sixth on growth (10.8830%). Tamil Nadu's internet use (33.1392%) is far below Kerala's, a gap of 13.8275 points (46.9667 − 33.1392). Each state only has 8 or 9 districts, so for me these state averages as a rough guide.

## (b) Which indicators overlap, and what I did about it

Only one pair crosses the 0.70 warning line: `internet_users_pct & per_capita_income_INR`, at 0.8077 (`pairs_above_0_70_count` = 1). If I square it, 0.8077 × 0.8077 = 0.6524, so roughly 65% of the movement in one is shared with the other.

So I gave income **no weight**. I kept internet use because leadership named it as a criterion, and I'm tracking income as a guardrail instead. If I weighted both, I'd be counting digital maturity and purchasing power twice, and the score would lean toward districts that are strong on that one thing.

## (c) Which indicators are nearly independent?

Growth barely moves with anything else: 0.1664 with literacy, −0.0237 with internet use and 0.0356 with income. Literacy and internet use are somewhat related (0.4018), but that's well under 0.70. Since these three mostly measure different things, each one adds new information, which is why they work as separate criteria.

## (d) A lurking variable

A high-literacy district might also have high internet use because of something else, like overall local economic development or better schools and mobile networks, rather than literacy causing internet use. The data only shows they move together, so the cause is unknown.

## (e) Limitation of district averages

A district average blends together city and village people, rich and poor households, and people who would and wouldn't buy the product. The shoppers the brand would really reach could be a small, urban, higher-income slice, so the average might look better or worse than the real target group.
