# Suicide Analysis Module

## Overview
This module investigates global suicide trends and their relationship with economic development, specifically testing the "Progress Paradox" hypothesis using PCA-derived country clusters.

## Key Analysis: `notebooks/Suicide_Analysis_Unified.ipynb`
A single, comprehensive notebook that consolidates data processing, global trend analysis, and cluster-based comparisons.

### 1. Data Integration
- **Suicide Data:** WHO Mortality Database (`data/raw/suicide-rate-who-mdb.csv`)
- **Country Clusters:** PCA-based classifications (`../../data/processed/PCA/country_classification_refined.csv`)
- **Method:** Left merge on ISO3 country codes to retain global context while enabling group-by analysis for classified nations.

### 2. Visualizations & Outputs
All generated plots are saved in `outputs/`:

| File | Description |
|------|-------------|
| `04_cluster_totals.png` | **Cluster Totals & Means:** Side-by-side bar charts showing the number of observations and average suicide rate for each PCA cluster. |
| `05_cluster_decade_stacked.png` | **Data Availability:** Stacked bar chart showing the number of data points per cluster across decades. |
| `06_cluster_year_heatmap.png` | **Temporal Heatmap:** Heatmap of mean suicide rates by cluster and 5-year time bins, revealing evolving hotspots. |
| `07_cluster_violin_recent.png` | **Distribution Analysis:** Violin plots showing the spread and density of suicide rates within each cluster for the recent decade (2010-2019). |
| *(Plus standard global trend plots generated in the notebook)* | |

### 3. Key Insights
- **Global Trends:** Analysis of whether the aggregate global suicide rate is rising or falling.
- **Cluster Disparities:** Identification of which country groups (e.g., "Post-Soviet", "High Income", "Developing") exhibit the highest risk.
- **Progress Paradox:** Examination of whether high-development clusters show unexpectedly high suicide rates compared to developing clusters.

## Usage
Run the unified notebook to regenerate all analysis and visualizations:
```bash
jupyter notebook notebooks/Suicide_Analysis_Unified.ipynb
```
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

## Data Quality & Accuracy Notes

### 2020s Period: Incomplete Data Handling

**Why 2020s is Incomplete:**
- Years Available: 2020, 2021, 2022, 2023 (only 4 years)
- Completeness: 40% of a full decade
- Expected: 2020-2029 but data only through 2023

**Factors Affecting 2020s Data:**
1. COVID-19 Pandemic Impact - reporting delays, healthcare disruptions, economic shocks
2. Declining Country Coverage: 87 countries (2019) → 31 countries (2023)
3. Data Quality Status: All years marked "MEDIUM" quality
4. 2023 data drop to 31 countries suggests incomplete reporting

**Accuracy Measures Implemented:**
- ✅ 2020s marked RED with hatching (///) in visualizations to distinguish from complete decades
- ✅ Explicit labels: "⚠️ INCOMPLETE Period (4 years only)"
- ✅ Calculated 2020s average using ONLY 4 years (NOT extrapolated to 10)
- ✅ Country coverage documented and visualized
- ✅ Separate analysis path - NOT compared directly with complete decades
- ✅ Caveat in summary: "2020s figures are PRELIMINARY"

**What We Did NOT Do:**
- ❌ Did NOT extrapolate 2020s to estimate full decade
- ❌ Did NOT treat 2020s as equal to other complete decades  
- ❌ Did NOT use 2020s in statistical significance tests without caveats
- ❌ Did NOT hide or ignore the incomplete data

**Key Data Points (2020-2023):**
```
2020: 7.41 per 100,000 (76 countries) - MEDIUM quality
2021: 7.48 per 100,000 (72 countries) - MEDIUM quality
2022: 7.63 per 100,000 (61 countries) - MEDIUM quality
2023: 7.09 per 100,000 (31 countries) - MEDIUM quality ⚠️ Drop to 31 countries
```

**For Future Analysis:**
- Once 2024-2029 data available: Recalculate with full decade, remove incomplete marker
- Monitor country coverage: If stays at ~31, question representativeness
- Check data quality progression: Should improve from MEDIUM to HIGH
- Include caveat in any publications: "2020s data preliminary (COVID-affected, only 4 years)"

## Usage

```bash
# Run analysis
bash run.sh

# Open notebook
jupyter notebook notebooks/Suicide_EDA_Complete.ipynb
```

## Dependencies
- pandas
- numpy
- matplotlib
- seaborn

## Notes

⚠️ **Sensitive Data**: This dataset deals with mental health and suicide. Handle with care and respect.

---

**Last Updated**: December 8, 2025  
**Coverage**: 1950-2023 (aggregated)  
**Countries**: 9-104 (varies by year)  
**⚠️ Note**: 2020s data incomplete (4 years only, COVID-affected)
