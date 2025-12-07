# WVS - World Values Survey Analysis

## Overview
Analysis of social values, cultural trends, and attitudes using the World Values Survey - one of the world's largest cross-national surveys examining people's values and beliefs.

## Data Sources

## Data Dependencies

| Dataset | Filename | Description |
|---------|----------|-------------|
| **Raw Source** | `data/WVS_English_Labels.csv` | Full Wave 7 dataset. 1.4GB. (Synced to `../data/raw/WVS/`). |
| **Filtered Data** | `data/filtered_wvs_variables.csv` | Selected columns for analysis (Trust, Family). |
| **Sorted Data** | `data/filtered_wvs_variables_sorted.csv` | Variables sorted by importance. |

> **Note**: Legacy `WVS.csv` removed. Scripts depend on `WVS_English_Labels.csv`.

## Preprocessing Steps

1. **Load WVS Data**
   - Read large WVS file (use chunking: `chunksize=100000`)
   - Parse wave and country identifiers

2. **Variable Selection**
   - Filter for key variables:
     - Family importance (Q1-Q6)
     - Trust indicators (Q57-Q60)
     - Political views
     - Life satisfaction
     - Work values

3. **Country Filtering**
   - Select countries of interest
   - Ensure sufficient sample sizes

4. **Calculate Aggregated Metrics**
   - Average family importance score
   - Trust levels by country
   - Wave-by-wave changes

5. **Save Filtered Data**
   - Much smaller file for analysis
   - Save to `data/filtered_wvs_variables.csv`

## EDA Methodology

### Quantitative Assessment
- Original size: 1.3 GB (~400,000 responses)
- Filtered size: 48 KB (key variables only)
- Countries: 120+
- Waves: 7 (1981-2022)
- Variables analyzed: ~50 selected from 1,000+

### Trend Analysis
1. **Family Values Evolution** - Changes across waves
2. **Trust Indicators** - Inter-personal and institutional trust
3. **Cross-Country Comparisons** - Cultural differences
4. **Political Views** - Left-right spectrum analysis
5. **Generational Shifts** - Age cohort analysis
6. **Regional Patterns** - Values by world region

## Key Findings

- **Strong Family Values**: Middle East, South Asia, Latin America
- **Weakening Family Ties**: Western Europe, North America (over time)
- **Trust Levels**: Highest in Scandinavia, lowest in Latin America/Africa
- **Political Polarization**: Increasing in many democracies
- **Secularization**: Declining religiosity in developed countries

## Qualitative Insights

### 1. The Decline of Family Importance in the West
While globally "Family" remains the #1 value, in Northern Europe and Anglosphere nations, the *intensity* of this value has softened relative to "Friends" and "Leisure". This marks a shift from **Survival/Procreation** values to **Self-Expression** values, where family is a choice rather than a necessity.

### 2. The "Trust Trap"
High-trust societies (Nordics) correlate strongly with high economic performance. Low-trust societies often fall into a "familial trap" where trust is limited to the kinship group, hindering broader institutional cooperation (e.g., corruption, nepotism).

### 3. Secularization vs. Resurgence
The "Secularization Thesis" (that modernity leads to atheism) holds for Europe and North America but *fails* globally. Religiosity is stable or rising in Africa and South Asia, creating a widening cultural divergence between the "Secular West" and the "Religious Rest".

## Outputs

Visualizations saved to `outputs/`:
- Family importance trends
- Trust level comparisons
- Political spectrum distributions
- Regional value maps

## Usage

```bash
# Run analysis (handles large dataset efficiently)
bash run.sh

# Open notebooks
jupyter notebook notebooks/WVSEDA.ipynb
jupyter notebook notebooks/Mapping.ipynb  # Variable mapping
```

## Dependencies
- pandas
- numpy
- matplotlib
- seaborn

## Notes

⚠️ **Large Dataset**: The raw WVS.csv is 1.3 GB. Processing requires:
- Adequate RAM (8GB+ recommended)
- Use chunking for initial filtering
- Work with filtered data for most analyses

---

**Last Updated**: December 7, 2025  
**Waves**: 7 (1981-2022)  
**Countries**: 120+
