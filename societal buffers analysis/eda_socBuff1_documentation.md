# EDA Societal Buffers 1 — Trust in Others (Documentation)

## Notebook: `eda_socBuff1.ipynb`

## Overview
This notebook examines "trust in others" and related social connection measures using OECD wellbeing data. The analysis focuses on Social Support and Lack of Social Support indicators, with an emphasis on youth (as a proxy for trust) and country-level comparisons among Nordic countries.

---

## Data Sources
- `oecdwellbeing_cleaned.csv` — OECD wellbeing dataset (cleaned). The notebook loads this file and filters to the relevant domain and measures.

---

## Step-by-step actions performed in the notebook

1. Import libraries

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
```

2. Load the OECD wellbeing dataset

```python
df = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdwellbeing_cleaned.csv")
```

3. Filter to the Social connections domain and relevant measures

- Keep only rows where `domain == "Social connections"`.
- From that subset, keep the measures: `"Social support"` and `"Lack of social support"`.

```python
df_sc = df[df["domain"] == "Social connections"]
df_sc = df_sc[df_sc["measure"].isin(["Social support", "Lack of social support"])]
```

4. Inspect available age groups for Social support

```python
df[df['measure']=="Social support"]['age'].unique()
```

This helps determine which age groups are present (e.g., `Young`, `Total`, etc.).

5. Prepare Social support series and convert year to numeric

- Create a subset `df_supp` for `measure == "Social support"`.
- Convert the `year` column to numeric (coercing errors to NaN) to ensure correct time-ordering and aggregation.

```python
df_supp = df[df['measure'] == "Social support"].copy()
df_supp['year'] = pd.to_numeric(df_supp['year'], errors='coerce')
```

6. Plot Youth Social Support trend (line plot)

- Filter `df_supp` to `age == "Young"`.
- Use `sns.lineplot` with `year` on x-axis and `obs_value` on y-axis; hue by `country` for separate lines per country.

```python
df_young = df_supp[df_supp['age'] == "Young"]
plt.figure(figsize=(12,6))
sns.lineplot(data=df_young, x='year', y='obs_value', hue='country', marker='o')
plt.title("Youth Social Support Trend (Proxy for Trust) — OECD")
```

Notes: markers and `grid(alpha=0.3)` are used to improve readability.

7. Latest-year comparison of "Lack of social support" (bar chart)

- Determine `latest_year = df_sc['year'].max()` (note: `df_sc['year']` may be strings if not converted; in this notebook `df_sc` is used directly without numeric conversion — see note below).
- Filter `df_sc` to the latest year and `measure == 'Lack of social support'`.
- Create a bar plot of `obs_value` by `country`.

```python
latest_year = df_sc['year'].max()
df_latest = df_sc[(df_sc['year'] == latest_year) & (df_sc['measure'] == 'Lack of social support')]
plt.figure(figsize=(10,5))
sns.barplot(data=df_latest, x='country', y='obs_value', palette='viridis')
```

Note: Because `df_sc['year']` was not converted to numeric before taking `.max()`, `latest_year` may be the lexicographic maximum if years are strings. Converting the `year` column to numeric before computing `max()` is recommended for robustness.

8. Youth vs Total comparison and overall Nordic average (line plot)

- Create `df_supp_nt` containing only `age` in `['Young', 'Total']`.
- Aggregate across Nordic countries by `year` and `age`, taking the mean of `obs_value`.
- Plot aggregated means with `sns.lineplot` to compare Young vs Total averages across years.

```python
df_supp_nt = df_supp[df_supp['age'].isin(['Young', 'Total'])]
df_overall = df_supp_nt.groupby(['year', 'age'])['obs_value'].mean().reset_index()
# plot df_overall
```

9. Country-wise trends using FacetGrid

- Use `FacetGrid` to create small multiples: one panel per country, plotting `Young` and `Total` series.
- `col_wrap=3` and `sharey=False` are used to keep each panel readable and avoid clutter.

```python
df_country_facet = df_supp[df_supp['age'].isin(['Young', 'Total'])]

g = sns.FacetGrid(df_country_facet, col='country', col_wrap=3, height=3.5, sharey=False)
g.map_dataframe(sns.lineplot, x='year', y='obs_value', hue='age', marker='o')
g.add_legend(title='Age Group')
```

---

## Notes, Data Quality & Recommendations

- Year type consistency: The notebook converts `year` to numeric only for `df_supp`. When computing the latest year using `df_sc['year'].max()` (which may still be string-typed), the result can be incorrect if years are strings. Recommendation: convert `year` to numeric on `df_sc` before calculating max.

- Missing values: When converting `year` with `pd.to_numeric(..., errors='coerce')`, rows with non-numeric years will become NaN — check and handle these as appropriate.

- Aggregation: The notebook averages `obs_value` across countries to compute an "Overall Nordic" mean. This is a simple equally-weighted average across countries; if population-weighted averages are desired, merge population data and compute weighted means.

- Facetting: `sharey=False` helps readability but makes cross-country vertical comparisons harder. Use `sharey=True` if direct magnitude comparison across countries is needed.

- Legend handling: FacetGrid places a single legend via `g.add_legend(title='Age Group')`. For very crowded legends, consider customizing or placing the legend outside the grid with `bbox_to_anchor`.

---

## Outputs
- Time-series plot: Youth Social Support per country (lineplot)
- Bar chart: Latest-year Lack of Social Support by country (Nordic comparison)
- Line plot: Overall Nordic Social Support (Young vs Total average)
- Facet grid: Country-wise Young vs Total social support trends

---

## Suggested next steps (optional)
- Convert `year` to numeric on the full `df_sc` before computing latest year and before plotting facets to ensure consistent ordering.
- Filter to the defined Nordic country list before visualizations to ensure only Nordic countries are shown (if the dataset contains other countries).
- Add confidence intervals or shaded error bands if sample design information (survey weights) is available.

---

**Document created:** `eda_socBuff1_documentation.md` — summarises all data cleaning, filtering and plotting steps executed in `eda_socBuff1.ipynb`.
