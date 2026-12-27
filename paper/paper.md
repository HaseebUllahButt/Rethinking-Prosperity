---
title: "Rethinking prosperity: income growth and rising distress in 154 countries"
author:
  - Haseeb Ullah Butt
  - Huda Noor Ahmad
  - Jameel Anwar
  - Muhammad Ahmad
# The date field prints under the authors in the PDF, Word and LaTeX versions.
date: "School of Electrical Engineering and Computer Science (SEECS), National University of Sciences and Technology (NUST), Islamabad, Pakistan"
abstract: |
  Does a country feel better when it gets richer? We joined open data on income, suicide, life satisfaction, social support, trust and negative feelings for up to 179 countries between 1990 and 2023. We compared each country with itself over time. A doubling of income went with a suicide rate 9% lower (95% CI −16 to −2), life satisfaction 0.86 points higher, social support 7.4 percentage points higher and negative feelings, a secondary outcome, 4.9 points lower. Trust showed no clear link. Yet income grew in 126 of 141 countries, and negative feelings rose in 79 of those. In exploratory tests, negative feelings rose by 4.8 points and social support fell by 3.0 points per ten years at the same income. Without holding income fixed, the change in social support was not clear (−0.9, CI −2.3 to 0.4). The rise in negative feelings was largest in low-income countries and in Sub-Saharan Africa, and was not clear in East Asia or in Europe and Central Asia. Suicide fell over the same period. Growth and distress rose together, but in our models income growth does not explain the rise in distress. In a second set of tests, planned before they were run, conflict and food prices explained about 9% of the rise, with a range that includes zero. In a third set, we followed 128,868 adults in 22 countries and Hong Kong over two survey rounds. People who moved into money difficulty became more distressed, and people who moved out became less distressed, in every place. The change was about a fifth of the usual spread between people, and it can run both ways. These are associations and do not prove cause.
keywords: [economic growth, subjective wellbeing, suicide, social support, negative affect, Easterlin paradox, panel data]
bibliography: references.bib
margin: {x: 2.2cm, y: 2.2cm}
---

# Introduction

Most governments treat income growth as the main sign of progress. Easterlin questioned this in 1974. He found that richer people were happier than poorer people in the same country, but that the United States did not become happier as it grew [@EASTERLIN_1974]. Later work with longer data supported him [@Easterlin_2010]. Other studies disagreed, and found that income and life satisfaction move together across countries and over time [@Stevenson_2008; @Deaton_2008].

Part of the disagreement is about what is measured. Income has a stronger link with how people judge their life than with how they felt yesterday [@Kahneman_2010], although later work found that daily feelings also improve with income for most people [@Killingsworth_2023]. Suicide adds another puzzle. Some happy places have high suicide rates [@Daly_2011], and suicide and drug deaths rose among middle-aged white Americans while the economy grew [@Case_2015]. At the same time, suicide has fallen across most of the world since 1990 [@Davis_Weaver_2025].

Social ties may explain part of this. People with stronger relationships live longer [@Holt_Lunstad_2010] and report higher wellbeing [@Helliwell_2004]. Some authors argue that economic and social progress have come apart, and that social progress needs its own measures [@Lima_de_Miranda_2020]. Daly and Macchia showed that emotional distress rose from 25% to 31% of people between 2009 and 2021 in 113 countries [@Daly_2023].

This leaves an open question. Is rising distress a cost of growth, or does it happen beside growth? A chart of the two lines cannot answer this, because both go up. We separate them by asking two questions of the same data:

1. When a country's income is higher than usual for that country, are its people better or worse off?
2. At the same level of income, how have things changed over time?

We look at five outcomes together: suicide, life satisfaction, social support, trust and negative feelings.

# Data

All data are open. Table 1 lists the sources. Income is GDP per person in constant international dollars. Suicide is the age-standardised rate estimated by the World Health Organization for 2000 to 2023. Life satisfaction, social support and negative feelings come from the Gallup World Poll as published by the World Happiness Report. Social support is the share of people who have someone to count on in times of trouble. Negative feelings are the average share of people who felt worry, sadness and anger during much of the day before. Trust is the share who say that most people can be trusted, from the World and European Values Surveys. It is published by survey round and not by exact year. We therefore match each trust survey with the average income, and the average of the other measures, over the years of its round.

| Measure | Source | Countries | Years |
|:---------------------------------------------|:---------------------------------------------------------|------------------------:|---------------------------:|
| GDP per person | World Bank | 199 | 1990 to 2024 |
| Suicide, estimated | WHO Global Health Observatory | 185 | 2000 to 2023 |
| Suicide, registered deaths | WHO Mortality Database | 112 | 1960 to 2024 |
| Life satisfaction | World Happiness Report | 163 | 2005 to 2023 |
| Social support | World Happiness Report | 162 | 2005 to 2023 |
| Negative feelings | World Happiness Report | 162 | 2005 to 2023 |
| Trust | World and European Values Surveys | 114 | 1984 to 2022 |
| One-person households | UN and national statistics | 148 | 1960 to 2018 |
| Household debt | Bank for International Settlements | 43 | 1960 to 2024 |
| House price to income | OECD | 40 | 1960 to 2024 |
| Income inequality (Gini) | World Bank | 171 | 1963 to 2024 |
| Wealth share of top 10% | World Inequality Database | 209 | 1960 to 2024 |
| Unemployment | World Bank | 182 | 1991 to 2024 |
| Conflict deaths | Uppsala Conflict Data Program | 193 | 1989 to 2024 |
| Food prices | FAO | 187 | 2000 to 2024 |

: Data sources and coverage in the merged table.


Conflict is the number of deaths from organized violence per 100,000 people, from the Uppsala Conflict Data Program [@Davies_2026]. That source counts deaths in Gaza and the West Bank under Israel, so we leave both places out of the conflict tests. We also leave out Sudan up to 2011 and Serbia up to 2008, because the deaths then include South Sudan and Kosovo and our population figures do not. Food prices come from the consumer price indices of the UN Food and Agriculture Organization. It marks some values as imputed, and we drop those.

The unit is one country in one year. We follow four rules. Missing values stay missing. Regional totals are never counted as countries. Forecasts and guesses are not used as records. Each value must fall inside a believable range. The World Bank fills recent gaps in life expectancy, births, ageing and population with United Nations forecasts, and we removed 687 of these. It also estimates unemployment for years without any survey. We kept its unemployment figures only from the first to the last year in which a country has a national survey, which removed 1,048 values. We also removed 13 impossible education figures. Every removed value is listed in the project files.

# Methods

## Main tests

The analysis plan was written after we checked data coverage and before any model was run on this dataset. It was not registered in public, and it was first published together with the results, so readers cannot confirm the order. An earlier version of the project had already shown that suicide fell while GDP rose. The plan names suicide, life satisfaction, social support and trust as main outcomes and negative feelings as a secondary one. The plan has three main tests for each outcome.

**Between countries.** We compare country averages. This is the picture that most charts show.

**Within countries.** We compare each country with itself, after removing whatever changed for all countries in the same year:

$$y_{ct} = \beta \log(\mathrm{GDP}_{ct}) + \alpha_c + \gamma_t + \varepsilon_{ct}$$

Here $\alpha_c$ absorbs everything fixed about a country, such as religion or climate, and $\gamma_t$ absorbs world events. Standard errors are grouped by country. This is our main test. The difference between the first two tests follows the logic of Mundlak [@Mundlak_1978].

**Long change.** We take the average of each country's first three and last three observations, at least eight years apart, and relate the two changes. Each country counts once. A country with fewer than six observations uses fewer at each end, so that the two ends never share a survey. This affects two countries for the Gallup outcomes and most countries for trust.

Effects are reported for a doubling of income, which is $\beta \log 2$. Suicide is modelled as a logarithm, so its results are close to percent changes. The logarithm of zero does not exist, so 17 country-years with no suicides, all in Antigua and Barbuda, Grenada, and St. Vincent and the Grenadines, are left out of that model. We correct for testing several outcomes with the Benjamini and Hochberg method [@Benjamini_1995] and report the corrected value as $q$.

## Strain

We then ask if some kinds of economic strain go with worse outcomes at the same income. We test household debt, house prices relative to income, income inequality, wealth concentration and unemployment. Debt can hold back whole economies [@Mian_2017] and goes with worse mental health in individuals [@Richardson_2013]. Unemployment has been linked to suicide in Europe [@Stuckler_2009]. Each effect is for one typical move inside a country, which is one standard deviation of the within-country values.

## Exploratory tests

The first results suggested a shift over time that was separate from income. We studied it with tests that were not in the plan, so they should be read as leads and not as confirmed findings. We replaced the year effects with a straight line over time and kept income in the model. The slope of that line is the change per ten years at the same income. A world event moves many countries in the same year, so in this test we group the errors by country and also by year [@Cameron_2011]:

$$y_{ct} = \beta \log(\mathrm{GDP}_{ct}) + \delta\, \frac{t}{10} + \alpha_c + \varepsilon_{ct}$$

We also gave each country its own trend line, split income changes into gains and losses, and used a regression to compare countries by their public services and social support at the start of the period. The plan included the simple comparison of these country groups, but not the regression.

## Conflict and food prices

The first results left open why negative feelings rose. We then planned a second set of tests, for conflict and food prices. We published this second plan on GitHub before we ran its tests. Readers can see when it was published, but they cannot confirm when a test was first run. We knew the first results at that time. After an independent check we made some changes, and the plan file lists them.

We first ask if each measure goes with worse outcomes inside a country at the same income, with country and year effects. We use the logarithm of one plus the conflict death rate, and the yearly change in the logarithm of food prices. We call a link clear only if $q$ is below 0.05 and the link also holds when we compare countries only within their region. We then ask how much of the rise in negative feelings the two measures explain. We compare the change per ten years with and without them, in the same rows. The range for the difference comes from 1,000 bootstrap samples of whole countries.

## The same people, two rounds

Country averages cannot show what happens to a person. For a third set of tests we used the Global Flourishing Study [@VanderWeele_2025], which asks the same adults again in 22 countries and Hong Kong. Its first two rounds are open data. They have 207,919 adults, and 128,868 of them answered both rounds, usually about a year apart (2022 to 2024). Earlier work with these data shows who reports more depression and anxiety [@Bradshaw_2026]. We ask if a person's distress changes when their money, job or support changes. We published this third plan on GitHub before we compared any answers.

Distress is the PHQ-4 score, from 0 to 12 [@Kroenke_2009]. It joins four questions on low interest, low mood, anxiety and worry in the last two weeks. The outcome is the second score minus the first, which removes everything about a person that does not change. People are in money difficulty if they find it difficult or very difficult to live on their income. We compare people who moved into difficulty with those never in it, and people who moved out with those who stayed in it. We do the same for losing and finding a job, and we test support as a scale from 0 to 10. Each country is tested alone, with the survey's own weights and with age, gender and education held fixed. We then join the countries with a random-effects model. We call a link clear if $q$ is below 0.05 and it also holds with starting distress held fixed, with all changes in one model, and without the four places that have no probability sample.

# Results

## Richer years are better years

Table 2 and Figure 1 show the main results. Inside countries, a doubling of income went with a suicide rate 9.0% lower (95% CI −16.0 to −1.9; $q$ = 0.017). Life satisfaction was 0.86 points higher (CI 0.49 to 1.22) and social support was 7.4 points higher (CI 4.3 to 10.4). Negative feelings, a secondary outcome, were 4.9 points lower (CI −8.7 to −1.2).

Trust was different. Richer countries have more trust, but a country did not gain trust when its income grew (−3.0 points, CI −7.6 to 1.5). Trust has far fewer surveys, so this range is wide.

![Income effects by outcome. Each dot is the change that goes with a doubling of income. Lines are 95% confidence intervals.](figures/fig1_income_effects.png)

| Outcome | Between | Within | 95% CI | q | Countries | Rows |
|:---------------------------------------------|------------------------:|---------------------:|---------------------------------:|---------------------:|---------------------------:|---------------------:|
| Suicide rate (%) | −9.5 | −9.0 | −16.0 to −1.9 | 0.017 | 179 | 4,265 |
| Life satisfaction (0 to 10) | 0.53 | 0.86 | 0.49 to 1.22 | <0.001 | 154 | 2,297 |
| Social support (points) | 5.5 | 7.4 | 4.3 to 10.4 | <0.001 | 154 | 2,286 |
| Trust (points) | 5.6 | −3.0 | −7.6 to 1.5 | 0.182 | 91 | 367 |
| Negative feelings (points) | −1.3 | −4.9 | −8.7 to −1.2 | 0.023 | 154 | 2,283 |
| One-person households (points) | 4.6 | 1.2 | −0.6 to 3.0 | 0.317 | 121 | 813 |
| Marriages per 1,000 | −0.38 | 1.28 | 0.40 to 2.17 | 0.023 | 46 | 1,374 |
| Divorces per 1,000 | 0.19 | −0.06 | −0.56 to 0.45 | 0.825 | 45 | 1,267 |
| Births per woman | −0.73 | 0.07 | −0.06 to 0.20 | 0.381 | 199 | 6,647 |

: Change in each outcome for a doubling of income. The interval, q value and counts are for the within-country test. The first four outcomes are the main ones.


The long-change test gave similar sizes for suicide, life satisfaction and social support. For suicide it was close to the usual limit after correction ($q$ = 0.055).

The plan also asked if the links differ between rich and poorer countries. They had the same sign in both groups for suicide, life satisfaction, social support and negative feelings. The suicide link was larger in high-income countries (−19.1%, CI −36.8 to −1.3) than in the others (−8.0%, CI −15.3 to −0.6). For negative feelings the two groups gave almost the same link (−6.6 and −6.7 points).

## Growth and distress rose together

These links predict that a growing world should feel better. It mostly did not. Of 126 countries whose income grew, negative feelings rose in 79 (63%) and social support fell in 79 (63%). Life satisfaction fell in 51 (40%). Suicide was the exception. It rose in only 39 of 160 growing countries (24%).

![Income growth and change in negative feelings, one dot per country. Above the line, negative feelings rose.](figures/fig3_countries.png){width=80%}

Figure 2 shows why both statements can be true. The dots slope down, so faster growth goes with a smaller rise, although this slope alone is uncertain (−5.0 points per doubling, CI −11.4 to 1.3). It is also sensitive to the two countries with short series. Without them it is −2.7 (CI −7.6 to 2.2), while the count barely moves: negative feelings rose in 78 of 125 growing countries. Most dots sit above zero. On average negative feelings rose by 3.4 points per ten years.

## The shift at the same income

Figure 3 measures that shift. At the same income, negative feelings rose by 4.8 points per ten years (CI 3.2 to 6.4) and social support fell by 3.0 points (CI −4.5 to −1.4). Without holding income fixed the changes were smaller: 3.5 points for negative feelings and −0.9 for social support (CI −2.3 to 0.4). So social support itself changed little (Figure 4). The fall appears only against the level that income growth would predict. The rise in negative feelings appears before 2020 (5.2 points, CI 3.0 to 7.5), so the pandemic is not the only reason. The fall in social support is less certain before 2020 (−1.9 points, CI −3.9 to 0.2). Both shifts also appear when we keep only countries that were surveyed from 2008 or earlier to 2021 or later. For life satisfaction the change was small and uncertain (−0.11, CI −0.26 to 0.03).

![Change per ten years at the same income. Lines are 95% confidence intervals.](figures/fig4_same_income.png)

The rise was much larger outside high-income countries: 7.6 points per ten years against 1.4. Figure 4 shows the same split without any model. Table 3 shows where the rise is found. It was 16.8 points in low-income countries and 10.2 in Sub-Saharan Africa. It was not clear in East Asia and the Pacific or in Europe and Central Asia. The pattern is the same when we group countries by their income in their first survey year, before the growth we study. From the poorest quarter to the richest, the rise was 12.2, 6.5, 3.8 and 1.4 points. So this is not one shift that every country shares. The groups are small in some rows, and the result for South Asia rests on only 5 countries.

| Group | Countries | Negative feelings | 95% CI | Social support | 95% CI |
|:---------------------------------------|------------------------:|---------------------------:|------------------------------:|---------------------------:|------------------------------:|
| All countries | 154 | 4.8 | 3.2 to 6.4 | −3.0 | −4.5 to −1.4 |
| Low income | 20 | 16.8 | 11.9 to 21.7 | −8.8 | −12.4 to −5.1 |
| Lower middle income | 39 | 6.6 | 4.3 to 8.9 | −4.4 | −7.7 to −1.0 |
| Upper middle income | 44 | 4.1 | 2.3 to 5.9 | −1.4 | −3.7 to 0.9 |
| High income | 51 | 1.4 | 0.3 to 2.4 | −1.4 | −2.6 to −0.3 |
| East Asia & Pacific | 16 | 0.4 | −2.6 to 3.4 | −2.5 | −4.2 to −0.8 |
| Europe & Central Asia | 49 | 1.3 | −0.1 to 2.7 | −0.5 | −2.1 to 1.1 |
| Latin America & Caribbean | 21 | 4.5 | 2.2 to 6.7 | −2.4 | −4.3 to −0.6 |
| Middle East & North Africa | 20 | 4.8 | 1.8 to 7.8 | −3.2 | −6.4 to −0.1 |
| South Asia | 5 | 13.1 | 8.4 to 17.9 | −3.8 | −8.0 to 0.5 |
| Sub-Saharan Africa | 41 | 10.2 | 6.6 to 13.8 | −5.2 | −8.5 to −2.0 |

: Change per ten years at the same income, in percentage points, by today's World Bank income group and by region.


The rise did not depend on any one region. Without Sub-Saharan Africa it was 2.9 points (CI 1.4 to 4.5). When each country counts by its population it was 4.6 (CI 2.4 to 6.8). Unemployment explains little of it. In the same rows, holding unemployment fixed moved the rise from 3.8 to 3.3 points.

![Negative feelings and social support in the same countries every year. Bands are 95% confidence intervals for the average country.](figures/fig2_shared_trend.png)

Suicide moved the other way. At the same income it fell by 7.6% per ten years. So the world has fewer suicides and more daily distress at the same time, and one should not be used as a stand-in for the other.

To see the balance, compare the two sizes. In this model a doubling of income goes with −4.8 points of negative feelings, about the same size as the rise over ten years. Very few countries double their income in ten years.

## Who carries the rise

We grouped countries by public services (public health spending and control of corruption) and social support in the years up to 2010, and then looked at what changed. Negative feelings rose by 7.4 points per ten years in the 51 countries that started weak on both. The change was 2.6 points in the 12 with weak services and strong ties, 0.6 in the 53 that started strong on both, and −1.7 in the 15 with strong services and weak ties. So the rise was largest where both were weak, but the groups do not show which of the two matters. The two mixed groups are small.

A regression did not settle this. With income growth, starting income, starting level and region held fixed, stronger starting ties went with a smaller rise (−2.2 points per standard deviation, CI −3.9 to −0.5) and services did not. In a simpler model with income only, the result for ties was not clear ($p$ = 0.15).

## Which kinds of strain matter

Unemployment was the clearest strain (Table 4). At the same income, a typical rise in unemployment went with worse results on four of five outcomes. The four links remained when we used the national survey figures instead of the World Bank series. The one with suicide was then weaker ($p$ = 0.034). A rise in house prices relative to income went with lower life satisfaction and lower social support. Household debt and income inequality showed no clear link with any outcome. Wealth concentration went with slightly fewer negative feelings, which we did not expect. Wealth shares are heavily estimated in many countries, so we do not read much into it.

We also put income, unemployment, debt, house prices and wealth concentration in one model. Only 31 countries, most of them rich, have all of these data. Higher unemployment still went with more suicide, lower life satisfaction and more negative feelings. House prices were no longer clear. Higher household debt went with slightly more social support and slightly fewer negative feelings, so we find no sign that debt itself goes with worse outcomes.

| Strain | Suicide (%) | Life satisfaction | Social support | Trust | Negative feelings |
|:------------------------------------|------------------------:|---------------------------:|---------------------------:|---------------------:|------------------------------:|
| Unemployment | 2.45* | −0.10* | −0.91* | −0.80 | 1.21* |
| House price to income | 0.33 | −0.06* | −0.49* | 0.81 | 0.16 |
| Household debt | 0.63 | 0.01 | 0.38 | 0.23 | 0.21 |
| Income inequality | −1.03 | −0.02 | 0.10 | 0.32 | 0.00 |
| Wealth share of top 10% | 0.31 | 0.00 | 0.18 | 0.21 | −0.61* |

: Change in each outcome for one typical within-country rise in each strain, at the same income. A star marks q below 0.05.


## Conflict and food prices explain little

Table 5 shows the links. Years with more conflict had more negative feelings (0.74 points, CI 0.14 to 1.34), and the size was the same within regions (0.73, CI 0.18 to 1.28). But it did not pass our correction for ten tests ($q$ = 0.081), so by our own rule it is not clear. It also depends on Syria. Without Syria it was 0.47 (CI 0.01 to 0.93). Next year's conflict showed no link with this year's feelings (0.15, CI −0.26 to 0.55), as we would expect.

Years with faster food price rises had lower life satisfaction (−0.08 points, CI −0.12 to −0.04, $q$ = 0.001 or less). This was the only link that passed the rule in our plan. Two tests that we added later do not support it. Next year's food prices also went with this year's life satisfaction (−0.05, CI −0.08 to −0.02), which a true effect of prices should not show. And the link disappeared without the six countries that had an extreme price rise (−0.01, CI −0.04 to 0.02). So it likely reflects wider economic crises in a few countries. The link between food prices and negative feelings was not clear.

| Outcome | Conflict | 95% CI | q | Food prices | 95% CI | q |
|:------------------------------------------|---------------------:|---------------------------------:|------------------:|---------------------:|---------------------------------:|------------------:|
| Negative feelings (points) | 0.74 | 0.14 to 1.34 | 0.081 | 0.31 | 0.01 to 0.61 | 0.111 |
| Suicide rate (%) | 0.33 | −0.48 to 1.15 | 0.698 | −0.18 | −1.00 to 0.63 | 0.839 |
| Life satisfaction (0 to 10) | 0.00 | −0.04 to 0.04 | 0.960 | −0.08 | −0.12 to −0.04 | <0.001 |
| Social support (points) | −0.29 | −0.85 to 0.26 | 0.597 | −0.43 | −0.84 to −0.01 | 0.111 |
| Trust (points) | −0.21 | −1.21 to 0.78 | 0.839 | 0.03 | −0.59 to 0.65 | 0.960 |

: Change in each outcome for one typical within-country rise in conflict deaths or in food prices, at the same income.


The two measures explain little of the rise. In the same rows, the rise in negative feelings was 4.8 points per ten years, and 4.4 with both held fixed. Together they account for 9% of it. The range for the difference is −0.04 to 1.13 points, so the true share could be zero or as much as about a quarter. For conflict alone the difference was 0.28 points, and its range starts at the edge of zero (0.00 to 0.88). The share for both was 8% in low and lower middle income countries and 2% in Sub-Saharan Africa.

War also stops surveys. Years with more than ten conflict deaths per 100,000 people have a survey in 56% of cases, against 65% in other years, or 80% if we count only countries that were ever surveyed. The worst years are often missing, so the true link with conflict may be larger.

## The same people feel worse when money gets harder

Table 6 and Figure 5 show the results. People who moved into money difficulty had a rise in distress of 0.65 points (CI 0.56 to 0.75) compared with people who were not in difficulty in either round. People who moved out had a fall of 0.64 points (CI −0.80 to −0.48) compared with people who stayed in it. The direction was the same in all 23 places. Losing a job went with a rise of 0.61 points and a fall in support with a rise of 0.35. Finding a job was not clear.

| Change | Distress | 95% CI | q | Same sign | Changed | People |
|:---------------------------------------------|---------------------:|---------------------------------:|---------------------:|------------------------:|------------------------:|------------------------:|
| Moved into money difficulty | 0.65 | 0.56 to 0.75 | <0.001 | 23 of 23 | 11,135 | 90,143 |
| Moved out of money difficulty | −0.64 | −0.80 to −0.48 | <0.001 | 23 of 23 | 12,406 | 34,136 |
| Lost a job | 0.61 | 0.30 to 0.92 | <0.001 | 13 of 16 | 2,646 | 49,504 |
| Found a job | −0.30 | −0.71 to 0.10 | 0.126 | 11 of 15 | 3,062 | 6,532 |
| Support fell by 3 points | 0.35 | 0.23 to 0.46 | <0.001 | 23 of 23 |  | 123,465 |

: Change in distress (0 to 12) for people whose life changed between the two rounds. Same sign counts the countries that agree with the joint result.


![Change in distress after a change in money difficulty, by country. Countries are ordered by income per person. Lines are 95% confidence intervals.](figures/fig5_same_people.png){width=85%}

The size is modest. Moving into money difficulty is about 21% of the usual spread of distress between people in a country. The share of people with a score of 6 or more, a common sign of a problem, rose by 7.6 percentage points. The money and support results passed every check in the plan. Job loss passed too, but it is weaker. It was 0.47 (CI 0.15 to 0.79) in the 9 countries with at least 100 people in each group.

Several tests limit what we can claim. Some of them we added after an independent check.

- **It can run both ways.** Among people not in difficulty at first, those with one standard deviation more distress were 3.8 percentage points more likely to be in difficulty later. People who later moved into difficulty already started 0.77 points higher.
- **Mood can colour the answers.** A person who feels low may also rate their income as worse. When people moved into difficulty, they also said that fewer people can be trusted (−0.15 standard deviations). Household income brackets depend less on mood. A fall in bracket went with 0.19 points more distress (CI 0.08 to 0.29), and with 0.13 (CI 0.03 to 0.23) among people whose money rating did not change. So the link is real but much smaller with this measure.
- **We cannot compare rich and poor countries.** The links did not clearly differ by income per person (all $q$ above 0.18). But answers repeat less well in poorer countries. The correlation between a person's two distress scores is 0.16 in Nigeria and 0.72 in the United Kingdom, and noisy answers hide real links. So the links in poorer countries may be larger than we can see.

## Checks

The main results did not depend on one country. Leaving out each country in turn kept the suicide effect between −10.5% and −7.6%. Results were similar before 2020, with Maddison income data [@Bolt_2024], and without very small countries. They also held in a harder test that compares each country only with others in its region in the same year: suicide −9.8% (CI −17.7 to −2.0), life satisfaction 0.85 (CI 0.53 to 1.18), social support 6.3 (CI 2.7 to 9.8) and negative feelings −5.2 (CI −8.9 to −1.5). There was one exception. With Maddison data the fall in trust became significant on its own (−4.4 points, CI −8.1 to −0.7), so a cost of growth for trust is possible.

Three checks were weaker, all for suicide. With registered deaths in place of WHO estimates, the effect had the same sign but was uncertain (−19.7%, CI −41.4 to 2.0; 107 countries). We also split the WHO estimates by whether a country has reported any death records since 2000. The effect was −8.1% (CI −19.5 to 3.4) in the 108 countries that have, and −10.6% (CI −19.1 to −2.2) in the 71 that have not. The two sizes are close, but only the second is clear. When we kept only the country-years with death records, the WHO estimates gave −16.4% (CI −31.5 to −1.3). Estimates for countries without records rest on models. If those models use income, part of the link could be built in, and we could not rule this out. Last, when each country had its own trend line, the effect fell to −5.6% (CI −12.2 to 0.9). The same hard test left the other links in place: life satisfaction 1.16, social support 8.5 and negative feelings −7.2.

Earlier work found that wellbeing reacts more to recessions than to growth [@De_Neve_2018]. Our estimates point the same way. A 10% loss of income went with 1.7 points more negative feelings, and a 10% gain with 0.4 points fewer. But the difference between the two was not significant ($p$ = 0.12).

# Discussion

The popular version of the prosperity paradox says that growth makes people unwell. Our data do not support that version. In the same country, richer years went with higher life satisfaction, stronger support, fewer negative feelings and, less certainly, fewer suicides. Trust is the one outcome where a cost remains possible. The data support a different version. Daily distress rose, and income growth does not explain the rise in our models. At the same income, the rise was larger than the plain figures show.

This changes the policy question. If growth caused the distress, slower growth might help. Our results give no support to that idea. The better question is what else changed, and why distress rose most in poorer countries. Our results give some leads. Unemployment, and less firmly housing costs, go with worse outcomes at the same income. The rise was largest in countries that began with both weak services and weak ties.

We cannot say what drives the rise. Unemployment, conflict and food prices each explain little of it in our data. Climate shocks, migration, faster news and changes in how people answer surveys are all possible. We did not test them.

The data on the same people add one firm point. When money gets harder, people feel worse, and when it gets easier, they feel better, in every place we could test. This agrees with trials and natural experiments, which find that poverty and mental illness cause each other [@Ridley_2020]. It does not explain the rise since 2006, because two rounds cannot show a long trend. But it suggests that average income may not be the best place to look. A country can grow while many of its people find it harder to live on what they have.

## Limits

Most of our tests use country averages. They cannot show what happens to one person. None of our tests can prove cause. Low distress may also help growth. WHO suicide estimates are partly modelled where death records are poor, and suicide is under-reported where it carries stigma or legal risk. The Gallup data use about 1,000 people per country each year, so single years are noisy. Its survey method also changed in some countries, for example between phone and face-to-face interviews. Surveys also miss the worst moments. Interviews stop or leave places out during war. In the West Bank and Gaza, the 2023 interviews ended the week before 7 October [@Gallup_2023], and Gallup could not survey Gaza in 2024 or 2025 [@Gallup_2025]. Sudan has no survey after 2014 and Syria none after 2015. So our figures likely understate distress in countries at war. Trust surveys are rare. The study of the same people lost many of them between rounds, from about 10% in China to about 77% in Hong Kong. Correcting for who dropped out did not change the main results. Gallup also reports that some late answers in Germany, Spain and the United Kingdom do not match the first round well. The results hold without these countries. The change over time is drawn as a straight line, which is a simple picture of a more complex path. The tests of the change over time, the regression of services and ties, and the gain and loss split were not planned in advance.

# Conclusion

Prosperity and distress grew together, but we find no sign that growth explains the distress. Inside countries, more income still goes with better lives. Even so, in most growing countries people reported more worry, sadness and anger than before. A fair measure of progress should follow income, social support and daily feelings side by side.

# Data and code {-}

All sources, code, the merged table and every result are at <https://github.com/HaseebUllahButt/Rethinking-Prosperity>. The numbers in this paper are filled in by the code. The project files list a checksum for every source file, and one command rebuilds the results and compares them with the published ones.

# Use of AI tools {-}

Claude (Anthropic) was used to write analysis code and to draft and edit the text. The authors are responsible for the content.

# References {-}
