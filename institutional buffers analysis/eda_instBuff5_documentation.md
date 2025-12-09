# EDA Institutional Buffers 5 - Health System Capacity (Suicide & GDP)

## Overview

This notebook explores health-system capacity using suicide-rate data (WHO) and economic context (GDP per capita). The goal is to assess relationships between national income levels and suicide rates in Nordic countries, visualize time trends, and identify potential correlations.

**Primary Data Sources:** WHO suicide dataset (`sui_cleaned.csv`), Maddison/GDP dataset (`gdp_cleaned.csv`)  
**Geographic Focus:** Nordic countries  
**Key Variables:** Suicide Rate (age-standardized per 100k), GDP per capita (USD)

---

## Analysis Objectives

1. Merge suicide and GDP datasets on country and year
2. Visualize cross-sectional relationship between GDP per capita and suicide rates
3. Visualize time-series trends of suicide rates across Nordic countries
4. (Optional) Compare GDP and suicide trends using dual axes

---

## Data Processing Steps (step-by-step)

### Step 1: Import libraries and load datasets

```python
import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# Load datasets
suicide = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\sui_cleaned.csv")
gdp = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\gdp_cleaned.csv")
```

- Loads `sui_cleaned.csv` which contains age-standardized suicide rates and country identifiers.
- Loads `gdp_cleaned.csv` containing GDP per capita (Maddison/WDI cleaned and standardized).

---

### Step 2: Inspect dataset columns

```python
gdp.columns
```

- Quick check to confirm column names and identify which GDP column to use (e.g., `GDP per capita`).

---

### Step 3: Merge suicide and GDP datasets

```python
merged = pd.merge(
    suicide,
    gdp,
    left_on=['Country', 'Year'],
    right_on=['Country', 'Year'],
    how='inner'
)
```

- Uses an inner join on `Country` and `Year` to keep observations present in both datasets.
- Resulting `merged` DataFrame includes `Suicide Rate` and `GDP per capita` for matched country-year observations.

**Note:** Inner join ensures the analysis uses years where both health and economic data exist.

---

## Visualizations

### Visualization 1: Cross-sectional scatter plot — Suicide Rate vs GDP per capita

```python
plt.figure(figsize=(10,6))
sns.scatterplot(data=merged, x='GDP per capita', y='Suicide Rate', hue='Country', palette='tab10', s=100)
plt.title("Suicide Rate vs GDP per Capita (Nordic Countries)")
plt.xlabel("GDP per Capita (USD)")
plt.ylabel("Suicide Rate (per 100k)")
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05,1), loc='upper left')
plt.tight_layout()
plt.show()
```

- Each point represents a country-year observation.
- Colors indicate country identity.
- Useful for checking whether lower GDP per capita is associated with higher suicide rates or if the relationship is weak/non-linear.

---

### Visualization 2: Time-series — Suicide Rate over time (one line per country)

```python
fig, ax1 = plt.subplots(figsize=(10,6))

# Suicide rate line
sns.lineplot(data=merged, x='Year', y='Suicide Rate', hue='Country', ax=ax1, marker='o')
ax1.set_ylabel("Suicide Rate (per 100k)")
ax1.set_xlabel("Year")
ax1.grid(True)

plt.title("Suicide Rate and GDP per Capita Over Time (Nordic Countries)")
plt.tight_layout()
plt.show()
```

- Line chart shows temporal trends in suicide rates by country.
- Markers (`marker='o'`) emphasize yearly observations.
- Allows detection of trend changes, spikes, or converging/diverging patterns across countries.

---

### Optional Visualization: Add GDP per capita as secondary axis

```python
# Optional secondary y-axis for GDP
ax2 = ax1.twinx()
sns.lineplot(data=merged, x='Year', y='GDP per capita', hue='Country', ax=ax2, linestyle='--', legend=False)
ax2.set_ylabel("GDP per Capita (USD)")
```

- Use `ax1.twinx()` to overlay GDP trends on a secondary y-axis.
- Useful to visualize how economic context co-moves with suicide trends.
- Be careful with overplotting and legends — you may want to disable duplicate legends as shown.

---

## Data Quality and Considerations

- **Temporal coverage:** Inner join limits results to overlapping years between suicide data and GDP.
- **Age-standardization:** Suicide rates used here are age-standardized per 100,000 population (comparable across countries and years).
- **Causality:** Visual correlations do not imply causal relationships. Further statistical modeling is required to infer causality.
- **Confounders:** Factors such as mental health services, unemployment, alcohol use, and social policies may confound simple GDP-suicide associations.

---

## Potential Extensions

- Compute correlations between GDP per capita and suicide rate, possibly lagged (e.g., GDP leading suicide by 1-5 years).
- Run multivariate regressions controlling for unemployment, social spending, and demographic structure.
- Create small multiples (faceted plots) to show each country's trend in a compact grid.
- Smooth time series with rolling averages to emphasize long-run trends.
- Investigate gender-specific suicide rates if available separately.

---

## Output

- The notebook produces a merged DataFrame `merged` and two primary visualizations: a scatter plot and a time-series line plot (with optional dual-axis GDP overlay).

---

**File created:** `eda_instBuff5_documentation.md`  
**Notebook documented:** `eda_instBuff5.ipynb`
