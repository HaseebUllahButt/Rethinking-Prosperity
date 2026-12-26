---
title: "Rethinking prosperity: income growth, rising distress and weaker social support in 154 countries"
author:
  - Haseeb Ullah Butt
  - Salar Khan
  - Huda Noor
  - Ahmed Roshan
abstract: |
  Does a country feel better when it gets richer? We joined open data on income, suicide, life satisfaction, social support, trust and negative feelings for up to 179 countries between 1990 and 2023. We compared each country with itself over time. A doubling of income went with a suicide rate 9% lower (95% CI −16 to −2), life satisfaction 0.86 points higher, social support 7.4 percentage points higher and negative feelings 4.9 points lower. Trust showed no clear link. Yet income grew in 126 of 141 countries, and negative feelings rose in 79 of those. In exploratory tests, negative feelings rose by 4.8 points and social support fell by 3.0 points per ten years at the same income. Without holding income fixed, the fall in social support was much smaller. The rise in negative feelings was largest in low-income countries and in Sub-Saharan Africa, and was not clear in East Asia or in Europe and Central Asia. Suicide fell over the same period. Growth and distress rose together, but growth does not look like the source of the distress. It looks like a partial shield against it. These are associations and do not prove cause.
keywords: [economic growth, subjective wellbeing, suicide, social support, negative affect, Easterlin paradox, panel data]
bibliography: references.bib
margin: {x: 2.2cm, y: 2.2cm}
---

# Introduction

Most governments treat income growth as the main sign of progress. Easterlin questioned this in 1974. He found that richer people were happier than poorer people in the same country, but that countries did not become happier as they grew [@EASTERLIN_1974]. Later work with longer data supported him [@Easterlin_2010]. Other studies disagreed, and found that income and life satisfaction move together across countries and over time [@Stevenson_2008; @Deaton_2008].

Part of the disagreement is about what is measured. Income has a stronger link with how people judge their life than with how they felt yesterday [@Kahneman_2010], although later work found that daily feelings also improve with income for most people [@Killingsworth_2023]. Suicide adds another puzzle. Some happy places have high suicide rates [@Daly_2011], and deaths of despair rose in the United States while its economy grew [@Case_2015]. At the same time, suicide has fallen across most of the world since 1990 [@Davis_Weaver_2025].

Social ties may explain part of this. People with stronger relationships live longer [@Holt_Lunstad_2010] and report higher wellbeing [@Helliwell_2004]. Some authors argue that economic and social progress have come apart, and that social progress needs its own measures [@Lima_de_Miranda_2020]. Daly and Macchia showed that emotional distress rose from 25% to 31% of people between 2009 and 2021 in 113 countries [@Daly_2023].

This leaves an open question. Is rising distress a cost of growth, or does it happen beside growth? A chart of the two lines cannot answer this, because both go up. We separate them by asking two questions of the same data:

1. When a country's income is higher than usual for that country, are its people better or worse off?
2. At the same level of income, how have things changed over time?

We look at five outcomes together: suicide, life satisfaction, social support, trust and negative feelings.

# Data

All data are open. Table 1 lists the sources. Income is GDP per person in constant international dollars. Suicide is the age-standardised rate estimated by the World Health Organization for 2000 to 2023. Life satisfaction, social support and negative feelings come from the Gallup World Poll as published by the World Happiness Report. Social support is the share of people who have someone to count on in times of trouble. Negative feelings are the average share of people who felt worry, sadness and anger during much of the day before. Trust is the share who say that most people can be trusted, from the World and European Values Surveys.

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

: Data sources and coverage in the merged table.


The unit is one country in one year. We follow four rules. Missing values stay missing. Regional totals are never counted as countries. Forecasts and guesses are not used as records. Each value must fall inside a believable range. The World Bank fills recent gaps in life expectancy, births, ageing and population with United Nations forecasts, and we removed 687 of these. It also estimates unemployment for years without any survey. We kept its unemployment figures only from the first to the last year in which a country has a national survey, which removed 1,048 values. We also removed 13 impossible education figures. Every removed value is listed in the project files.

# Methods

## Main tests

The analysis plan was written after we checked data coverage and before any model was run on this dataset. An earlier version of the project had already shown that suicide fell while GDP rose. The plan has three main tests for each outcome.

**Between countries.** We compare country averages. This is the picture that most charts show.

**Within countries.** We compare each country with itself, after removing whatever changed for all countries in the same year:

$$y_{ct} = \beta \log(\mathrm{GDP}_{ct}) + \alpha_c + \gamma_t + \varepsilon_{ct}$$

Here $\alpha_c$ absorbs everything fixed about a country, such as religion or climate, and $\gamma_t$ absorbs world events. Standard errors are grouped by country. This is our main test. The difference between the first two tests follows the logic of Mundlak [@Mundlak_1978].

**Long change.** We take each country's first three and last three observations, at least eight years apart, and relate the two changes. Each country counts once.

Effects are reported for a doubling of income, which is $\beta \log 2$. Suicide is modelled as a logarithm, so its results are close to percent changes. We correct for testing several outcomes with the Benjamini and Hochberg method [@Benjamini_1995] and report the corrected value as $q$.

## Strain

We then ask if some kinds of economic strain go with worse outcomes at the same income. We test household debt, house prices relative to income, income inequality, wealth concentration and unemployment. Debt can hold back whole economies [@Mian_2017] and goes with worse mental health in individuals [@Richardson_2013]. Unemployment has been linked to suicide in Europe [@Stuckler_2009]. Each effect is for one typical move inside a country, which is one standard deviation of the within-country values.

## Exploratory tests

The first results suggested a shift over time that was separate from income. We studied it with tests that were not in the plan, so they should be read as leads and not as confirmed findings. We replaced the year effects with a straight line over time and kept income in the model. The slope of that line is the change per ten years at the same income. A world event moves many countries in the same year, so in this test we group the errors by country and also by year [@Cameron_2011]:

$$y_{ct} = \beta \log(\mathrm{GDP}_{ct}) + \delta\, \frac{t}{10} + \alpha_c + \varepsilon_{ct}$$

We also gave each country its own trend line, split income changes into gains and losses, and compared countries by their public services and social support at the start of the period.

# Results

## Richer years are better years

Table 2 and Figure 1 show the main results. Inside countries, a doubling of income went with a suicide rate 9.0% lower (95% CI −16.0 to −1.9; $q$ = 0.017). Life satisfaction was 0.86 points higher (CI 0.49 to 1.22) and social support was 7.4 points higher (CI 4.3 to 10.4). Negative feelings, a secondary outcome, were 4.9 points lower (CI −8.7 to −1.2).

Trust was different. Richer countries have more trust, but a country did not gain trust when its income grew (−3.4 points, CI −7.9 to 1.2). Trust has far fewer surveys, so this range is wide.

![Income effects by outcome. Each dot is the change that goes with a doubling of income. Lines are 95% confidence intervals.](figures/fig1_income_effects.png)

| Outcome | Between | Within | 95% CI | q | Countries | Rows |
|:---------------------------------------------|------------------------:|---------------------:|---------------------------------:|---------------------:|---------------------------:|---------------------:|
| Suicide rate (%) | −9.5 | −9.0 | −16.0 to −1.9 | 0.017 | 179 | 4,265 |
| Life satisfaction (0 to 10) | 0.53 | 0.86 | 0.49 to 1.22 | <0.001 | 154 | 2,297 |
| Social support (points) | 5.5 | 7.4 | 4.3 to 10.4 | <0.001 | 154 | 2,286 |
| Trust (points) | 5.7 | −3.4 | −7.9 to 1.2 | 0.148 | 91 | 367 |
| Negative feelings (points) | −1.3 | −4.9 | −8.7 to −1.2 | 0.023 | 154 | 2,283 |
| One-person households (points) | 4.6 | 1.2 | −0.6 to 3.0 | 0.317 | 121 | 813 |
| Marriages per 1,000 | −0.38 | 1.28 | 0.40 to 2.17 | 0.023 | 46 | 1,374 |
| Divorces per 1,000 | 0.19 | −0.06 | −0.56 to 0.45 | 0.825 | 45 | 1,267 |
| Births per woman | −0.73 | 0.07 | −0.06 to 0.20 | 0.381 | 199 | 6,647 |

: Change in each outcome for a doubling of income. The interval, q value and counts are for the within-country test. The first four outcomes are the main ones.


The long-change test gave similar sizes for suicide, life satisfaction and social support. For suicide it was close to the usual limit after correction ($q$ = 0.055).

## Growth and distress rose together

These links predict that a growing world should feel better. It mostly did not. Of 126 countries whose income grew, negative feelings rose in 79 (63%) and social support fell in 79 (63%). Life satisfaction fell in 51 (40%). Suicide was the exception. It rose in only 39 of 160 growing countries (24%).

![Income growth and change in negative feelings, one dot per country. Above the line, negative feelings rose.](figures/fig3_countries.png){width=80%}

Figure 2 shows why both statements can be true. The dots slope down, so faster growth goes with a smaller rise, although this slope alone is uncertain (−5.0 points per doubling, CI −11.4 to 1.3). But most dots sit above zero. On average negative feelings rose by 3.4 points per ten years.

## The shift at the same income

Figure 3 measures that shift. At the same income, negative feelings rose by 4.8 points per ten years (CI 3.2 to 6.4) and social support fell by 3.0 points (CI −4.5 to −1.4). Without holding income fixed the changes were smaller: 3.5 points for negative feelings and −0.9 for social support. So the plain lines for social support look almost flat (Figure 4), but they should have risen with income and did not. The rise in negative feelings appears before 2020 (5.2 points, CI 3.0 to 7.5), so the pandemic is not the only reason. The fall in social support is less certain before 2020 (−1.9 points, CI −3.9 to 0.2). Both shifts also appear when we keep only countries that were surveyed from 2008 or earlier to 2021 or later. For life satisfaction the change was small and uncertain (−0.11, CI −0.26 to 0.03).

![Change per ten years at the same income. Lines are 95% confidence intervals.](figures/fig4_same_income.png)

The rise was much larger outside high-income countries: 7.6 points per ten years against 1.4. Figure 4 shows the same split without any model. Table 3 shows where the rise is found. It was 16.8 points in low-income countries and 10.2 in Sub-Saharan Africa. It was not clear in East Asia and the Pacific or in Europe and Central Asia. So this is not one shift that every country shares. The groups are small in some rows, and the result for South Asia rests on only 5 countries.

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

To see the balance, compare the two sizes. With an income effect of −4.8 points per doubling, a country would need to double its income about every ten years just to hold negative feelings level. Very few countries grow that fast.

## Who carries the rise

We grouped countries by public services (public health spending and control of corruption) and social support in the years up to 2010, and then looked at what changed. Negative feelings rose by 7.4 points per ten years in the 51 countries that started weak on both. They rose by 0.6 in the 53 that started strong on both. With income growth, starting income, starting level and region held fixed, stronger starting ties still went with a smaller rise (−2.2 points per standard deviation, CI −3.9 to −0.5). Services did not. The result for ties was not clear in a simpler model with income only ($p$ = 0.15), so it needs a separate test.

## Which kinds of strain matter

Unemployment was the clearest strain (Table 4). At the same income, a typical rise in unemployment went with worse results on four of five outcomes. The four links remained when we used only years with a national unemployment survey. The one with suicide was then weaker ($p$ = 0.034). A rise in house prices relative to income went with lower life satisfaction and lower social support. Household debt and income inequality showed no clear link with any outcome. Wealth concentration went with slightly fewer negative feelings, which we did not expect. Wealth shares are heavily estimated in many countries, so we do not read much into it.

| Strain | Suicide (%) | Life satisfaction | Social support | Trust | Negative feelings |
|:------------------------------------|------------------------:|---------------------------:|---------------------------:|---------------------:|------------------------------:|
| Unemployment | 2.45* | −0.10* | −0.91* | −0.66 | 1.21* |
| House price to income | 0.33 | −0.06* | −0.49* | 0.83 | 0.16 |
| Household debt | 0.63 | 0.01 | 0.38 | 0.01 | 0.21 |
| Income inequality | −1.03 | −0.02 | 0.10 | 0.31 | 0.00 |
| Wealth share of top 10% | 0.31 | 0.00 | 0.18 | 0.04 | −0.61* |

: Change in each outcome for one typical within-country rise in each strain, at the same income. A star marks q below 0.05.


## Checks

The main results did not depend on one country. Leaving out each country in turn kept the suicide effect between −10.5% and −7.6%. Results were similar before 2020, with Maddison income data [@Bolt_2024], and without very small countries. There was one exception. With Maddison data the fall in trust became significant on its own (−3.9 points, CI −7.4 to −0.4), so a cost of growth for trust is possible.

Two checks were weaker, both for suicide. With registered deaths in place of WHO estimates, the effect had the same sign but was uncertain (−19.7%, CI −41.4 to 2.0; 107 countries). When each country had its own trend line, the effect fell to −5.6% (CI −12.2 to 0.9). The same hard test left the other links in place: life satisfaction 1.16, social support 8.5 and negative feelings −7.2.

Earlier work found that wellbeing reacts more to recessions than to growth [@De_Neve_2018]. Our estimates point the same way. A 10% loss of income went with 1.7 points more negative feelings, and a 10% gain with 0.4 points fewer. But the difference between the two was not significant ($p$ = 0.12).

# Discussion

The popular version of the prosperity paradox says that growth makes people unwell. Our data do not support that version. In the same country, richer years went with fewer suicides, better lives and stronger support. Trust is the one outcome where a cost remains possible. The data support a different version. Daily distress rose and social support fell short for reasons other than income growth, and growth was only strong enough to cancel part of it.

This changes the policy question. If growth caused the distress, slower growth might help. If growth is a partial shield, slower growth would remove protection. The better question is what else is pushing, and why it pushes hardest in poorer countries. Our results give some leads. Jobs and housing costs matter beyond income. Countries that began with strong social ties saw a smaller rise.

We cannot say what drives the rise. Conflict, food prices, climate shocks, migration, faster news and changes in how people answer surveys are all possible. We did not test them.

## Limits

These are country averages. They cannot show what happens to one person, and they cannot prove cause. Low distress may also help growth. WHO suicide estimates are partly modelled where death records are poor, and suicide is under-reported where it carries stigma or legal risk. The Gallup data use about 1,000 people per country each year, so single years are noisy. Its survey method also changed in some countries, for example between phone and face-to-face interviews. Surveys also miss the worst moments. Interviews stop or leave places out during war. In the West Bank and Gaza, the 2023 interviews ended the week before 7 October [@Gallup_2023], and Gallup could not survey Gaza in 2024 or 2025 [@Gallup_2025]. Sudan has no survey after 2014 and Syria none after 2015. So our figures likely understate distress in countries at war. Trust surveys are rare. The shared shift is drawn as a straight line, which is a simple picture of a more complex path. The tests of the shared shift, the ties result and the gain and loss split were not planned in advance.

# Conclusion

Prosperity and distress grew together, but not because one fed the other in any way that we can see. Inside countries, more income still goes with better lives. It is no longer enough to keep people from feeling worse. A fair measure of progress should follow income, social support and daily feelings side by side.

# Data and code {-}

All sources, code, the merged table and every result are at <https://github.com/HaseebUllahButt/Rethinking-Prosperity>. The numbers in this paper are filled in by the code.

# Use of AI tools {-}

Claude (Anthropic) was used to write analysis code and to draft and edit the text. The authors are responsible for the content.

# References {-}
