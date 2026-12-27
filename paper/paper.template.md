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
  Does a country feel better when it gets richer? We joined open data on income, suicide, life satisfaction, social support, trust and negative feelings for up to {{main:log_suicide,within|countries|0}} countries between 1990 and 2023. We compared each country with itself over time. A doubling of income went with a suicide rate {{main:log_suicide,within|effect|0|abs}}% lower (95% CI {{main:log_suicide,within|ci|0}}), life satisfaction {{main:life_satisfaction,within|effect|2}} points higher, social support {{main:social_support,within|effect|1}} percentage points higher and negative feelings, a secondary outcome, {{main:negative_affect,within|effect|1|abs}} points lower. Trust showed no clear link. Yet income grew in {{paradox:negative_affect|grew|0}} of {{paradox:negative_affect|countries|0}} countries, and negative feelings rose in {{paradox:negative_affect|grew_and_worse|0}} of those. In exploratory tests, negative feelings rose by {{shared_trend:negative_affect,all|effect|1}} points and social support fell by {{shared_trend:social_support,all|effect|1|abs}} points per ten years at the same income. Without holding income fixed, the change in social support was not clear ({{shared_trend:social_support,all|raw_trend|1}}, CI {{shared_trend:social_support,all|raw|1}}). The rise in negative feelings was largest in low-income countries and in Sub-Saharan Africa, and was not clear in East Asia or in Europe and Central Asia. Suicide fell over the same period. Growth and distress rose together, but in our models income growth does not explain the rise in distress. In a second set of tests, planned before they were run, conflict and food prices explained about {{causes_explained:all,both|share|0|pct}}% of the rise, with a range that includes zero. In a third set, we followed {{people_size:all|people_both|0}} adults in 22 countries and Hong Kong over two survey rounds. People who moved into money difficulty became more distressed, and people who moved out became less distressed, in every place. The change was about a fifth of the usual spread between people, and it can run both ways. These are associations and do not prove cause.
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

All data are open. @tbl:data lists the sources. Income is GDP per person in constant international dollars. Suicide is the age-standardised rate estimated by the World Health Organization for 2000 to 2023. Life satisfaction, social support and negative feelings come from the Gallup World Poll as published by the World Happiness Report. Social support is the share of people who have someone to count on in times of trouble. Negative feelings are the average share of people who felt worry, sadness and anger during much of the day before. Trust is the share who say that most people can be trusted, from the World and European Values Surveys. It is published by survey round and not by exact year. We therefore match each trust survey with the average income, and the average of the other measures, over the years of its round.

{{TABLE data}}

Conflict is the number of deaths from organized violence per 100,000 people, from the Uppsala Conflict Data Program [@Davies_2026]. That source counts deaths in Gaza and the West Bank under Israel, so we leave both places out of the conflict tests. We also leave out Sudan up to 2011 and Serbia up to 2008, because the deaths then include South Sudan and Kosovo and our population figures do not. Food prices come from the consumer price indices of the UN Food and Agriculture Organization. It marks some values as imputed, and we drop those.

The unit is one country in one year. We follow four rules. Missing values stay missing. Regional totals are never counted as countries. Forecasts and guesses are not used as records. Each value must fall inside a believable range. The World Bank fills recent gaps in life expectancy, births, ageing and population with United Nations forecasts, and we removed {{FORECASTS}} of these. It also estimates unemployment for years without any survey. We kept its unemployment figures only from the first to the last year in which a country has a national survey, which removed {{GUESSED}} values. We also removed {{REMOVED}} impossible education figures. Every removed value is listed in the project files.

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

Country averages cannot show what happens to a person. For a third set of tests we used the Global Flourishing Study [@VanderWeele_2025], which asks the same adults again in 22 countries and Hong Kong. Its first two rounds are open data. They have {{people_size:all|people_wave1|0}} adults, and {{people_size:all|people_both|0}} of them answered both rounds, usually about a year apart (2022 to 2024). Earlier work with these data shows who reports more depression and anxiety [@Bradshaw_2026]. We ask if a person's distress changes when their money, job or support changes. We published this third plan on GitHub before we compared any answers.

Distress is the PHQ-4 score, from 0 to 12 [@Kroenke_2009]. It joins four questions on low interest, low mood, anxiety and worry in the last two weeks. The outcome is the second score minus the first, which removes everything about a person that does not change. People are in money difficulty if they find it difficult or very difficult to live on their income. We compare people who moved into difficulty with those never in it, and people who moved out with those who stayed in it. We do the same for losing and finding a job, and we test support as a scale from 0 to 10. Each country is tested alone, with the survey's own weights and with age, gender and education held fixed. We then join the countries with a random-effects model. We call a link clear if $q$ is below 0.05 and it also holds with starting distress held fixed, with all changes in one model, and without the four places that have no probability sample.

# Results

## Richer years are better years

@tbl:main and @fig:effects show the main results. Inside countries, a doubling of income went with a suicide rate {{main:log_suicide,within|effect|1|abs}}% lower (95% CI {{main:log_suicide,within|ci|1}}; $q$ = {{main:log_suicide,within|q|3}}). Life satisfaction was {{main:life_satisfaction,within|effect|2}} points higher (CI {{main:life_satisfaction,within|ci|2}}) and social support was {{main:social_support,within|effect|1}} points higher (CI {{main:social_support,within|ci|1}}). Negative feelings, a secondary outcome, were {{main:negative_affect,within|effect|1|abs}} points lower (CI {{main:negative_affect,within|ci|1}}).

Trust was different. Richer countries have more trust, but a country did not gain trust when its income grew ({{main:trust,within|effect|1}} points, CI {{main:trust,within|ci|1}}). Trust has far fewer surveys, so this range is wide.

![Income effects by outcome. Each dot is the change that goes with a doubling of income. Lines are 95% confidence intervals.](figures/fig1_income_effects.png){#fig:effects}

{{TABLE main}}

The long-change test gave similar sizes for suicide, life satisfaction and social support. For suicide it was close to the usual limit after correction ($q$ = {{main:log_suicide,long_change|q|3}}).

The plan also asked if the links differ between rich and poorer countries. They had the same sign in both groups for suicide, life satisfaction, social support and negative feelings. The suicide link was larger in high-income countries ({{by_income:log_suicide,high income|effect|1}}%, CI {{by_income:log_suicide,high income|ci|1}}) than in the others ({{by_income:log_suicide,other|effect|1}}%, CI {{by_income:log_suicide,other|ci|1}}). For negative feelings the two groups gave almost the same link ({{by_income:negative_affect,high income|effect|1}} and {{by_income:negative_affect,other|effect|1}} points).

## Growth and distress rose together

These links predict that a growing world should feel better. It mostly did not. Of {{paradox:negative_affect|grew|0}} countries whose income grew, negative feelings rose in {{paradox:negative_affect|grew_and_worse|0}} ({{paradox:negative_affect|share_worse|0|pct}}%) and social support fell in {{paradox:social_support|grew_and_worse|0}} ({{paradox:social_support|share_worse|0|pct}}%). Life satisfaction fell in {{paradox:life_satisfaction|grew_and_worse|0}} ({{paradox:life_satisfaction|share_worse|0|pct}}%). Suicide was the exception. It rose in only {{paradox:suicide|grew_and_worse|0}} of {{paradox:suicide|grew|0}} growing countries ({{paradox:suicide|share_worse|0|pct}}%).

![Income growth and change in negative feelings, one dot per country. Above the line, negative feelings rose.](figures/fig3_countries.png){#fig:countries width=80%}

@fig:countries shows why both statements can be true. The dots slope down, so faster growth goes with a smaller rise, although this slope alone is uncertain ({{main:negative_affect,long_change|effect|1}} points per doubling, CI {{main:negative_affect,long_change|ci|1}}). It is also sensitive to the two countries with short series. Without them it is {{long_full:negative_affect|effect|1}} (CI {{long_full:negative_affect|ci|1}}), while the count barely moves: negative feelings rose in {{long_full:negative_affect|grew_and_worse|0}} of {{long_full:negative_affect|grew|0}} growing countries. Most dots sit above zero. On average negative feelings rose by {{main:negative_affect,long_change|average_change_per_decade|1}} points per ten years.

## The shift at the same income

@fig:same measures that shift. At the same income, negative feelings rose by {{shared_trend:negative_affect,all|effect|1}} points per ten years (CI {{shared_trend:negative_affect,all|ci|1}}) and social support fell by {{shared_trend:social_support,all|effect|1|abs}} points (CI {{shared_trend:social_support,all|ci|1}}). Without holding income fixed the changes were smaller: {{shared_trend:negative_affect,all|raw_trend|1}} points for negative feelings and {{shared_trend:social_support,all|raw_trend|1}} for social support (CI {{shared_trend:social_support,all|raw|1}}). So social support itself changed little (@fig:tide). The fall appears only against the level that income growth would predict. The rise in negative feelings appears before 2020 ({{shared_trend:negative_affect,before 2020|effect|1}} points, CI {{shared_trend:negative_affect,before 2020|ci|1}}), so the pandemic is not the only reason. The fall in social support is less certain before 2020 ({{shared_trend:social_support,before 2020|effect|1}} points, CI {{shared_trend:social_support,before 2020|ci|1}}). Both shifts also appear when we keep only countries that were surveyed from 2008 or earlier to 2021 or later. For life satisfaction the change was small and uncertain ({{shared_trend:life_satisfaction,all|effect|2}}, CI {{shared_trend:life_satisfaction,all|ci|2}}).

![Change per ten years at the same income. Lines are 95% confidence intervals.](figures/fig4_same_income.png){#fig:same}

The rise was much larger outside high-income countries: {{shared_trend:negative_affect,other|effect|1}} points per ten years against {{shared_trend:negative_affect,high income|effect|1}}. @fig:tide shows the same split without any model. @tbl:where shows where the rise is found. It was {{trend_checks:negative_affect,Low income|effect|1}} points in low-income countries and {{trend_checks:negative_affect,only Sub-Saharan Africa|effect|1}} in Sub-Saharan Africa. It was not clear in East Asia and the Pacific or in Europe and Central Asia. The pattern is the same when we group countries by their income in their first survey year, before the growth we study. From the poorest quarter to the richest, the rise was {{trend_checks:negative_affect,poorest quarter at the start|effect|1}}, {{trend_checks:negative_affect,second quarter at the start|effect|1}}, {{trend_checks:negative_affect,third quarter at the start|effect|1}} and {{trend_checks:negative_affect,richest quarter at the start|effect|1}} points. So this is not one shift that every country shares. The groups are small in some rows, and the result for South Asia rests on only {{trend_checks:negative_affect,only South Asia|countries|0}} countries.

{{TABLE where}}

The rise did not depend on any one region. Without Sub-Saharan Africa it was {{trend_checks:negative_affect,without Sub-Saharan Africa|effect|1}} points (CI {{trend_checks:negative_affect,without Sub-Saharan Africa|ci|1}}). When each country counts by its population it was {{trend_checks:negative_affect,weighted by population|effect|1}} (CI {{trend_checks:negative_affect,weighted by population|ci|1}}). Unemployment explains little of it. In the same rows, holding unemployment fixed moved the rise from {{trend_checks:negative_affect,rows with unemployment|effect|1}} to {{trend_checks:negative_affect,unemployment held fixed|effect|1}} points.

![Negative feelings and social support in the same countries every year. Bands are 95% confidence intervals for the average country.](figures/fig2_shared_trend.png){#fig:tide}

Suicide moved the other way. At the same income it fell by {{shared_trend:log_suicide,all|effect|1|abs}}% per ten years. So the world has fewer suicides and more daily distress at the same time, and one should not be used as a stand-in for the other.

To see the balance, compare the two sizes. In this model a doubling of income goes with {{shared_trend:negative_affect,all|income_effect|1}} points of negative feelings, about the same size as the rise over ten years. Very few countries double their income in ten years.

## Who carries the rise

We grouped countries by public services (public health spending and control of corruption) and social support in the years up to 2010, and then looked at what changed. Negative feelings rose by {{groups:negative_affect,Weak services; weak ties|change_per_decade|1}} points per ten years in the {{groups:negative_affect,Weak services; weak ties|countries|0}} countries that started weak on both. The change was {{groups:negative_affect,Weak services; strong ties|change_per_decade|1}} points in the {{groups:negative_affect,Weak services; strong ties|countries|0}} with weak services and strong ties, {{groups:negative_affect,Strong services; strong ties|change_per_decade|1}} in the {{groups:negative_affect,Strong services; strong ties|countries|0}} that started strong on both, and {{groups:negative_affect,Strong services; weak ties|change_per_decade|1}} in the {{groups:negative_affect,Strong services; weak ties|countries|0}} with strong services and weak ties. So the rise was largest where both were weak, but the groups do not show which of the two matters. The two mixed groups are small.

A regression did not settle this. With income growth, starting income, starting level and region held fixed, stronger starting ties went with a smaller rise ({{who_carries_it:negative_affect,with income; start level and region,ties|effect|1}} points per standard deviation, CI {{who_carries_it:negative_affect,with income; start level and region,ties|ci|1}}) and services did not. In a simpler model with income only, the result for ties was not clear ($p$ = {{who_carries_it:negative_affect,with income,ties|p|2}}).

## Which kinds of strain matter

Unemployment was the clearest strain (@tbl:strain). At the same income, a typical rise in unemployment went with worse results on four of five outcomes. The four links remained when we used the national survey figures instead of the World Bank series. The one with suicide was then weaker ($p$ = {{strain_surveyed:log_suicide|p|3}}). A rise in house prices relative to income went with lower life satisfaction and lower social support. Household debt and income inequality showed no clear link with any outcome. Wealth concentration went with slightly fewer negative feelings, which we did not expect. Wealth shares are heavily estimated in many countries, so we do not read much into it.

We also put income, unemployment, debt, house prices and wealth concentration in one model. Only {{strain_joint:negative_affect,unemployment|countries|0}} countries, most of them rich, have all of these data. Higher unemployment still went with more suicide, lower life satisfaction and more negative feelings. House prices were no longer clear. Higher household debt went with slightly more social support and slightly fewer negative feelings, so we find no sign that debt itself goes with worse outcomes.

{{TABLE strain}}

## Conflict and food prices explain little

@tbl:causes shows the links. Years with more conflict had more negative feelings ({{causes_links:negative_affect,conflict|effect|2}} points, CI {{causes_links:negative_affect,conflict|ci|2}}), and the size was the same within regions ({{causes_links:negative_affect,conflict|region_effect|2}}, CI {{causes_links:negative_affect,conflict|region|2}}). But it did not pass our correction for ten tests ($q$ = {{causes_links:negative_affect,conflict|q|3}}), so by our own rule it is not clear. It also depends on Syria. Without Syria it was {{causes_added_later:conflict,without Syria|effect|2}} (CI {{causes_added_later:conflict,without Syria|ci|2}}). Next year's conflict showed no link with this year's feelings ({{causes_checks:conflict,false test: next year's value; this year held fixed|effect|2}}, CI {{causes_checks:conflict,false test: next year's value; this year held fixed|ci|2}}), as we would expect.

Years with faster food price rises had lower life satisfaction ({{causes_links:life_satisfaction,food_rise|effect|2}} points, CI {{causes_links:life_satisfaction,food_rise|ci|2}}, $q$ = {{causes_links:life_satisfaction,food_rise|q|3}}). This was the only link that passed the rule in our plan. Two tests that we added later do not support it. Next year's food prices also went with this year's life satisfaction ({{causes_added_later:food_rise,false test: next year's value; this year held fixed|effect|2}}, CI {{causes_added_later:food_rise,false test: next year's value; this year held fixed|ci|2}}), which a true effect of prices should not show. And the link disappeared without the six countries that had an extreme price rise ({{causes_added_later:food_rise,without countries that had a rise above 50|effect|2}}, CI {{causes_added_later:food_rise,without countries that had a rise above 50|ci|2}}). So it likely reflects wider economic crises in a few countries. The link between food prices and negative feelings was not clear.

{{TABLE causes}}

The two measures explain little of the rise. In the same rows, the rise in negative feelings was {{causes_explained:all,both|rise_before|1}} points per ten years, and {{causes_explained:all,both|rise_after|1}} with both held fixed. Together they account for {{causes_explained:all,both|share|0|pct}}% of it. The range for the difference is {{causes_explained:all,both|ci|2}} points, so the true share could be zero or as much as about a quarter. For conflict alone the difference was {{causes_explained:all,conflict|explained|2}} points, and its range starts at the edge of zero ({{causes_explained:all,conflict|ci|2}}). The share for both was {{causes_explained:low and lower middle income,both|share|0|pct}}% in low and lower middle income countries and {{causes_explained:Sub-Saharan Africa,both|share|0|pct}}% in Sub-Saharan Africa.

War also stops surveys. Years with more than ten conflict deaths per 100,000 people have a survey in {{causes_coverage:all,True|share|0|pct}}% of cases, against {{causes_coverage:all,False|share|0|pct}}% in other years, or {{causes_coverage:surveyed at least once,False|share|0|pct}}% if we count only countries that were ever surveyed. The worst years are often missing, so the true link with conflict may be larger.

## The same people feel worse when money gets harder

@tbl:people and @fig:people show the results. People who moved into money difficulty had a rise in distress of {{people_links:money_worse|effect|2}} points (CI {{people_links:money_worse|ci|2}}) compared with people who were not in difficulty in either round. People who moved out had a fall of {{people_links:money_better|effect|2|abs}} points (CI {{people_links:money_better|ci|2}}) compared with people who stayed in it. The direction was the same in all {{people_links:money_worse|countries|0}} places. Losing a job went with a rise of {{people_links:job_lost|effect|2}} points and a fall in support with a rise of {{people_links:support_fell|effect|2}}. Finding a job was not clear.

{{TABLE people}}

![Change in distress after a change in money difficulty, by country. Countries are ordered by income per person. Lines are 95% confidence intervals.](figures/fig5_same_people.png){#fig:people width=85%}

The size is modest. Moving into money difficulty is about {{people_links:money_worse|share_of_spread|0|pct}}% of the usual spread of distress between people in a country. The share of people with a score of 6 or more, a common sign of a problem, rose by {{people_checks:money_worse,score of 6 or more; percentage points|effect|1}} percentage points. The money and support results passed every check in the plan. Job loss passed too, but it is weaker. It was {{people_added_later:job_lost,only countries with at least 100 people in each group|effect|2}} (CI {{people_added_later:job_lost,only countries with at least 100 people in each group|ci|2}}) in the {{people_added_later:job_lost,only countries with at least 100 people in each group|countries|0}} countries with at least 100 people in each group.

Several tests limit what we can claim. Some of them we added after an independent check.

- **It can run both ways.** Among people not in difficulty at first, those with one standard deviation more distress were {{people_other_way:starting distress and a later move into money difficulty; percentage points per standard deviation|effect|1}} percentage points more likely to be in difficulty later. People who later moved into difficulty already started {{people_added_later:money_worse,distress in the first round; before the change|effect|2}} points higher.
- **Mood can colour the answers.** A person who feels low may also rate their income as worse. When people moved into difficulty, they also said that fewer people can be trusted ({{people_added_later:money_worse,trust in people as the outcome; share of its usual spread|effect|2}} standard deviations). Household income brackets depend less on mood. A fall in bracket went with {{people_checks:bracket,income bracket went down|effect|2}} points more distress (CI {{people_checks:bracket,income bracket went down|ci|2}}), and with {{people_added_later:bracket,income bracket went down; same money rating|effect|2}} (CI {{people_added_later:bracket,income bracket went down; same money rating|ci|2}}) among people whose money rating did not change. So the link is real but much smaller with this measure.
- **We cannot compare rich and poor countries.** The links did not clearly differ by income per person (all $q$ above 0.18). But answers repeat less well in poorer countries. The correlation between a person's two distress scores is {{people_sample:NGA|repeat|2}} in Nigeria and {{people_sample:GBR|repeat|2}} in the United Kingdom, and noisy answers hide real links. So the links in poorer countries may be larger than we can see.

## Checks

The main results did not depend on one country. Leaving out each country in turn kept the suicide effect between {{checks:log_suicide,leave one country out|low|1}}% and {{checks:log_suicide,leave one country out|high|1}}%. Results were similar before 2020, with Maddison income data [@Bolt_2024], and without very small countries. They also held in a harder test that compares each country only with others in its region in the same year: suicide {{checks:log_suicide,region by year effects|effect|1}}% (CI {{checks:log_suicide,region by year effects|ci|1}}), life satisfaction {{checks:life_satisfaction,region by year effects|effect|2}} (CI {{checks:life_satisfaction,region by year effects|ci|2}}), social support {{checks:social_support,region by year effects|effect|1}} (CI {{checks:social_support,region by year effects|ci|1}}) and negative feelings {{checks:negative_affect,region by year effects|effect|1}} (CI {{checks:negative_affect,region by year effects|ci|1}}). There was one exception. With Maddison data the fall in trust became significant on its own ({{checks:trust,maddison|effect|1}} points, CI {{checks:trust,maddison|ci|1}}), so a cost of growth for trust is possible.

Three checks were weaker, all for suicide. With registered deaths in place of WHO estimates, the effect had the same sign but was uncertain ({{checks:log_suicide,registered deaths; 2000 on|effect|1}}%, CI {{checks:log_suicide,registered deaths; 2000 on|ci|1}}; {{checks:log_suicide,registered deaths; 2000 on|countries|0}} countries). We also split the WHO estimates by whether a country has reported any death records since 2000. The effect was {{checks:log_suicide,countries with death records|effect|1}}% (CI {{checks:log_suicide,countries with death records|ci|1}}) in the {{checks:log_suicide,countries with death records|countries|0}} countries that have, and {{checks:log_suicide,countries without death records|effect|1}}% (CI {{checks:log_suicide,countries without death records|ci|1}}) in the {{checks:log_suicide,countries without death records|countries|0}} that have not. The two sizes are close, but only the second is clear. When we kept only the country-years with death records, the WHO estimates gave {{checks:log_suicide,WHO estimates; same countries as registered|effect|1}}% (CI {{checks:log_suicide,WHO estimates; same countries as registered|ci|1}}). Estimates for countries without records rest on models. If those models use income, part of the link could be built in, and we could not rule this out. Last, when each country had its own trend line, the effect fell to {{own_trends:log_suicide|effect|1}}% (CI {{own_trends:log_suicide|ci|1}}). The same hard test left the other links in place: life satisfaction {{own_trends:life_satisfaction|effect|2}}, social support {{own_trends:social_support|effect|1}} and negative feelings {{own_trends:negative_affect|effect|1}}.

Earlier work found that wellbeing reacts more to recessions than to growth [@De_Neve_2018]. Our estimates point the same way. A 10% loss of income went with {{good_and_bad_years:negative_affect,loss|effect|1}} points more negative feelings, and a 10% gain with {{good_and_bad_years:negative_affect,gain|effect|1|abs}} points fewer. But the difference between the two was not significant ($p$ = {{good_and_bad_years:negative_affect,loss|p_equal_and_opposite|2}}).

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
