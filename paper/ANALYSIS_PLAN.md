# Analysis plan

Written on 26 December 2026, after the sources were checked for coverage and before any model was run on the rebuilt data. The older version of this project had already shown that suicide fell while GDP rose, so the direction of the first result was not a surprise.

## Question

When a country's income grows, do mental health and social ties get better or worse in that same country?

## Outcomes

Main outcomes:

1. Suicide rate, age standardised (WHO estimates, 2000 to 2023). Modelled as a logarithm, so results read as percent change; the plain rate is a check.
2. Life satisfaction, 0 to 10 (World Happiness Report).
3. Social support: share of people with someone to count on (World Happiness Report).
4. Trust: share who say most people can be trusted (World and European Values Surveys).

Secondary outcomes: negative feelings, one-person households, marriage rate, divorce rate, fertility.

## Main exposure

Log GDP per person in constant international dollars. One unit is reported as the effect of a doubling of income.

## Tests

1. **Between countries.** Country averages, with robust errors.
2. **Within countries.** Country and year fixed effects, errors grouped by country. This is the main test.
3. **Long change.** Each country's change from its first three to its last three observations, at least eight years apart, one row per country. This tests lasting growth and not business cycles.
4. **Strain.** Add household debt, house price to income, inequality and unemployment, one at a time and then together. The question is whether growth that comes with more strain has a worse result.
5. **Trend by income level.** Does the within-country link differ between rich and poor countries?

## Checks

- Registered suicide deaths in place of WHO estimates, because the estimates are partly modelled.
- Leave out one country at a time.
- Maddison GDP in place of World Bank GDP.
- Years before 2020 only.
- Country groups set from the starting years only (public support and social support), then compared on what changed later. No group is judged on a number that defined it.
- Correction for testing many outcomes (Benjamini and Hochberg).

## Rules

- No filled-in or simulated values. A missing value stays missing.
- Totals such as World or European Union are never counted as countries.
- Every result states the number of countries and country-years.
- Null results are reported.
- The data can show association only. The paper will not claim cause.
