# EDA Institutional Buffers 7 - Fertility (Institutional Lens)

## Overview

This notebook analyzes fertility (Total Fertility Rate, births) from a policy/institutional perspective. It combines demographic indicators (WPP), GDP per capita, and selected household variables (from WVS) to examine relationships between fertility, economic context, and household composition in Nordic countries.

**Primary Data Sources:** `dind_cleaned.csv` (demographic indicators, TFR + births), `gdp_cleaned.csv` (GDP per capita), `wvs_cleaned.csv` (household size and composition)  
**Geographic Focus:** Nordic countries  
**Key Variables:** Total Fertility Rate (`TFR` → `Total_Fertility_Rate`), `GDP per capita`, household size (`hh_size_avg`)

---

## Analysis Objectives

1. Merge demographic, economic, and household datasets
2. Standardize column names to avoid conflicts
3. Produce time-series and cross-sectional visualizations of fertility
4. Explore links between fertility, GDP per capita, and household size (case study: Finland and Norway)

---

## Step-by-step Data Processing

### Step 1 — Import libraries and load datasets

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets
demo = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\dind_cleaned.csv")  # TFR + births
gdp = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\gdp_cleaned.csv")
house = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\wvs_cleaned.csv")        # household variables
```

- Loads cleaned demographic, GDP, and WVS household datasets.

---

### Step 2 — Inspect and prepare column names

```python
demo.columns
demo = demo.rename(columns={'Country': 'Country_demo'})
gdp.columns
gdp = gdp.rename(columns={'Country': 'Country_gdp'})
house.columns
house = house.rename(columns={'Country': 'Country_house'})
```

- Inspects columns from each dataset.
- Renames `Country` columns in each DataFrame to avoid collisions when merging (`Country_demo`, `Country_gdp`, `Country_house`).

---

### Step 3 — Merge demographic data with GDP

```python
merged = pd.merge(demo, gdp, left_on=['Country Code','Year'], right_on=['Code','Year'], how='left')
merged = merged.drop(columns=['Country_gdp', 'Code'])
```

- Left-joins `demo` with `gdp` on `Country Code`/`Code` and `Year` so the demographic base is preserved.
- Drops redundant columns introduced by the merge.

**Note:** Left join retains all demographic observations; GDP may be missing for some years/countries.

---

### Step 4 — Merge household data (WVS)

```python
merged = pd.merge(merged, house, left_on=['Country_demo'], right_on=['Country_house'], how='left')
merged = merged.drop(columns=['Country_house'])
merged = merged.rename(columns={'Country_demo': 'Country'})
```

- Left-joins `house` on `Country_demo` to bring in household-level variables (e.g., `hh_size_avg`).
- Drops the temporary `Country_house` column and renames `Country_demo` back to `Country` for a clean final dataset.

---

### Step 5 — Standardize variable names and inspect

```python
merged.rename(columns={'TFR':'Total_Fertility_Rate'}, inplace=True)
merged.head()
merged.info()
```

- Renames `TFR` to `Total_Fertility_Rate` for clarity.
- Uses `.head()` and `.info()` to confirm merges and data types.

---

## Visualizations

### 1) Time-series: Total Fertility Rate over time

```python
plt.figure(figsize=(10,6))
sns.lineplot(data=merged, x='Year', y='Total_Fertility_Rate', hue='Country', marker='o')
plt.title("Total Fertility Rate Over Time (Nordic Countries)")
plt.xlabel("Year")
plt.ylabel("TFR (Children per Woman)")
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05,1), loc='upper left')
plt.tight_layout()
plt.show()
```

- Line plot showing fertility trends per country.

### 2) Cross-sectional: TFR vs GDP per capita

```python
plt.figure(figsize=(10,6))
sns.scatterplot(data=merged, x='GDP per capita', y='Total_Fertility_Rate', hue='Country', palette='tab10', s=100)
```

- Scatter plot to examine relationship between income level and fertility.

### 3) Case study: Finland & Norway — household size overlay

```python
plt.figure(figsize=(10,6))
sns.scatterplot(
    data=merged[merged['Country Code'].isin(['FIN','NOR'])],
    x='GDP per capita',
    y='Total_Fertility_Rate',
    size='hh_size_avg',
    hue='Country',
    palette='Set2',
    sizes=(50, 100),
    alpha=0.7
)
```

- Uses `hh_size_avg` (average household size) as point size to visually relate household composition to fertility in Finland and Norway.

---

## Data Quality and Considerations

- **Join types:** Left joins preserve demographic base; missing GDP or household data can occur and should be handled if needed.
- **Household coverage:** `wvs_cleaned.csv` may not have full coverage for all Nordic countries or years; the scatter study selects only FIN & NOR where data exists.
- **Variable naming:** Temporary renaming of `Country` fields avoids merge collisions; final dataset uses `Country`.
- **Year formats:** Ensure `Year` columns are numeric for plotting and sorting.

---

## Potential Extensions

- Run regression models of `Total_Fertility_Rate` on `GDP per capita`, `hh_size_avg`, and other covariates (education, female labor force participation).
- Add smoothing (rolling mean) to TFR time series to highlight long-term trends.
- Create faceted plots (small multiples) for each country for compact comparison.
- Explore lagged effects of GDP on fertility (e.g., GDP_t-1, GDP_t-5).
- Analyze births per age group if available for age-specific fertility patterns.

---

## Output

- Final merged DataFrame `merged` contains demographic indicators, `GDP per capita`, and household variables where available.
- Visual outputs: TFR time series, TFR vs GDP scatter, and household-size-weighted scatter for FIN & NOR.

---

**File created:** `eda_instBuff7_documentation.md`  
**Notebook documented:** `eda_instBuff7.ipynb`
