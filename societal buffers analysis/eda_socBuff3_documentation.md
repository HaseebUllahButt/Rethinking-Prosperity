# EDA Societal Buffers 3 — Loneliness Factors (Documentation)

## Notebook: `eda_socBuff3.ipynb`

## Overview
This notebook analyzes "Loneliness trends among youth" using cleaned OECD social indicators. It focuses on Nordic countries (adults 16+) and produces: an overall Nordic average trend, country-level time series, and a latest-year comparison bar chart.

---

## Data Source
- `oecdsocial_cleaned.csv` — cleaned OECD social indicators (contains domain, measure, year, country, obs_value and related columns)

---

## Step-by-step actions performed in the notebook

1. Import libraries

```python
import pandas as pd
```

2. Load the OECD social dataset

```python
df_social = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdsocial_cleaned.csv")
```

3. Filter to the relevant domain and measure

- Keep rows where `domain == "Social connections"` and `measure == "Feeling lonely"`.
- Use `.copy()` to avoid chained-assignment warnings when modifying the subset.

```python
df_lonely = df_social[(df_social["domain"]=="Social connections") & 
                      (df_social["measure"]=="Feeling lonely")].copy()
```

4. Convert `year` and `obs_value` to numeric

- Ensure `year` is numeric for correct ordering, aggregation, and plotting.
- Ensure `obs_value` is numeric for calculation of means and plotting.

```python
df_lonely["year"] = pd.to_numeric(df_lonely["year"], errors='coerce')
df_lonely["obs_value"] = pd.to_numeric(df_lonely["obs_value"], errors='coerce')
```

5. Inspect the cleaned subset

```python
df_lonely.head()
```

6. Compute overall Nordic average trend (yearly)

- Group by `year` and compute the mean of `obs_value` across countries.

```python
df_overall = df_lonely.groupby("year")["obs_value"].mean().reset_index()
```

7. Plot the Nordic average trend (line plot)

- Line plot with markers showing average loneliness (%) by year across the Nordic countries.

```python
import matplotlib.pyplot as plt
import seaborn as sns

plt.figure(figsize=(10,6))
sns.lineplot(data=df_overall, x="year", y="obs_value", marker="o", color="teal")
plt.title("Average Feeling of Loneliness — Nordic Countries (16+)")
plt.xlabel("Year")
plt.ylabel("Loneliness (%)")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

8. Country-level time series (line plot)

- Plot `obs_value` by `year`, with a separate line for each `country`.

```python
plt.figure(figsize=(10,6))
sns.lineplot(data=df_lonely, x="year", y="obs_value", hue="country", marker="o", palette="tab10")
plt.title("Feeling of Loneliness by Country — Adults (16+)")
plt.xlabel("Year")
plt.ylabel("Loneliness (%)")
plt.grid(alpha=0.3)
plt.legend(title="Country")
plt.tight_layout()
plt.show()
```

9. Latest-year comparison bar chart

- Find `latest_year = df_lonely['year'].max()` and filter the dataset to that year.
- Plot a bar chart of `obs_value` by `country` for easy comparison.

```python
latest_year = df_lonely['year'].max()
df_latest = df_lonely[df_lonely['year'] == latest_year]

plt.figure(figsize=(10,6))
sns.barplot(data=df_latest, x='country', y='obs_value', palette='coolwarm')
plt.title(f"Feeling of Loneliness — Nordic Countries (Adults, {latest_year})")
plt.ylabel("Loneliness (%)")
plt.xlabel("Country")
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()
```

---

## Notes, Data Quality & Recommendations

- Converting `year` and `obs_value` to numeric (`errors='coerce'`) will produce `NaN` for invalid entries — inspect `df_lonely.isnull().sum()` to ensure no unexpected data loss.
- The notebook computes an equally-weighted mean across countries for the Nordic average. If you prefer population-weighted means, merge `pop_cleaned.csv` and compute weighted averages.
- Confirm that `df_lonely` contains only Nordic countries; if not, filter with a `nordic_countries` list before aggregation/plotting.
- For the latest-year calculation, converting `year` to numeric first (which the notebook does) ensures `.max()` returns the true latest year.

---

## Outputs
- Line plot: Average Feeling of Loneliness — Nordic Countries (16+)
- Line plot: Feeling of Loneliness by Country (Adults 16+)
- Bar chart: Latest-year Feeling of Loneliness by Country (Nordic comparison)

---

**Document created:** `eda_socBuff3_documentation.md` — summarizes all data cleaning, filtering and plotting steps executed in `eda_socBuff3.ipynb`.
