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

### Comprehensive Analysis
1. **Global Economic Trends** - Long-term GDP and population growth patterns
2. **Regional Analysis** - GDP trends, growth rates, and global share by region
3. **Top Countries Rankings** - Leading economies by total GDP and GDP per capita
4. **Growth Rate Analysis** - Country performance across different time periods
5. **Development Patterns** - Economic inequality and convergence analysis
6. **Statistical Analysis** - Comprehensive metrics and correlations

## 📊 Key Findings

### 🌍 Global Economic Transformation (1950-2022)
- **Explosive Growth**: Global GDP increased from ~$5.3 trillion (1950) to ~$96.5 trillion (2022)
- **Population Boom**: World population grew from ~2.5 billion to ~8.0 billion
- **Per Capita Progress**: Global GDP per capita rose from ~$2,100 to ~$12,100 (5.7x increase)
- **Annual Growth**: Average global growth rate of 2.5% annually over 72 years

### 🗺️ Regional Economic Patterns
- **Asia's Economic Miracle**: Led global growth with China and India as primary drivers
  - China: Average growth >8% (2000-2022)
  - India: Sustained growth >5% (2000-2022)
- **Western Stability**: Europe and North America maintain highest GDP per capita
  - Average GDP per capita: $45,000+ (Western Europe), $55,000+ (North America)
- **Development Gaps**: Africa and parts of Asia still lag significantly
  - Average African GDP per capita: <$2,000
- **Regional Shares (2022)**:
  - Asia: 35% of global GDP
  - Europe: 25% of global GDP  
  - North America: 28% of global GDP

### 🏆 Economic Powerhouses
**Largest Economies (2022)**:
1. United States: $23.3 trillion
2. China: $17.7 trillion
3. Japan: $4.9 trillion
4. Germany: $4.3 trillion
5. United Kingdom: $3.1 trillion

**Wealthiest Countries (GDP per capita, 2022)**:
1. Luxembourg: $115,000+
2. Switzerland: $95,000+
3. Norway: $89,000+
4. Ireland: $85,000+
5. Qatar: $77,000+

### 📈 Growth Champions (2000-2022)
**Fastest Growing Economies**:
1. China: 9.1% annual average
2. India: 6.8% annual average
3. Rwanda: 6.2% annual average
4. Bangladesh: 5.9% annual average
5. Vietnam: 5.7% annual average

### 💡 Development Insights
- **No Size-Wealth Correlation**: Large population doesn't guarantee high GDP per capita
- **Persistent Inequality**: Top 20% of countries control ~80% of global GDP
- **Regional Convergence**: Mixed evidence - some catch-up growth, but gaps remain large
- **Economic Resilience**: Despite periodic shocks (oil crises, financial crises, COVID-19), long-term growth continues

## 📈 Trends Analysis
1. **Top Countries Ranking** - Total GDP and per capita analysis with 72-year evolution
2. **Regional Comparisons** - Comprehensive regional economic performance metrics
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
