# Analysis plan 2: conflict and food prices

This plan was committed and pushed to GitHub before any test of conflict or food prices was run. The commit time shows this. When we wrote it we already knew the results of the first paper draft, including that negative feelings rose at the same income and that the rise was largest in poor countries. For the two new sources we had looked only at coverage, flags and country names. We had not compared them with any outcome.

## Questions

1. In years with more conflict or faster food price rises, are people in the same country worse off, at the same income?
2. Do conflict and food prices explain the rise in negative feelings at the same income?

## New data

| Measure | Source | Definition |
|---|---|---|
| Conflict | Uppsala Conflict Data Program, organized violence by country and year, version 26.1 | Deaths from state conflict, other armed groups and attacks on civilians (best estimate), per 100,000 people. Used as log(1 + rate). |
| Food price rise | FAO, consumer price indices | 100 × change in the log of the yearly food price index. |

Rules for the data:

- A country that UCDP covers and lists with no deaths counts as zero. A place that UCDP does not list stays missing.
- UCDP counts deaths in Gaza and the West Bank under Israel. Both are left out of every conflict test.
- FAO marks some food prices as imputed. We drop these. A year needs all 12 months with recorded values.
- Nothing is filled in.

## Outcomes

Negative feelings is the main outcome here, because it is the result we want to explain. The others are suicide, life satisfaction, social support and trust.

## Tests

1. **Link.** Country and year effects, income held fixed, errors grouped by country. Conflict and food price rise are added one at a time. The effect is for one standard deviation of the within-country values. Ten tests (five outcomes, two measures) are corrected together with Benjamini and Hochberg.
2. **Both together.** The same model with both measures at once.
3. **Explaining the rise.** Country effects, income and a straight line over time. We compare the slope of the line with and without conflict and food prices, in exactly the same rows. The range for the difference comes from 1,000 bootstrap samples of whole countries (seed 1). We do this for all countries, for low and lower middle income countries, and for Sub-Saharan Africa.

## Checks

For negative feelings and each measure:

- Region by year effects in place of year effects.
- Years before 2020 only.
- Leave out one country at a time.
- UCDP low and high estimates. State conflict deaths only. A simple yes or no for 25 deaths or more, the UCDP threshold.
- Food price rise capped at 50 log points. Food prices relative to all prices.
- Last year's value added to this year's value.
- False test: next year's value, with this year's value held fixed. It should show no link. If it does, the main link may not be real.

We also count how often countries were surveyed in years with and without heavy conflict (more than 10 deaths per 100,000), because missing surveys in wars can hide a link.

## How we will read the results

- **Clear link:** corrected q below 0.05, and the same sign with a range that leaves out zero in the region by year check.
- **Explains part of the rise:** the bootstrap range for the difference leaves out zero. We report the share either way.
- Anything else is reported as not clear. Null results are reported.
- These are country averages and show links. They do not prove cause.
- Any test that is not in this plan will be marked as added later.

## Changes after the plan

The plan above is unchanged. After the first run, an independent check of the code and data led to these changes:

1. Conflict values for Sudan up to 2011 and Serbia up to 2008 were removed. The deaths include South Sudan and Kosovo, but the population figures do not.
2. Trust surveys are published by round, so each one is now matched with the average of the other measures over the years of its round. Before, it was matched with the last year of the round.
3. Four tests were added, in `results/causes_added_later.csv`: the false test for food prices and life satisfaction, the same link without countries that had an extreme price rise, the same link with the price rise capped, and the link between conflict and negative feelings without Syria.
4. Survey coverage is also shown for all countries, not only for those surveyed at least once.

No main conclusion about negative feelings changed. The link between food prices and life satisfaction passed the rule in the plan but failed two of the added tests, so the paper does not treat it as a finding.
