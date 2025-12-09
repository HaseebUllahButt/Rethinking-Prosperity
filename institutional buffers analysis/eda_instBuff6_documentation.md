# EDA Institutional Buffers 6 - Formal Social Protection (OECD Social Support Index)

## Overview

This notebook analyzes formal social protection using OECD wellbeing/social support indicators and places them in economic and demographic context (GDP per capita and population). The analysis focuses on institutional social support, visualizing trends over time, rankings for the latest year, and relationships with GDP.

**Primary Data Sources:** `oecdwellbeing_cleaned.csv` (OECD wellbeing), `gdp_cleaned.csv` (GDP per capita), `pop_cleaned.csv` (population)  
**Geographic Focus:** Nordic countries  
**Key Variable:** Institutional Social Support (OECD measure, `obs_value`)

---

## Analysis Objectives

1. Extract OECD institutional social support observations
2. Merge with GDP and (optionally) population data
3. Visualize trends in institutional social support over time
4. Produce ranking bar chart for the latest year
5. Explore cross-sectional relationship between GDP per capita and institutional social support

---

## Data Processing Steps (step-by-step)

### Step 1: Import libraries and load datasets

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets
oecd = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdwellbeing_cleaned.csv")
gdp = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\gdp_cleaned.csv")
pop = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\pop_cleaned.csv")  # optional
```

- Loads OECD wellbeing dataset (contains various wellbeing and social support measures).
- Loads cleaned GDP and population datasets for contextual analysis.

---

### Step 2: Filter for Institutional Social Support measure

```python
# Filter for institutional social support measure
oecd_inst = oecd[oecd['measure'] == "Social support"]

# Keep only relevant columns
oecd_inst = oecd_inst[['country code','country','year','obs_value']]
```

- Filters OECD dataset to only rows where `measure` equals "Social support".
- Selects `country code`, `country`, `year`, and `obs_value` columns for simplicity.
- `obs_value` contains the observed value for the measure and will be renamed for clarity.

---

### Step 3: Merge with GDP (and optionally population)

```python
# Merge OECD with GDP
merged = pd.merge(oecd_inst, gdp, left_on=['country code','year'], right_on=['Code','Year'], how='left')

# Optional: merge with population
merged = pd.merge(merged, pop, left_on=['country code','year'], right_on=['Country Code','Year'], how='left')

# Rename obs_value
merged.rename(columns={'obs_value':'Institutional_Social_Support'}, inplace=True)
```

- Left join with GDP on `country code` → `Code` and `year` → `Year` to preserve all OECD observations (even if GDP missing).
- Optionally merges population data to add demographic context.
- Renames `obs_value` to `Institutional_Social_Support` for readability.

---

### Step 4: Clean up extraneous columns

```python
merged = merged.drop(columns=['Country_x', 'Code', 'Year_x', 'Country Code', 'Country_y', 'Year_y'])
```

- Drops duplicate or redundant columns created during the merges.
- Ensures final `merged` DataFrame has a compact, consistent set of columns:
  - `country code`, `country`, `year`, `Institutional_Social_Support`, `GDP per capita`, and optionally population columns.

---

## Visualizations

### Visualization 1: Time-series — Institutional Social Support over time

```python
plt.figure(figsize=(10,6))
sns.lineplot(data=merged, x='year', y='Institutional_Social_Support', hue='country', marker='o')
plt.title("Institutional Social Support Over Time (Nordic Countries)")
plt.xlabel("Year")
plt.ylabel("Institutional Social Support (OECD)")
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05,1), loc='upper left')
plt.tight_layout()
plt.show()
```

- Line plot showing institutional social support trends per country across years.
- `marker='o'` highlights yearly observations.
- Useful for assessing whether social protection indicators are stable, improving, or declining.

---

### Visualization 2: Ranking — Latest year institutional social support

```python
latest_year = merged['year'].max()
latest_data = merged[merged['year'] == latest_year].sort_values(by='Institutional_Social_Support', ascending=False)

plt.figure(figsize=(10,6))
sns.barplot(data=latest_data, x='country', y='Institutional_Social_Support', palette='Blues_d')
plt.title(f"Institutional Social Support Ranking (OECD) – {latest_year}")
plt.ylabel("Institutional Social Support")
plt.xlabel("Country")
plt.ylim(0, latest_data['Institutional_Social_Support'].max() + 10)
plt.grid(axis='y')
plt.show()
```

- Bar chart ranking countries by institutional social support in the most recent available year.
- Useful for quick comparisons across the Nordic region.

---

### Visualization 3: Cross-sectional scatter — Institutional Social Support vs GDP per capita

```python
plt.figure(figsize=(10,6))
sns.scatterplot(data=merged, x='GDP per capita', y='Institutional_Social_Support', hue='country', palette='tab10', s=100)
plt.title("Institutional Social Support vs GDP per Capita (Nordic Countries)")
plt.xlabel("GDP per Capita (USD)")
plt.ylabel("Institutional Social Support (OECD)")
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05,1), loc='upper left')
plt.tight_layout()
plt.show()
```

- Scatter plot explores whether higher GDP per capita is associated with higher institutional social support.
- Each point is a country-year observation, colored by country.
- Consider adding a regression line or calculating correlation coefficients for formal assessment.

---

## Data Quality and Considerations

- **Left joins with GDP/population:** Preserves OECD data even if GDP/pop missing; consider using inner joins if you only want complete cases.
- **Year alignment:** Ensure `year` and `Year` columns use the same data type (int) before merging.
- **Measure selection:** Confirm `measure` values match exact strings (case-sensitive) or use case-insensitive matching.
- **Missing values:** After merges, check for NaN in `GDP per capita` or population columns and handle as needed.

---

## Potential Extensions

- Add trend smoothing (rolling averages) to emphasize long-term changes.
- Compute correlations or regressions between institutional support and GDP per capita.
- Map institutional support values geographically for spatial comparisons.
- Compare institutional social support with other OECD wellbeing measures (e.g., health, education).

---

## Output

- The notebook produces a merged DataFrame `merged` containing `Institutional_Social_Support`, GDP per capita, and optional population metrics, plus three visualizations: time-series lines, a ranking bar chart, and a cross-sectional scatter plot.

---

**File created:** `eda_instBuff6_documentation.md`  
**Notebook documented:** `eda_instBuff6.ipynb`
