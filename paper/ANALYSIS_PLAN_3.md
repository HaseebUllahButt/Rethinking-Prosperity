# Analysis plan 3: the same people, one year later

This plan was committed and pushed to GitHub before any link between a change in people's lives and a change in their distress was calculated. Before writing it we had looked at the codebook, the sampling report, the number of people in each country, the number whose money or job situation changed, and the overall count of answers to one distress question. We had not compared any answer with any other. We already knew the results of plans 1 and 2.

## Why

Country averages cannot show what happens to a person. Earlier work with these data has shown who reports more depression and anxiety. We ask a different question.

1. When the same person's money, job or support changes, does their distress change?
2. Is that link stronger in poorer countries?

## Data

The Global Flourishing Study, waves 1 and 2, non-sensitive global file (https://doi.org/10.17605/OSF.IO/C8HBK), collected by Gallup from 2022 to 2024. It has 207,919 adults in 22 countries and Hong Kong, and 128,868 of them answered both waves. We use only people who answered both. Income per person is the World Bank figure for 2023 in our own table.

## Measures

- **Distress (main outcome):** the four-question PHQ-4, from 0 to 12. It asks how often in the last two weeks a person felt little interest, felt down, felt anxious, or could not stop worrying. All four answers are needed in both waves.
- **Money difficulty:** finding it difficult or very difficult to live on present income, against living comfortably or getting by.
- **Job:** employed or self-employed, against unemployed and looking for a job.
- **Support:** how often a person can count on people for help, from 0 to 10.

"Don't know", refused and skipped answers are missing. Nothing is filled in.

## Main tests

The outcome is each person's distress in wave 2 minus wave 1. This removes everything about a person that does not change.

| Test | Group | Compared with |
|---|---|---|
| 1 | Moved into money difficulty | Never in difficulty |
| 2 | Moved out of money difficulty | In difficulty both times |
| 3 | Lost a job | Employed both times |
| 4 | Found a job | Unemployed both times |
| 5 | Support, for a fall of 3 points | Linear in the change |

Each test is run in each country alone, with the study's longitudinal weights, age group, gender and education held fixed, and errors grouped by sampling unit. A country enters a test only with at least 30 people in the changed group and 30 in the comparison group. Country results are joined with a random-effects model (DerSimonian and Laird, with the Hartung and Knapp range), so each country counts as one case drawn from many. The five tests are corrected together with Benjamini and Hochberg.

## Poorer against richer countries

For each test, a random-effects regression of the country results on the logarithm of income per person. The five are corrected together. With at most 23 countries this test can only find large differences, and we will say so if it finds none.

## Checks

For all five tests:

1. Starting distress held fixed.
2. All changes in one model, with changes in health problems and marital status.
3. Only countries with some probability sampling (without China, Hong Kong, Japan and Sweden).
4. No weights.
5. Weights that also correct for who dropped out, using starting distress, money, job, support, age, gender and education.
6. Leave out one country at a time.
7. Depression and anxiety questions apart, and the share with a score of 6 or more.

One more check for money: the household income bracket went down or up, against the same bracket. This does not depend on how people feel about their income. Argentina, Türkiye and Egypt are left out because their brackets changed between waves.

**Other direction:** among people not in money difficulty in wave 1, does starting distress go with moving into difficulty? If it does, the link can run both ways, and we will say so.

## How we will read the results

- **Clear link:** corrected q below 0.05, and the range leaves out zero with the same sign in checks 1, 2 and 3.
- We give the size next to the typical spread of distress between people (one standard deviation in wave 1), so readers can judge if it matters.
- Null results are reported. Any test not listed here will be marked as added later.
- One year and two interviews cannot explain a rise over fifteen years, and they do not prove cause.

## Changes after the plan

The plan above is unchanged. These points were added after the first run and an independent check:

1. Details the plan did not state: weights that correct for dropout are capped at the 99th percentile in each country. Marital status is used as living with a partner or not. "Support" is linear, so it uses rises as well as falls.
2. "Some probability sampling" includes eight countries that mix probability samples with web panels.
3. Tests added, in `results/people_added_later.csv`: without Germany, Spain and the United Kingdom, where Gallup reports a problem with some late answers; job loss only in countries with at least 100 people in each group; income brackets among people whose money rating did not change; trust in people as the outcome; distress before the change; and how well answers repeat between rounds.
4. Answers repeat less well in poorer countries. The comparison of poorer and richer countries in this plan is therefore not reliable, and the paper says so.

The rule for a clear link gave the same result before and after these additions.
