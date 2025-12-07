# Suicide - Global Mental Health Trends

## Overview
Analysis of global suicide rates and mental health trends using data from the Global Burden of Disease (GBD) study and WHO Mental Health Database.

## Data Dependencies

### Raw Data (From `../data/raw/`)
- `suicide GBD/`: IHME Global Burden of Disease dataset (1990-2021).
- `suicide-rate-who-mdb.csv`: WHO Mental Health Database global rates.

### Processed Data (In `data/`)
- `global_suicide_timeseries.csv`: Cleaned time series of suicide rates standardizing GBD and WHO data.

## Preprocessing Steps

1. **Load IHME GBD Data**
   - Read suicide death counts
   - Parse age groups and sex categories
   - Extract age-standardized rates

2. **Load WHO Data**
   - Read suicide rates by country
   - Harmonize with GBD data

3. **Standardize Country Codes**
   - Use ISO3 codes
   - Map country names

4. **Calculate Metrics**
   - Age-Standardized Mortality Rate (ASMR)
   - Year-over-year percent changes
   - Regional aggregations

5. **Create Time Series**
   - Global and country-level trends
   - Save to `data/global_suicide_timeseries.csv`

## EDA Methodology

### Quantitative Assessment
- Time range: 1990-2021
- Countries: 204
- Age groups: 20+ categories
- Metrics: Deaths, rates, percent changes

### Trend Analysis
1. **Global Suicide Trends** - Worldwide rates 1990-2021
2. **Regional Patterns** - Which regions have highest rates
3. **Age and Gender Analysis** - Risk groups identification
4. **Method Analysis** - Firearm suicides vs other methods
5. **Country Comparisons** - Highest/lowest suicide rates
6. **Temporal Changes** - Countries with increasing/decreasing trends

## Key Findings

- **Highest Rates**: Lesotho, Guyana, South Korea (>20 per 100k)
- **Lowest Rates**: Antigua, Kuwait, Jordan (<3 per 100k)
- **Gender Gap**: Male suicide rate ~3x higher than female
- **Age Pattern**: Rates increase with age in most countries
- **Regional Trends**: Eastern Europe has highest rates
- **Improving**: Many Western countries show declining trends
- **Worsening**: Some Asian countries show increases

## Qualitative Insights

### 1. The Gender Paradox
Globally, a stark paradox exists: while women report higher rates of depression and suicide *attempts*, men die by suicide **3 to 4 times more often**. This is largely attributed to the lethality of chosen methods (firearms/hanging vs. poisoning) and lower help-seeking behaviors among men.

### 2. The Post-Soviet Trauma
Eastern Europe (Russia, Lithuania, Belarus) consistently exhibits the highest male suicide rates globally. This is historically linked to the rapid collapse of social safety nets in the 1990s ("Shock Therapy"), combined with high rates of alcoholism and economic dislocation.

### 3. The "Despair of the Elderly"
Contrary to the strong media focus on youth mental health, suicide rates in most nations (especially South Korea and rural China) **peak in the 70+ age bracket**. This "silent crisis" is driven by poverty, social isolation, and the breakdown of traditional multigenerational family structures.

## Outputs

Visualizations in `outputs/`:
- Global trend lines
- Regional comparison charts
- Age-gender heatmaps
- Country rankings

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

## Notes

⚠️ **Sensitive Data**: This dataset deals with mental health and suicide. Handle with care and respect.

---

**Last Updated**: December 7, 2025  
**Coverage**: 1990-2021  
**Countries**: 204
