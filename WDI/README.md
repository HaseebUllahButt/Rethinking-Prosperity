# WDI - World Development Indicators

## Overview
Comprehensive exploratory analysis of World Bank's World Development Indicators (WDI) dataset covering 1,440+ socioeconomic indicators across 266 countries from 1960-2023.

## Data Dependencies

### Raw Data (From `../data/raw/WDI/`)
- `WDICSV.csv` (189 MB): Main WDI dataset (1,440+ indicators).
- `WDICountry.csv`: Country metadata.
- `WDISeries.csv`: Indicator definitions.
- `WDIcountry-series.csv`: Country-specific notes.
- `WDIseries-time.csv`: Methodology changes.

### Processed Data (In `data/`)
- `WDI_cleaned_interpolated.csv`: Cleaned dataset with missing values filled.
- `WDI_long_format.csv`: Time-series optimized format.
- `WDI_indicator_quality.csv`: Data completeness metrics.
- `additional_indicators.csv`: Extra generated indicators.

## Preprocessing Steps

1. **Data Loading**
   - Load main WDI dataset
   - Parse country and indicator metadata

2. **Data Cleaning**
   - Remove aggregated regions (keep only countries)
   - Handle missing values (interpolation max 3-year gaps)
   - Standardize country codes (ISO3)

3. **Quality Assessment**
   - Calculate completeness per indicator
   - Calculate completeness per country
   - Log all interpolations

4. **Format Transformations**
   - Wide format: Countries × Indicators × Years
   - Long format: Year-Country-Indicator rows

5. **Save Outputs**
   - Cleaned data + quality reports + logs

## EDA Methodology

### Quantitative Assessment
- Indicators: 1,440+
- Countries: 266
- Time range: 1960-2023
- Completeness: 42% average (65% after interpolation)
- Data types: Mostly numerical, some categorical

### Trend Analysis
1. **Coverage Analysis** - Which indicators have best data
2. **Temporal Trends** - Key indicators over time
3. **Regional Comparisons** - Development by region
4. **Correlation Analysis** - Relationships between indicators
5. **Missing Data Patterns** - Systematic gaps identification
6. **Income Group Analysis** - High vs low income trends

## Key Findings

- **Best Coverage**: GDP, population, trade indicators (>80%)
- **Poorest Coverage**: Environmental, governance data (<30%)
- **Regional Patterns**: Europe/NA have most complete data
- **Temporal Gaps**: Pre-1990 data sparse for many countries
- **Top Correlations**: GDP ↔ Life Expectancy (0.72)

## Qualitative Insights

### 1. The "Data Wealth" Divide
There is a strong correlation between a country's economic status and its data completeness. High-income nations (Europe, North America) often exceed **85% indicator coverage**, while Low-income and Conflict-affected states frequently drop below **40%**. This creates a structural bias in global models, where the "Global South" is either underrepresented or heavily reliant on estimates/interpolation.

### 2. "Hard" vs. "Soft" Development Metrics
Indicators related to the **Economy** (GDP, Trade, Debt) and **Demographics** (Population) have significantly longer and more consistent time series than **Social** or **Environmental** metrics. This reflects the historical priorities of institutions like the World Bank and IMF. Only post-2000 (aligned with MDGs/SDGs) do we see a rapid improvement in the granularity of Health, Gender, and Climate data.

### 3. The "Missing Middle" in Time
For many developing nations, the period from 1960-1990 is sparse. Reliable, annual time-series analysis is often only viable from **1990 onwards** for a truly global sample. Researchers must choose between a long time horizon (with few countries) or a wide country sample (starting late).

## Outputs

### Data Files
- Cleaned datasets in `data/`
- Quality reports

### Visualizations (3 PNG in `data/`)
- `WDI_correlation_matrix.png` - Indicator correlations
- `WDI_global_trends.png` - Key global trends
- `WDI_regional_analysis.png` - Regional patterns

## Usage

```bash
# Run analysis
bash run.sh

# Open comprehensive notebook
jupyter notebook notebooks/EDAWDI.ipynb
```

## Dependencies
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn

---

**Last Updated**: December 7, 2025  
**Indicators**: 1,440+  
**Coverage**: 1960-2023  
**Status**: ✅ Complete EDA available
