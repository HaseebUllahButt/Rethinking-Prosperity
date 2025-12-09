# Mental Distress — `eda_socBuff4.ipynb`

This document is an exact, step-by-step extraction of the notebook `eda_socBuff4.ipynb`. It lists the data sources, transformations, and plotting steps used in the notebook so the analysis can be reproduced.

**Data sources**
- `sui_cleaned.csv` — suicide dataset (loaded to `df_suicide`).
- `wdi_cleaned.csv` — World Development Indicators cleaned (loaded to `df_wdi`).
- `oecdsocial_cleaned.csv` — OECD social indicators (loaded to `df_oecd_social`).
- `oecdwellbeing_cleaned.csv` — OECD wellbeing indicators (loaded to `df_oecd_well`).

All files are read from the notebook working directory using absolute paths in the notebook, for example:

```python
import pandas as pd

df_suicide = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\sui_cleaned.csv")
df_wdi = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\wdi_cleaned.csv")
df_oecd_social = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdsocial_cleaned.csv")
df_oecd_well = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdwellbeing_cleaned.csv")
```

---

## Section: Depression (Self-reported depression)

Steps performed:
- Filter the wellbeing dataset for rows where `measure == 'Self-reported depression'` and take a copy:

```python
df_dep = df_oecd_well[df_oecd_well['measure'] == 'Self-reported depression'].copy()
```

- Keep only the columns `['country','year','obs_value']`.
- Convert `year` to numeric with coercion and to pandas `Int64` nullable integer type, convert `obs_value` to numeric with coercion, then drop rows with missing `year` or `obs_value`:

```python
df_dep = df_dep[['country','year','obs_value']]

df_dep['year'] = pd.to_numeric(df_dep['year'], errors='coerce').astype('Int64')
df_dep['obs_value'] = pd.to_numeric(df_dep['obs_value'], errors='coerce')
df_dep = df_dep.dropna(subset=['year','obs_value'])
```

- Sort values by `['country','year']` and reset the index:

```python
df_dep = df_dep.sort_values(['country','year']).reset_index(drop=True)
```

- Define a fixed color palette for Nordic countries (dictionary mapping country -> hex color):

```python
nordic_palette = {
    'Denmark': '#1f77b4',
    'Finland': '#ff7f0e',
    'Iceland': '#2ca02c',
    'Norway': '#d62728',
    'Sweden': '#9467bd'
}
```

- Plotting (two approaches in the notebook):
  1. Combined grouped bar plot using Seaborn `barplot` with `hue='country'` and `palette=nordic_palette`:

```python
import seaborn as sns
import matplotlib.pyplot as plt

plt.figure(figsize=(10,6))

sns.barplot(data=df_dep, x='year', y='obs_value', hue='country', palette=nordic_palette)

plt.title('Self-Reported Depression — Nordic Countries', fontsize=14)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Percentage of Population (%)', fontsize=12)
plt.xticks(rotation=0)
plt.legend(title='Country', bbox_to_anchor=(1,1))
plt.tight_layout()
plt.show()
```

  2. Per-country bar plots (loop over unique countries), each using the palette color for that country, with a shared ylim computed from the combined data:

```python
for country in df_dep['country'].unique():
    df_temp = df_dep[df_dep['country']==country]
    plt.figure(figsize=(6,4))
    sns.barplot(data=df_temp, x='year', y='obs_value', color=nordic_palette[country])
    plt.title(f'Self-Reported Depression — {country}')
    plt.xlabel('Year')
    plt.ylabel('Percentage of Population (%)')
    plt.ylim(0, df_dep['obs_value'].max() + 5)
    plt.xticks(rotation=0)
    plt.tight_layout()
    plt.show()
```

Notes / reproducibility reminders:
- The notebook ensures numeric conversion of `year` and `obs_value` before plotting and drops NA rows.
- The grouped bar plot places the legend outside the axes using `bbox_to_anchor=(1,1)`.

---

## Section: Suicide

The notebook uses both the `sui_cleaned.csv` dataset and the WDI data in `wdi_cleaned.csv` for suicide mortality analysis.

Steps performed:

1. Filter WDI for suicide-related indicators using string matching on the `Indicator Name` column (case-insensitive):

```python
df_wdi_filtered = df_wdi[
    df_wdi["Indicator Name"].str.contains("Suicide mortality rate", case=False)
].copy()

print(df_wdi_filtered["Indicator Name"].unique())
```

2. Pivot the filtered WDI frame to move `Indicator Name` values into columns indexed by `Country Name` and `Year`. The pivot uses `pivot_table` and resets the index afterwards:

```python
df_wdi_pivot = df_wdi_filtered.pivot_table(
    index=["Country Name", "Year"],
    columns="Indicator Name",
    values="Value"
).reset_index()

# Clean up column names by removing the trailing units text used in WDI
df_wdi_pivot.columns = [str(col).replace(" (per 100,000 population)", "").replace(" population", "") for col in df_wdi_pivot.columns]
```

3. Merge the suicide dataset (`df_suicide`) with the pivoted WDI indicators on country and year. The notebook merges on `['Country','Year']` left side and `['Country Name','Year']` right side and drops the redundant `Country Name` column afterwards:

```python
df_merged = pd.merge(
    df_suicide,
    df_wdi_pivot,
    left_on=["Country", "Year"],
    right_on=["Country Name", "Year"],
    how="left"
)

df_merged.drop(columns=["Country Name"], inplace=True)
print(df_merged.head())
```

4. Plot overall suicide rate trend (uses `df_suicide`):

```python
plt.figure(figsize=(12,6))

countries = df_suicide["Country"].unique()

for country in countries:
    data = df_suicide[df_suicide["Country"] == country]
    plt.plot(data["Year"], data["Suicide Rate"], label=country)

plt.title("Suicide Rate Trend in Nordic Countries")
plt.xlabel("Year")
plt.ylabel("Suicide Rate (per 100,000 population)")
plt.legend(title="Country")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

5. Male vs Female suicide mortality (uses `df_wdi_pivot` pivoted columns):

- The notebook generates one unique color per country using `plt.cm.tab10` and then plots male (dashed) and female (solid) lines with the same color per country.

```python
plt.figure(figsize=(14,8))

countries = df_wdi_pivot["Country Name"].unique()
colors = plt.cm.tab10(range(len(countries)))

for (country, color) in zip(countries, colors):
    data = df_wdi_pivot[df_wdi_pivot["Country Name"] == country]

    # Male (dashed)
    plt.plot(
        data["Year"],
        data["Suicide mortality rate, male (per 100,000 male)"],
        linestyle="--",
        color=color,
        label=f"{country} - Male"
    )
    
    # Female (solid)
    plt.plot(
        data["Year"],
        data["Suicide mortality rate, female (per 100,000 female)"],
        linestyle="-",
        color=color,
        label=f"{country} - Female"
    )

plt.title("Male vs Female Suicide Mortality Rates (WDI) – Nordic Countries")
plt.xlabel("Year")
plt.ylabel("Rate per 100,000 population")
plt.legend(ncol=2, fontsize=8, title="Country / Sex")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

6. The notebook also includes an additional plot focusing on female-only suicide mortality using the same approach but plotting only the female series per country.

---

**Important notes / reproducibility tips from the notebook**
- Convert `Year` / `year` columns to numeric before aggregations or selecting the latest year to avoid lexicographic ordering issues.
- When merging datasets, confirm consistent country naming (`Country` vs `Country Name`) and inspect missing merges (`how='left'` preserves left rows).
- The notebook uses a fixed palette for the wellbeing bar charts and `plt.cm.tab10` for the WDI line charts; these are deterministic choices but can be replaced with other palettes if preferred.
- The grouped bar plot places the legend outside the axes with `bbox_to_anchor=(1,1)`.

---

If you want, I can:
- Run this notebook to regenerate the figures and save updated PNGs (requires executing cells), or
- Produce a short, runnable script that reproduces all figures outside the notebook.

