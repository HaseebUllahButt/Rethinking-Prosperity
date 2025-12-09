# Community / Social Engagement — `eda_socBuff6.ipynb`

This document is an exact extraction of the notebook `eda_socBuff6.ipynb`. It records data sources, cleaning steps, calculations, and plotting code for the "Time spent in social interactions" analyses.

**Data sources**
- `oecdsocial_cleaned.csv` — OECD social indicators (loaded to `df_s`).
- `oecdwellbeing_cleaned.csv` — OECD wellbeing indicators (loaded to `df_w`).

Example reads used in the notebook:

```python
import pandas as pd
df_s = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdsocial_cleaned.csv")
df_w = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdwellbeing_cleaned.csv")
```

---

## Workflow and transformations

1. Filter both dataframes for the measure `Time spent in social interactions` and make copies:

```python
df_si = df_s[df_s['measure'] == 'Time spent in social interactions'].copy()
df_wi = df_w[df_w['measure'] == 'Time spent in social interactions'].copy()
```

2. Prepare `df_plot` from `df_wi` (the wellbeing dataset contains the `obs_value` and `year` columns used for plotting):

```python
df_plot = df_wi.copy()

# Clean obs_value and year
df_plot['obs_value'] = pd.to_numeric(df_plot['obs_value'], errors='coerce')
df_plot['year'] = pd.to_numeric(df_plot['year'], errors='coerce').astype('Int64')
```

Note: The notebook has commented-out lines for dropping NAs and sorting; they are not executed in the current notebook version.

3. A fixed `nordic_palette` dictionary is defined to ensure consistent colors across plots:

```python
nordic_palette = {
    'Denmark': '#1f77b4',
    'Finland': '#ff7f0e',
    'Iceland': '#2ca02c',
    'Norway': '#d62728',
    'Sweden': '#9467bd'
}
```

---

## Plots and calculations (exact code)

1. Time series plot with markers and lines (one line per Nordic country). The notebook forces integer x-ticks and uses `bbox_to_anchor` to place the legend outside the plot:

```python
import matplotlib.pyplot as plt
import matplotlib.ticker as ticker

plt.figure(figsize=(10,6))

for country, color in nordic_palette.items():
    df_temp = df_plot[df_plot['country']==country]
    if df_temp.shape[0] == 0:
        continue
    
    # Scatter
    plt.scatter(
        df_temp['year'],
        df_temp['obs_value'],
        color=color,
        s=80,
        zorder=3
    )
    
    # Connect dots with line (same color, same label)
    plt.plot(
        df_temp['year'],
        df_temp['obs_value'],
        color=color,
        linewidth=2,
        label=country,
        zorder=2
    )

plt.title('Time Spent in Social Interactions — Nordic Countries', fontsize=14)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Minutes per Day', fontsize=12)

# Force X-axis labels to integers
plt.xticks(df_plot['year'].unique())
plt.gca().xaxis.set_major_formatter(ticker.FormatStrFormatter('%d'))

plt.grid(True, alpha=0.3)

# Legend — automatically takes labels from plot calls
plt.legend(title='Country', loc='upper left', bbox_to_anchor=(1,1))
plt.tight_layout()
plt.show()
```

2. Year-over-year change calculation and plot (computes `diff()` per country, skips countries with fewer than 2 observations):

```python
plt.figure(figsize=(10,6))

for country, color in nordic_palette.items():
    df_temp = df_plot[df_plot['country'] == country].copy()
    
    # Need at least 2 points to compute YoY
    if df_temp.shape[0] < 2:
        continue
    
    df_temp['yoy_change'] = df_temp['obs_value'].diff()
    
    # Scatter
    plt.scatter(
        df_temp['year'][1:],  # skip first NaN
        df_temp['yoy_change'][1:], 
        color=color,
        s=80,
        zorder=3
    )
    
    # Line connecting points (same color, same label)
    plt.plot(
        df_temp['year'][1:], 
        df_temp['yoy_change'][1:], 
        color=color,
        linewidth=2,
        label=country,
        zorder=2
    )

# Horizontal zero line
plt.axhline(0, color='gray', linestyle='--', alpha=0.5)

plt.title('Year-over-Year Change in Social Interaction Time', fontsize=14)
plt.xlabel('Year', fontsize=12)
plt.ylabel('Change (Minutes)', fontsize=12)

# Force X-axis labels to integers
plt.xticks(df_plot['year'].unique())
plt.gca().xaxis.set_major_formatter(ticker.FormatStrFormatter('%d'))

plt.grid(True, alpha=0.3)

# Legend automatically takes labels from plot calls
plt.legend(title='Country', loc='upper left', bbox_to_anchor=(1,1))
plt.tight_layout()
plt.show()
```

---

**Reproducibility notes / suggestions**
- Convert `year` and `obs_value` to numeric (as the notebook does) before plotting or computing differences.
- Consider dropping NA rows (`df_plot.dropna(subset=['year','obs_value'])`) and sorting by `country, year` before computing `diff()` to avoid unexpected NaNs or misordered diffs.
- The legend is placed outside the axes using `bbox_to_anchor=(1,1)` to avoid overlap.

---

If you want, I can:
- Execute this notebook to regenerate the figures and save them as PNGs, or
- Create a small script that reproduces the two plots and outputs PNGs in a `figures/` folder.
