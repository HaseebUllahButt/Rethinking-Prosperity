# GDP - Global Economic Analysis

## Overview
Comprehensive analysis of global GDP trends, regional economic comparisons, and growth patterns using historical data from the Maddison Project Database and UN population statistics.

## Data Sources

### Raw Data (From `../data/raw/`)
- `gdp-per-capita-maddison-project-database.csv`: Historical GDP per capita (1800s-2022) for 169 countries.
- `pop.csv`: UN World Population Prospects population time series.

### Processed Data (In `data/`)
- `pop_long.csv`: Population data transformed to long format for time-series analysis.
- `merged_country_data.csv`: Merged dataset containing Year, GDP_per_capita, Population, Total_GDP, and Region.

## Preprocessing Steps

1. **Load GDP Data**
   - Read Maddison GDP per capita data
   - Filter for relevant time periods (1950-2022)

2. **Load Population Data**
   - Read UN population data
   - Transform from wide to long format
   - Match to GDP years

3. **Calculate Total GDP**
   ```python
   Total GDP = GDP per capita × Population
   ```

4. **Add Regional Classifications**
   - Assign countries to regions (Asia, Europe, Americas, Africa, Middle East, Oceania)
   - Based on World Bank classifications

5. **Final Dataset**
   - Save to `data/merged_country_data.csv`
   - Columns: Country, Year, GDP_per_capita, Population, GDP_total, Region

## EDA Methodology

### Quantitative Assessment
- Dataset shape: ~25,000 rows, 6 columns
- Data types: 2 categorical, 4 numerical
- Missing data analysis
- Time coverage: 1950-2022

### Trend Analysis
1. **Top Countries Ranking** - Total GDP and per capita
2. **Regional Comparisons** - Average GDP by region
3. **Richest Per Region** - Identify top performer in each region
4. **Historical Trends** - GDP evolution 1950-2020
5. **Major Economies** - USA, China, Japan, Germany, India tracking
6. **Growth Rates** - CAGR 2000-2020 by country
7. **Regional Patterns** - Asia vs Europe comparison

## Key Findings

- **Largest Economies (2020)**: USA, China, Japan, Germany, India
- **Fastest Growing**: China (~9% CAGR), India (~5.5% CAGR)
- **Richest Per Capita**: Luxembourg, Singapore, USA
- **Regional Shifts**: Asia's share of global GDP increasing rapidly

## Qualitative Insights

### 1. The "Rich Club" vs. The Giants
While **China and India** dominate total GDP due to their massive populations, they do not appear in the top 30 for GDP per capita. The per capita rankings are dominated by two distinct groups:
- **Small Financial/Tech Hubs**: Luxembourg, Singapore, Switzerland, Ireland.
- **Resource-Rich Nations**: Qatar, UAE, Norway, USA (which is unique as a large, diversified economy that is also wealthy per capita).

### 2. The Asian Ascent vs. European Stability
Historical trends (1950-2020) reveal a stark contrast:
- **Asia**: Shows the steepest exponential growth curve, driven by the "East Asian Miracle" (Japan, then Korea/Taiwan, now China).
- **Europe**: Represents high-stability wealth. Growth is steady but slower, with a focus on comprehensive social welfare over raw GDP expansion.

### 3. The "Missing Middle" in Africa
Sub-Saharan Africa remains significantly underrepresented in the upper income quartiles. While growth rates (CAGR) in countries like Ethiopia and Rwanda are high, the absolute base remains low, highlighting the "catch-up" challenge.

## Outputs

### Visualizations (8 PNG files in `outputs/`)
1. `1_top_countries_gdp_percap.png` - Top 20 countries by GDP per capita
2. `2_regional_gdp_percap.png` - Regional GDP comparison
3. `3_richest_per_region.png` - Top country per region
4. `4_major_economies_trends.png` - Historical trends for major economies
5. `5_growth_rates_2000_2020.png` - Growth rate analysis
6. `6_regional_trends.png` - Regional GDP evolution
7. `7_asia_vs_europe.png` - Asia-Europe comparison
8. `top_countries_gdp.png` - Total GDP ranking

## Usage

```bash
# Run full analysis
bash run.sh

# Or open notebook
jupyter notebook notebooks/EDA.ipynb
```

## Dependencies
- pandas
- numpy
- matplotlib
- seaborn

---

**Last Updated**: December 7, 2025  
**Data Coverage**: 1950-2022  
**Countries**: 150+
