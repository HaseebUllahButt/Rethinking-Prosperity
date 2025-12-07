# WealthInequality - Global Inequality Analysis

## Overview
Analysis of global wealth and income inequality using the World Inequality Database (WID), examining top wealth concentration, Gini coefficients, and inequality trends from 1900-2022.

## Data Sources

## Data Dependencies

### Raw Data (From `../data/raw/`)
- `wid_all_data/`: Directory containing 849 WID csv files (metadata, countries, data_XX.csv).
  - **Note**: DO NOT copy this entire folder locally. Scripts access it directly.
- `OECD/Data_WID_top_10_wealth.csv`: Supplementary wealth share data.

### Processed Data (In `data/`)
- `wealth_inequality.csv`: Extracted top wealth share metrics.
- `working_age_gini.csv`: Gini coefficients for working age population.
- `inequality_timeseries.csv` (generated): Combined time series for analysis.

## ⚠️ Important Notes

**Large Dataset**: The WID database is **5.7 GB** with 849 files.  
**Strategy**: Do NOT copy entire database to this folder. Instead:
1. Keep raw data in central location: `../data/raw/wid_all_data/`
2. Process selectively (see preprocessing steps)
3. Save only processed subsets locally

## Preprocessing Steps

### Option 1: Automatic (Recommended)
```bash
# Run analysis - will auto-process if needed
bash run.sh
```

### Option 2: Manual Processing
```bash
# Process WID data first
cd scripts
bash run_processing.sh
cd ..

# Then run analysis
bash run.sh
```

### What the Preprocessing Does

1. **Select Countries** (~30 key countries from 600+)
   - G7: US, UK, FR, DE, IT, CA, JP
   - BRICS: BR, RU, IN, CN, ZA  
   - Others: AU, KR, MX, ES, Nordic countries, etc.

2. **Extract Key Metrics** from WID data files
   - Gini index (pre-tax and post-tax)
   - Top 10% wealth share (p90p100)
   - Top 1% wealth share (p99p100)
   - Bottom 50% income share (p0p50)

3. **Create Time Series**
   - Focus on 1980-2022 (best data availability)
   - Calculate moving averages

4. **Save Processed Data** to `data/`
   - `inequality_timeseries.csv` - Main dataset (~50 countries)
   -  `country_summary.csv` - Summary statistics
   - `WID_countries.csv` - Country metadata

**Processing time**: ~2-5 minutes  
**Output size**: ~5-20 MB (from 5.7 GB raw)

---

## EDA Methodology

### Quantitative Assessment
- Countries: ~50 selected from 600+
- Time range: 1900-2022 (focus on 1980-2022)
- Metrics: Gini, percentile shares, growth rates
- Data completeness varies by country

### Trend Analysis
1. **Global Inequality Trends** - Rising or falling?
2. **Top Wealth Concentration** - Top 10% and 1% shares
3. **Regional Comparisons** - Europe vs Americas vs Asia
4. **Pre-tax vs Post-tax** - Redistribution effects
5. **Historical Evolution** - Long-term patterns since 1900
6. **Country Case Studies** - USA, China, France, South Africa, Nordic countries

## Key Findings

- **Highest Inequality**: South Africa, Brazil (Gini >0.60)
- **Lowest Inequality**: Nordic countries (Gini <0.30)
- **Rising Inequality**: USA, UK, India (since 1980s)
- **Stable/Declining**: France, Japan, some Nordic countries
- **Top 1% Wealth Share**: 
  - USA: ~35-40%
  - Europe: ~20-25%
  - China: ~30% (rapidly increasing)

## Qualitative Insights

### 1. The "Elephant Curve"
Global growth analysis reveals a distinct pattern:
- **Boom**: The Global Middle Class (mostly Asia) saw massive income growth.
- **Boom**: The Global Top 1% (Western Elite) saw massive wealth concentration.
- **Stagnation**: The Western Working Class (80th-90th percentiles globally) saw almost no real income growth.
This "Elephant Curve" (popularized by Milanovic) correlates strongly with the rise of populism in developed democracies.

### 2. The "Latin Trap" vs. "Nordic Compress"
A persistent historical divergence remains:
- **Latin America/Southern Africa** (Brazil, South Africa) maintain Gini coefficients > 0.60, driven by colonial land legacies that democracy has failed to redistribute.
- **Nordic Nations** remain unique with Gini < 0.30, achieved not just by tax redistribution but by "pre-tax compression" (strong unions compressing wage disparity).

### 3. Capitalism without Capitalists?
China, despite its political structure, has seen its Top 1% wealth share skyrocket from <15% (1980s) to ~30% (2020s), rapidly converging with US levels. This suggests that structural forces of capital accumulation operate similarly under State Capitalism as they do under Market Capitalism.

## Outputs

Visualizations in `outputs/`:
- Global inequality trends
- Top wealth share evolution
- Regional comparisons
- Gini coefficient heatmaps
- Country-specific trajectories

## Usage

```bash
# Process WID data (creates processed files)
bash scripts/process_wid.sh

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

## Raw Data Reference

Full WID database location: `../data/raw/wid_all_data/`

To explore specific countries, see:
- README in `../data/raw/wid_all_data/README.md`
- Country list: `../data/raw/wid_all_data/WID_countries.csv`

---

**Last Updated**: December 7, 2025  
**Coverage**: 1900-2022  
**Countries Analyzed**: ~50 (of 600+ available)
