# OECD - Wellbeing and Development Indicators

## Overview
Analysis of OECD wellbeing indicators, housing affordability, work-life balance, and family structure data for developed countries.

## Data Sources
Analysis of OECD wellbeing indicators, housing affordability, work-life balance, and family structure data for developed countries.

## Data Dependencies

### Raw Data (From `../data/raw/OECD/`)
- `OECD-WellBeing.csv`: Primary dataset containing indicators for housing, income, jobs, community, education, environment, civic engagement, health, life satisfaction, safety, and work-life balance.
- `house_affordability.csv` (16 MB) - Housing affordability metrics
- `AdultUnemployemntOECD.csv` (15 KB) - Unemployment by age
- `AvgHoursWorkedOECD.csv` (195 KB) - Working hours trends
- `FertilityOECD.csv` (185 KB) - Fertility rates
- `WEF_GCI.csv` (61 MB) - Global Competitiveness Index
- Family structure files (XLSX)

### Processed Data (In `data/`)
- `debt_household.csv`: Extracted household debt data.
- Note: Other analysis results are generated directly in the notebook from the raw data.

## Preprocessing Steps

1. **Load OECD Wellbeing Data**
   - Parse 30 MB wellbeing dataset
   - Extract key indicators

2. **Load Housing Data**
   - Process affordability metrics
   - Calculate price-to-income ratios

3. **Merge Datasets**
   - Combine wellbeing, housing, work metrics
   - Standardize country codes

4. **Calculate Composite Indicators**
   - Work-life balance score
   - Housing stress index
   - Overall wellbeing index

## EDA Methodology

### Quantitative Assessment
- Countries: 38 OECD members
- Time range: 1990-2023
- Indicators: 50+ wellbeing metrics
- Focus areas: Housing, work, family, health

### Trend Analysis
1. **Housing Affordability Crisis** - Price-to-income trends
2. **Work Hours Evolution** - Decreasing in Europe, stable in US/Asia
3. **Fertility Decline** - Below replacement in most OECD countries
4. **Household Debt** - Rising debt-to-income ratios
5. **Family Structure Changes** - Smaller households, more singles
6. **Wellbeing Rankings** - Which countries score highest

## Key Findings

- **Most Affordable Housing**: Finland, Belgium (price-to-income <4)
- **Least Affordable**: New Zealand, Canada (price-to-income >8)
- **Longest Work Hours**: Mexico, South Korea (>2,000 hrs/year)
- **Shortest Work Hours**: Germany, Netherlands (<1,400 hrs/year)
- **Highest Household Debt**: Denmark, Netherlands (>200% of income)
- **Best Overall Wellbeing**: Nordic countries, Switzerland

## Qualitative Insights

### 1. The "Anglo" Real Estate Disease
English-speaking democracies (Canada, New Zealand, Australia, UK) consistently rank worst in housing affordability (Price-to-Income ratios > 10). This reflects a structural model where housing is treated as a primary financial asset, unlike in Germany or Japan where policy suppresses appreciation to favor affordability.

### 2. The Work-Leisure Trade-off
There is a massive divergence in annual working hours between "Consumer" economies (USA, Korea: ~1,800+ hours) and "Leisure" economies (Germany, Netherlands: ~1,350 hours). European nations have effectively traded marginal GDP growth for significantly higher temporal welfare.

### 3. The "Debt-Welfare" Paradox
Counter-intuitively, countries with the most robust welfare states (Denmark, Netherlands) have the *highest* household debt ratios (>200%).
- **Reason**: Strong safety nets (free health/education) and secure pensions reduce the precautionary savings motive, allowing households to leverage heavily for housing without existential risk. In contrast, US households must save for emergencies, limiting safe leverage.

## Outputs

Visualizations in `outputs/`:
- Housing affordability rankings
- Work hours comparisons
- Fertility rate trends
- Wellbeing scorecards

## Usage

```bash
# Run analysis
bash run.sh

# Open notebook
jupyter notebook notebooks/EDA.ipynb
```

## Dependencies
- pandas
- numpy  
- matplotlib
- seaborn
- openpyxl (for Excel files)

---

**Last Updated**: December 7, 2025  
**Countries**: 38 OECD members  
**Indicators**: 50+ wellbeing metrics
