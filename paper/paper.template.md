---
title: "Rethinking prosperity: income growth, rising distress and weaker social support in 154 countries"
author:
  - Haseeb Ullah Butt
  - Salar Khan
  - Huda Noor
  - Ahmed Roshan
abstract: |
  Does a country feel better when it gets richer? We joined open data on income, suicide, life satisfaction, social support, trust and negative feelings for up to {{main:log_suicide,within|countries|0}} countries between 1990 and 2023. We compared each country with itself over time. A doubling of income went with a suicide rate {{main:log_suicide,within|effect|0|abs}}% lower (95% CI {{main:log_suicide,within|ci|0}}), life satisfaction {{main:life_satisfaction,within|effect|2}} points higher, social support {{main:social_support,within|effect|1}} percentage points higher and negative feelings {{main:negative_affect,within|effect|1|abs}} points lower. Trust showed no clear link. Yet income grew in {{paradox:negative_affect|grew|0}} of {{paradox:negative_affect|countries|0}} countries, and negative feelings rose in {{paradox:negative_affect|grew_and_worse|0}} of those. In exploratory tests, negative feelings rose by {{shared_trend:negative_affect,all|effect|1}} points and social support fell by {{shared_trend:social_support,all|effect|1|abs}} points per ten years at the same income. Without holding income fixed, the fall in social support was much smaller. The rise in negative feelings was largest in low-income countries and in Sub-Saharan Africa, and was not clear in East Asia or in Europe and Central Asia. Suicide fell over the same period. Growth and distress rose together, but growth does not look like the source of the distress. It looks like a partial shield against it. These are associations and do not prove cause.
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

All data are open. @tbl:data lists the sources. Income is GDP per person in constant international dollars. Suicide is the age-standardised rate estimated by the World Health Organization for 2000 to 2023. Life satisfaction, social support and negative feelings come from the Gallup World Poll as published by the World Happiness Report. Social support is the share of people who have someone to count on in times of trouble. Negative feelings are the average share of people who felt worry, sadness and anger during much of the day before. Trust is the share who say that most people can be trusted, from the World and European Values Surveys.

{{TABLE data}}

The unit is one country in one year. We follow four rules. Missing values stay missing. Regional totals are never counted as countries. Forecasts and guesses are not used as records. Each value must fall inside a believable range. The World Bank fills recent gaps in life expectancy, births, ageing and population with United Nations forecasts, and we removed {{FORECASTS}} of these. It also estimates unemployment for years without any survey. We kept its unemployment figures only from the first to the last year in which a country has a national survey, which removed {{GUESSED}} values. We also removed {{REMOVED}} impossible education figures. Every removed value is listed in the project files.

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

@tbl:main and @fig:effects show the main results. Inside countries, a doubling of income went with a suicide rate {{main:log_suicide,within|effect|1|abs}}% lower (95% CI {{main:log_suicide,within|ci|1}}; $q$ = {{main:log_suicide,within|q|3}}). Life satisfaction was {{main:life_satisfaction,within|effect|2}} points higher (CI {{main:life_satisfaction,within|ci|2}}) and social support was {{main:social_support,within|effect|1}} points higher (CI {{main:social_support,within|ci|1}}). Negative feelings, a secondary outcome, were {{main:negative_affect,within|effect|1|abs}} points lower (CI {{main:negative_affect,within|ci|1}}).

Trust was different. Richer countries have more trust, but a country did not gain trust when its income grew ({{main:trust,within|effect|1}} points, CI {{main:trust,within|ci|1}}). Trust has far fewer surveys, so this range is wide.

![Income effects by outcome. Each dot is the change that goes with a doubling of income. Lines are 95% confidence intervals.](figures/fig1_income_effects.png){#fig:effects}

{{TABLE main}}

The long-change test gave similar sizes for suicide, life satisfaction and social support. For suicide it was close to the usual limit after correction ($q$ = {{main:log_suicide,long_change|q|3}}).

## Growth and distress rose together

These links predict that a growing world should feel better. It mostly did not. Of {{paradox:negative_affect|grew|0}} countries whose income grew, negative feelings rose in {{paradox:negative_affect|grew_and_worse|0}} ({{paradox:negative_affect|share_worse|0|pct}}%) and social support fell in {{paradox:social_support|grew_and_worse|0}} ({{paradox:social_support|share_worse|0|pct}}%). Life satisfaction fell in {{paradox:life_satisfaction|grew_and_worse|0}} ({{paradox:life_satisfaction|share_worse|0|pct}}%). Suicide was the exception. It rose in only {{paradox:suicide|grew_and_worse|0}} of {{paradox:suicide|grew|0}} growing countries ({{paradox:suicide|share_worse|0|pct}}%).

![Income growth and change in negative feelings, one dot per country. Above the line, negative feelings rose.](figures/fig3_countries.png){#fig:countries width=80%}

@fig:countries shows why both statements can be true. The dots slope down, so faster growth goes with a smaller rise, although this slope alone is uncertain ({{main:negative_affect,long_change|effect|1}} points per doubling, CI {{main:negative_affect,long_change|ci|1}}). But most dots sit above zero. On average negative feelings rose by {{main:negative_affect,long_change|average_change_per_decade|1}} points per ten years.

## The shift at the same income

@fig:same measures that shift. At the same income, negative feelings rose by {{shared_trend:negative_affect,all|effect|1}} points per ten years (CI {{shared_trend:negative_affect,all|ci|1}}) and social support fell by {{shared_trend:social_support,all|effect|1|abs}} points (CI {{shared_trend:social_support,all|ci|1}}). Without holding income fixed the changes were smaller: {{shared_trend:negative_affect,all|raw_trend|1}} points for negative feelings and {{shared_trend:social_support,all|raw_trend|1}} for social support. So the plain lines for social support look almost flat (@fig:tide), but they should have risen with income and did not. The rise in negative feelings appears before 2020 ({{shared_trend:negative_affect,before 2020|effect|1}} points, CI {{shared_trend:negative_affect,before 2020|ci|1}}), so the pandemic is not the only reason. The fall in social support is less certain before 2020 ({{shared_trend:social_support,before 2020|effect|1}} points, CI {{shared_trend:social_support,before 2020|ci|1}}). Both shifts also appear when we keep only countries that were surveyed from 2008 or earlier to 2021 or later. For life satisfaction the change was small and uncertain ({{shared_trend:life_satisfaction,all|effect|2}}, CI {{shared_trend:life_satisfaction,all|ci|2}}).

![Change per ten years at the same income. Lines are 95% confidence intervals.](figures/fig4_same_income.png){#fig:same}

The rise was much larger outside high-income countries: {{shared_trend:negative_affect,other|effect|1}} points per ten years against {{shared_trend:negative_affect,high income|effect|1}}. @fig:tide shows the same split without any model. @tbl:where shows where the rise is found. It was {{trend_checks:negative_affect,Low income|effect|1}} points in low-income countries and {{trend_checks:negative_affect,only Sub-Saharan Africa|effect|1}} in Sub-Saharan Africa. It was not clear in East Asia and the Pacific or in Europe and Central Asia. So this is not one shift that every country shares. The groups are small in some rows, and the result for South Asia rests on only {{trend_checks:negative_affect,only South Asia|countries|0}} countries.

{{TABLE where}}

The rise did not depend on any one region. Without Sub-Saharan Africa it was {{trend_checks:negative_affect,without Sub-Saharan Africa|effect|1}} points (CI {{trend_checks:negative_affect,without Sub-Saharan Africa|ci|1}}). When each country counts by its population it was {{trend_checks:negative_affect,weighted by population|effect|1}} (CI {{trend_checks:negative_affect,weighted by population|ci|1}}). Unemployment explains little of it. In the same rows, holding unemployment fixed moved the rise from {{trend_checks:negative_affect,rows with unemployment|effect|1}} to {{trend_checks:negative_affect,unemployment held fixed|effect|1}} points.

![Negative feelings and social support in the same countries every year. Bands are 95% confidence intervals for the average country.](figures/fig2_shared_trend.png){#fig:tide}

Suicide moved the other way. At the same income it fell by {{shared_trend:log_suicide,all|effect|1|abs}}% per ten years. So the world has fewer suicides and more daily distress at the same time, and one should not be used as a stand-in for the other.

To see the balance, compare the two sizes. With an income effect of {{shared_trend:negative_affect,all|income_effect|1}} points per doubling, a country would need to double its income about every ten years just to hold negative feelings level. Very few countries grow that fast.

## Who carries the rise

We grouped countries by public services (public health spending and control of corruption) and social support in the years up to 2010, and then looked at what changed. Negative feelings rose by {{groups:negative_affect,Weak services; weak ties|change_per_decade|1}} points per ten years in the {{groups:negative_affect,Weak services; weak ties|countries|0}} countries that started weak on both. They rose by {{groups:negative_affect,Strong services; strong ties|change_per_decade|1}} in the {{groups:negative_affect,Strong services; strong ties|countries|0}} that started strong on both. With income growth, starting income, starting level and region held fixed, stronger starting ties still went with a smaller rise ({{who_carries_it:negative_affect,with income; start level and region,ties|effect|1}} points per standard deviation, CI {{who_carries_it:negative_affect,with income; start level and region,ties|ci|1}}). Services did not. The result for ties was not clear in a simpler model with income only ($p$ = {{who_carries_it:negative_affect,with income,ties|p|2}}), so it needs a separate test.

## Which kinds of strain matter

Unemployment was the clearest strain (@tbl:strain). At the same income, a typical rise in unemployment went with worse results on four of five outcomes. The four links remained when we used only years with a national unemployment survey. The one with suicide was then weaker ($p$ = {{strain_surveyed:log_suicide|p|3}}). A rise in house prices relative to income went with lower life satisfaction and lower social support. Household debt and income inequality showed no clear link with any outcome. Wealth concentration went with slightly fewer negative feelings, which we did not expect. Wealth shares are heavily estimated in many countries, so we do not read much into it.

{{TABLE strain}}

## Checks

The main results did not depend on one country. Leaving out each country in turn kept the suicide effect between {{checks:log_suicide,leave one country out|low|1}}% and {{checks:log_suicide,leave one country out|high|1}}%. Results were similar before 2020, with Maddison income data [@Bolt_2024], and without very small countries. There was one exception. With Maddison data the fall in trust became significant on its own ({{checks:trust,maddison|effect|1}} points, CI {{checks:trust,maddison|ci|1}}), so a cost of growth for trust is possible.

Two checks were weaker, both for suicide. With registered deaths in place of WHO estimates, the effect had the same sign but was uncertain ({{checks:log_suicide,registered deaths; 2000 on|effect|1}}%, CI {{checks:log_suicide,registered deaths; 2000 on|ci|1}}; {{checks:log_suicide,registered deaths; 2000 on|countries|0}} countries). When each country had its own trend line, the effect fell to {{own_trends:log_suicide|effect|1}}% (CI {{own_trends:log_suicide|ci|1}}). The same hard test left the other links in place: life satisfaction {{own_trends:life_satisfaction|effect|2}}, social support {{own_trends:social_support|effect|1}} and negative feelings {{own_trends:negative_affect|effect|1}}.

Earlier work found that wellbeing reacts more to recessions than to growth [@De_Neve_2018]. Our estimates point the same way. A 10% loss of income went with {{good_and_bad_years:negative_affect,loss|effect|1}} points more negative feelings, and a 10% gain with {{good_and_bad_years:negative_affect,gain|effect|1|abs}} points fewer. But the difference between the two was not significant ($p$ = {{good_and_bad_years:negative_affect,loss|p_equal_and_opposite|2}}).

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
