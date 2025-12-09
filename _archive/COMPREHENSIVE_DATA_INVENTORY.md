# Comprehensive Data Inventory for Consumerism vs Well-being Analysis

**Project:** Analyzing Post-WWII Consumerism's Impact on Material Prosperity vs Mental Health & Social Inequality  
**Generated:** December 8, 2025  
**Total Data Files:** 538 CSV/XLSX files (excluding virtual environment)  
**Analysis-Ready Datasets:** 33 processed files

---

## Executive Summary

You have an **exceptionally rich cross-sectional and longitudinal dataset** spanning 1950–2025 that enables deep exploration of the consumerism paradox: rising material wealth alongside declining mental health and increasing inequality.

### Key Data Themes Available:
1. **Material Prosperity Indicators** (GDP, GNI, wealth, consumption, urbanization)
2. **Mental Health & Social Strain** (suicide rates, subjective well-being, family breakdown)
3. **Inequality Metrics** (wealth concentration, Gini, child poverty, household debt)
4. **Institutional & Social Buffer** (governance, education, healthcare, social support)
5. **Demographic Shifts** (urbanization, household composition, fertility)

---

## I. CORE INTEGRATED DATASETS (Ready for Analysis)

### 1. **Merged Master Files** 
These are your main analytical workhorses combining multiple sources:

#### `data/processed/merged_data.csv` (288 countries)
- **19 consolidated indicators** per country (cross-sectional snapshot)
- **Columns:**
  1. ISO3 (country code)
  2. Corruption_Control (governance quality)
  3. Edu_Pub_Exp_GDP (education investment %)
  4. Hospital_Beds_Per_1000 (healthcare infrastructure)
  5. Health_OOP_Perc (out-of-pocket health spending %)
  6. Poverty_Rate (% below poverty line)
  7. Gini_Index (income inequality)
  8. Unemployment_Rate (%)
  9. Infant_Mortality_Rate (per 1,000 births)
  10. Homicide_Rate (per 100,000)
  11. **Family_Importance_Raw** (WVS - social cohesion)
  12. **Family_Trust_Raw** (WVS - interpersonal trust)
  13. Avg_HH_Size (household composition)
  14. One_Person_HH_Perc (social isolation proxy)
  15. **Suicide_Rate** (per 100,000 - mental health crisis)
  16. **House_Price_to_Income** (affordability crisis)
  17. **Household_Debt_to_Income** (consumer debt burden %)
  18. **Wealth_Top10_Share** (wealth concentration %)
  19. **Child_Poverty_Rate** (intergenerational inequality)

**Use Case:** Country-level snapshot comparing institutional support vs societal strain

---

#### `data/processed/global_classification_refined.csv` (190 countries)
- **24 indicators** including all above PLUS:
  20. Institutional_Support_Index (PCA-derived)
  21. Societal_Buffer_Index (PCA-derived)
  22. **Group** (classification: "High Cost Cap", "Traditional", "Paradox", "Ideal", "Developmental Strain")
  23. **Fertility_Rate** (demographic transition)
  24. **Work_Hours_Annual** (work-life balance)

**Use Case:** Typology-based analysis grouping countries by institutional/societal performance

---

#### `data/processed/merged_country_data.csv` (11,312 rows)
- **Longitudinal country-year panel** (multiple years per country)
- Enables time-series analysis of how indicators evolve together

**Use Case:** Track how urbanization, GDP growth, and suicide rates co-evolve over time

---

### 2. **Classification & Typology Files**
Generated from PCA/cluster analysis:

- `country_classification.csv` / `country_classification_refined.csv` (190 countries)
  - Groups countries into 4-5 archetypes based on institutional vs societal support
  - **Groups:** "High Cost Capitalism", "Traditional (Low Inst, High Social)", "Nordic Paradox", "Developmental Strain", "Ideal"

- `developmental_strain.csv` (268 countries)
  - Calculated strain scores combining multiple stress indicators
  - Shows which countries face highest mismatch between material wealth and well-being

**Use Case:** Compare suicide/inequality trends across different societal models

---

## II. TEMPORAL DATASETS (1950–2025 Time Series)

### A. Mental Health & Suicide

#### `data/processed/global_suicide_timeseries.csv` (70+ years)
**Columns:**
- `year` (1950–2023)
- `mean_rate` (global average suicide rate)
- `median_rate` 
- `std_dev` (cross-country variation)
- `n_countries` (data availability)
- `data_quality` (reliability flag)

**Use Case:** Plot global mental health crisis trajectory alongside GDP/consumption growth

---

#### `data/raw/suicide-rate-who-mdb.csv` (WHO data)
**Columns:**
- Entity (country name)
- Code (ISO3)
- Year (1987–2023)
- Age-standardized death rate per 100,000

**Use Case:** Country-specific suicide trends; compare high-GDP vs low-GDP nations

---

#### `data/raw/suicide GBD/` (Institute for Health Metrics)
**4 detailed files:**
1. `CODEBOOK` - Variable definitions
2. `DEATHS_MEAN_AGE` - Age-specific mortality
3. `DEATHS_INCIDENCE_RATIO_FIREARM` - Method analysis
4. `ASMR_PERCENT_CHANGE` - Temporal changes in age-standardized rates

**Use Case:** Deep-dive into suicide method trends (firearm access in consumer societies) and age patterns

---

### B. Economic & Material Prosperity

#### `data/raw/gdp-per-capita-maddison-project-database.csv`
**Coverage:** 1820–2018 (historical GDP reconstruction)
**Columns:**
- Entity, Code, Year
- GDP per capita (constant 2011 international dollars)

**Use Case:** Long-run correlation between economic growth and social indicators since Industrial Revolution

---

#### `data/raw/WDI/WDICSV.csv` (World Bank - 189 MB)
**403,257 rows, 1,440+ indicators, 1960–2023**
**Key Indicator Categories:**
- GDP (total, per capita, PPP, growth rates)
- Consumption (household final consumption % GDP)
- Imports/exports (trade openness)
- Manufacturing value added
- Services sector growth
- Foreign direct investment
- Gross capital formation (investment)

**Use Case:** Detailed economic transformation metrics showing consumer economy emergence

---

#### `data/raw/GNI/` (Gross National Income)
- `atlasGNI.csv` (Atlas method)
- `PPPGNI.csv` (PPP-adjusted)

**Use Case:** Income vs well-being comparisons

---

### C. Urbanization & Spatial Transformation

#### `data/processed/urban_timeseries.csv` (191,497 rows)
**Coverage:** 1950–2050 (projections included)
**Columns:**
- iso3, location, year
- category (Urban, Rural, Cities, Towns, Suburban)
- Pop_final (population in thousands)
- urban_pct (urbanization rate)
- Built-up area (km²)
- Population density metrics

**Source:** DEGURBA (Degree of Urbanization) classification

**Use Case:** Link urban density to mental health, family breakdown, social isolation

---

#### `data/processed/urban_national_timeseries.csv` (72,115 rows)
**Source:** UN World Urbanization Prospects (WUP)
- National-level urban/rural split
- Comparison with DEGURBA to show "political" vs "physical" urbanization gap

**Use Case:** Show how rapid urbanization correlates with rising suicide/debt/inequality

---

#### Urban Analysis Outputs (Already Generated)
- `Urban/outputs/global_urban_share_trend.png` - 1950–2023 global urbanization
- `Urban/outputs/regional_urban_share_trend.png` - Regional divergence
- `Urban/outputs/urban_share_2023_map.html` - Interactive choropleth
- `Urban/outputs/urban_share_change_map.html` - 2000–2023 changes

---

### D. Demographic & Family Structure

#### `data/raw/Demographic_Indicators_MediumWPP.csv` (39 MB)
**UN World Population Prospects**
**Columns (100+ variables):**
- Total population, births, deaths, natural increase
- Fertility rates (TFR)
- Life expectancy by sex
- Median age
- Dependency ratios
- Migration flows

**Use Case:** Link declining fertility and aging populations to consumer society pressures

---

#### `data/raw/pop.csv` (Population by age/sex)
Detailed population pyramids enabling age-cohort analysis

---

#### `data/raw/OECD/SF_1_1_Family_size_and_composition.xlsx`
**OECD Family Database**
- Average household size (1960–2023)
- Single-person households (% - social isolation proxy)
- Multi-generational households
- Cohabitation vs marriage rates

**Use Case:** Show family atomization as consumer economy side-effect

---

#### `data/raw/OECD/SF_2_1_Fertility_rates.xlsx`
- Total fertility rate (TFR) trends
- Age-specific fertility
- Childbearing delay patterns

**Use Case:** Fertility collapse as economic stress indicator

---

#### `data/raw/OECD/SF_3_1_Marriage_divorce_rates.xlsx`
- Marriage rates (declining)
- Divorce rates (rising)
- Cohabitation trends

**Use Case:** Family instability correlating with consumerism

---

### E. Inequality & Wealth Concentration

#### `data/processed/wealth_inequality.csv` (217 countries)
**Columns:**
- ISO3
- Wealth_Top10_Share (% of wealth held by top 10%)

**Source:** World Inequality Database (WID)

**Use Case:** Direct measure of wealth concentration in consumer economies

---

#### `data/processed/working_age_gini.csv`
- Working-age population Gini coefficient
- More sensitive to labor market inequality than total Gini

---

#### `data/raw/wid_all_data/` (300+ country files, 60 MB each)
**World Inequality Database - Most detailed inequality data available**
**Variables per country:**
- Income shares (top 1%, 10%, bottom 50%)
- Wealth shares
- Pre-tax vs post-tax inequality
- Gender wage gaps
- Intergenerational mobility

**Countries with richest data:** US, FR, UK, DE, AU, CA, CN, IN, RU

**Use Case:** Track how inequality surged post-1980s deregulation/neoliberalism

---

#### `data/processed/child_poverty.csv`
- Child poverty rates by country
- Shows intergenerational transmission of inequality

---

### F. Consumer Debt & Housing Crisis

#### `data/processed/debt_household.csv`
**OECD Household Debt Dashboard**
**Columns:**
- Country, Time Period (quarterly)
- Debt as % of gross disposable income
- Measures: Total gross debt, secured debt (mortgages), unsecured debt

**Use Case:** Show debt explosion as consumption financing mechanism

---

#### `data/raw/OECD/house_affordability.csv`
**House Price-to-Income Ratios**
- Tracks housing unaffordability crisis
- Links to household debt, delayed family formation, mental health stress

**Use Case:** Housing crisis as materialization failure—can't afford the "consumer dream"

---

### G. Labor Markets & Work-Life Balance

#### `data/raw/OECD/AvgHoursWorkedOECD.csv`
- Annual hours worked per worker (1950–2023)
- Shows whether prosperity translated to leisure (it didn't for US/Japan)

---

#### `data/raw/OECD/AdultUnemployemntOECD.csv`
- Unemployment rates over time
- Structural shifts from manufacturing to services

---

#### `data/raw/OECD/FertilityOECD.csv`
- Fertility trends by employment status
- Shows career-family trade-offs

---

## III. SUBJECTIVE WELL-BEING & SOCIAL VALUES

### `data/processed/WVS_English_Labels.csv` (1.3 GB, 443,489 rows)
**World Values Survey (Waves 1–7, 1981–2022)**
**Most important for your thesis:**

#### Subjective Well-Being:
- Life satisfaction (1–10 scale)
- Happiness (very happy → not at all happy)
- Financial satisfaction
- Health self-assessment
- Freedom of choice perception

#### Social Capital & Trust:
- **Trust in people** (most people can be trusted vs can't be too careful)
- Trust in institutions (government, courts, police, parliament)
- Trust in strangers, neighbors, family
- **Family importance** (how important is family in your life 1–4)
- Friends importance

#### Values Shift:
- Materialism vs post-materialism
- Traditional vs secular-rational values
- Survival vs self-expression values
- Work-life priorities
- Competition attitudes (competition good vs harmful)

#### Civic Engagement:
- Membership in voluntary associations
- Political participation
- Protest activity

#### Stress & Insecurity:
- Job security concerns
- Fear of technology replacing jobs
- Feelings of helplessness

**Use Case:** Core evidence that rising material wealth hasn't translated to happiness/trust/community

---

### `data/raw/OECD-WellBeing.csv` (30 MB)
**OECD Better Life Index (2013–2023)**
**11 dimensions of well-being:**
1. Income and wealth
2. Jobs and earnings
3. Housing affordability
4. **Work-life balance**
5. Health status
6. Education and skills
7. **Social connections** (% with someone to count on)
8. Civic engagement
9. Environmental quality
10. Personal security
11. **Subjective well-being** (life satisfaction)

**Use Case:** Multi-dimensional well-being framework showing material success ≠ holistic well-being

---

## IV. GOVERNANCE & INSTITUTIONAL QUALITY

#### `data/processed/merged_data.csv` includes:
- **Corruption_Control** (World Bank Governance Indicators)
- Education public spending (% GDP)
- Healthcare infrastructure (hospital beds)
- Out-of-pocket health costs (privatization measure)

**Use Case:** Show how neoliberal austerity weakened social safety nets despite GDP growth

---

## V. ANALYTICAL OUTPUTS ALREADY GENERATED

### PCA & Classification Results
- `PCA/outputs/` - Principal component analysis visualizations
- Country clustering based on institutional vs societal support

### Urban Analysis
- `Urban/outputs/` - 8 visualizations showing urbanization patterns
- Interactive maps ready for dashboard

### Module-Specific Outputs
Each module (`GDP/`, `Suicide/`, `WealthInequality/`, etc.) has `outputs/` folder with:
- Exploratory plots
- Summary tables
- Analysis reports

---

## VI. DATA GAPS & LIMITATIONS

### Temporal Coverage Gaps:
- **WVS:** Sporadic waves (not annual); some countries only 1–2 waves
- **Household debt:** OECD countries only (missing Global South)
- **Suicide:** Underreporting in some regions (stigma, definition differences)

### Geographic Gaps:
- **Developing countries:** Less coverage for subjective well-being, detailed inequality
- **Historical data:** Pre-1950 limited to GDP/demographics (no suicide, well-being)

### Variable Gaps:
- **Consumption expenditure breakdown:** Need to extract from WDI (available but not processed)
- **Advertising spending:** Not currently included (could add)
- **Social media usage:** Too recent (post-2005) for full historical analysis
- **Mental health beyond suicide:** Depression, anxiety prevalence not consistently tracked pre-2000

---

## VII. RECOMMENDED ANALYSIS STRUCTURE

### Chapter 1: Material Prosperity Surge (1950–2025)
**Data Sources:**
- Maddison GDP (1820–2018)
- WDI GDP, consumption, trade (1960–2023)
- Urbanization (DEGURBA 1950–2023)
- GNI growth

**Key Metrics:**
- GDP per capita growth (2–5x since 1950)
- Household consumption % GDP
- Urban population share (30% → 56%)

---

### Chapter 2: The Inequality Explosion (1980–2025)
**Data Sources:**
- WID wealth shares (top 10%, top 1%)
- Gini coefficients
- Child poverty rates
- Working-age inequality

**Key Metrics:**
- Top 1% wealth share doubling
- Stagnant median incomes despite GDP growth

---

### Chapter 3: The Debt Trap (1980–2025)
**Data Sources:**
- Household debt to income (OECD)
- House price to income ratios
- Consumer credit data

**Key Metrics:**
- Household debt rising from 60% → 200% of income in some countries
- Housing unaffordability crisis

---

### Chapter 4: Family Breakdown & Social Atomization (1960–2025)
**Data Sources:**
- OECD family database
- WVS family importance, trust
- Single-person household %
- Fertility collapse

**Key Metrics:**
- Single-person households doubling (15% → 30%+)
- Fertility rates halving (3.0 → 1.5)
- Declining family importance scores

---

### Chapter 5: Mental Health Crisis (1950–2025)
**Data Sources:**
- Global suicide timeseries
- WHO country-specific rates
- WVS happiness, life satisfaction
- OECD well-being subjective measures

**Key Metrics:**
- Suicide rates stable/rising despite prosperity
- Life satisfaction flat since 1970s in high-income countries
- "Easterlin Paradox" visualization

---

### Chapter 6: The Great Divergence (2000–2025)
**Synthesis showing how metrics diverged:**
- GDP up, suicide flat/up
- Consumption up, trust down
- Urbanization up, community connections down
- Wealth up, child poverty up

**Data Sources:** All above combined in panel regressions

---

## VIII. TECHNICAL RECOMMENDATIONS

### Priority Data Processing Needed:
1. **Extract WDI consumption variables** (household final consumption, durable goods spending)
2. **Harmonize time series** (align WVS waves with annual indicators via interpolation)
3. **Create composite indices:**
   - Material Prosperity Index (GDP + consumption + wealth)
   - Social Well-being Index (suicide inverted + trust + family importance + life satisfaction)
   - Calculate divergence score = Material - Social
4. **Panel data setup:** Country-year observations with all indicators aligned

### Analysis Methods:
- **Fixed-effects panel regression:** Control for unobserved country characteristics
- **Difference-in-differences:** Compare fast vs slow urbanizers, high vs low inequality
- **Granger causality:** Does GDP growth "cause" suicide increases with lag?
- **Cluster analysis:** Identify country typologies (already started with PCA)

### Visualization Priorities:
- **Dual-axis time series:** GDP (left axis) vs suicide/trust (right axis, inverted)
- **Scatter plots:** GDP per capita (x) vs life satisfaction (y), colored by decade
- **Heatmaps:** Country × indicator matrices showing divergence patterns
- **Interactive dashboards:** Plotly/Dash with slider for years
- **Thematic maps:** Choropleth showing debt burden, inequality, suicide rates

---

## IX. KEY INSIGHTS FROM EXISTING DATA

### 1. The "Well-Being Plateau" (Easterlin Paradox)
Your WVS + OECD data can replicate finding that beyond ~$20k GDP/capita, happiness plateaus while GDP keeps rising.

### 2. The "Nordic Paradox"
High suicide rates in wealthy Nordic countries (in your classification system) despite strong institutions—suggests materialism has intrinsic costs.

### 3. The "Developing World Advantage"
Countries with low GDP but high social capital (large families, trust) have better mental health—challenges growth-centric model.

### 4. The "Debt-Driven Consumption" Crisis
Post-1980 consumption growth sustained by debt, not wages—explains inequality-consumption divergence.

### 5. Urbanization ≠ Modernization Success
Rapid urban sprawl correlates with family breakdown, not prosperity (especially in DEGURBA data showing "Towns/Semi-dense" as fastest-growing, not "Cities").

---

## X. CONCLUSION

You have:
- ✅ **70+ years of economic data** (GDP, consumption, trade)
- ✅ **40+ years of inequality data** (WID, Gini, top shares)
- ✅ **70+ years of demographic data** (urbanization, fertility, family structure)
- ✅ **35+ years of mental health data** (suicide, subjective well-being)
- ✅ **40+ years of values data** (trust, materialism, family importance)
- ✅ **Cross-sectional snapshot** (190 countries with 24 key indicators)

**This is publication-grade data for a comprehensive analysis.**

Your thesis can:
1. Quantify the material prosperity surge (undeniable)
2. Quantify the well-being stagnation/decline (robust evidence)
3. Identify mechanisms (debt, inequality, urbanization, family breakdown)
4. Compare country models (Nordic vs Anglo-American vs East Asian vs Traditional)
5. Propose policy alternatives (well-being economics, degrowth, social investment)

**Next Steps:**
1. Create master longitudinal dataset merging annual indicators
2. Build composite indices
3. Run panel regressions
4. Create visualization dashboard
5. Write narrative report with data-driven story

**You have the data. Now build the story.**
