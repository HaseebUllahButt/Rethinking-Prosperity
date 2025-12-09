# Fertility — `eda_socBuff5.ipynb`

This document is an exact extraction of the notebook `eda_socBuff5.ipynb`. It records the data sources, transformations, and plotting steps used to analyse fertility indicators for the Nordic countries.

**Data sources**
- `dind_cleaned.csv` — Demographic indicators dataset (loaded to `df_dind`).
- `wdi_cleaned.csv` — World Development Indicators cleaned (loaded to `df_wdi`).

Both files are read from the notebook working directory using absolute paths, for example:

```python
import pandas as pd

df_dind = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\dind_cleaned.csv")
df_wdi = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\wdi_cleaned.csv")
```

---

## Notebook workflow and exact steps

1. Copy input dataframe and coerce `Year` to numeric:

```python
# df_dind already loaded
df = df_dind.copy()

# Convert year to numeric
df["Year"] = pd.to_numeric(df["Year"], errors="coerce")
```

2. Select fertility-related columns and drop rows missing `TFR` (Total Fertility Rate):

```python
fert_cols = ["Country", "Year", "TFR", "MAC", "Births1519", "CBR", "Births"]
df_fert = df[fert_cols].dropna(subset=["TFR"])
```

Notes: `TFR` is treated as the primary filter to keep rows relevant for fertility analysis. Other columns included are:
- `MAC`: Mean Age at Childbearing
- `Births1519`: Number of births to ages 15–19
- `CBR`: Crude Birth Rate (births per 1,000 population)
- `Births`: Total births

---

## Plots produced (exact plotting code)

1. TFR trend over time (line plot, markers, one line per country):

```python
plt.figure(figsize=(12,6))
sns.lineplot(data=df_fert, x="Year", y="TFR", hue="Country", marker="o")

plt.axhline(2.1, color="red", linestyle="--", label="Replacement level (2.1)")

plt.title("Total Fertility Rate (TFR) Trend — Nordic Countries")
plt.xlabel("Year")
plt.ylabel("TFR (Children per Woman)")
plt.legend()
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

2. Small multiples (FacetGrid) of TFR per country with replacement-level line added to each subplot:

```python
g = sns.FacetGrid(df_fert, col="Country", col_wrap=3, height=3.5, sharey=True)
g.map_dataframe(sns.lineplot, x="Year", y="TFR", marker="o")

# Add replacement line to each subplot
for ax in g.axes.flatten():
    ax.axhline(2.1, color="red", linestyle="--", linewidth=1)

g.set_titles("{col_name}")
g.set_ylabels("TFR")
g.set_xlabels("Year")
plt.suptitle("TFR Relative to Replacement Level (2.1)", y=1.05)
plt.tight_layout()
plt.show()
```

3. Mean Age at Childbearing (MAC) trend (line plot):

```python
plt.figure(figsize=(12,6))
sns.lineplot(data=df_fert, x="Year", y="MAC", hue="Country", marker="o")

plt.title("Mean Age at Childbearing (MAC) — Nordic Countries")
plt.xlabel("Year")
plt.ylabel("Mean Age at Childbearing")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

4. Crude Birth Rate (CBR) trend (line plot):

```python
plt.figure(figsize=(12,6))
sns.lineplot(data=df_fert, x="Year", y="CBR", hue="Country", marker="o")

plt.title("Crude Birth Rate (Births per 1,000 population) — Nordic Countries")
plt.xlabel("Year")
plt.ylabel("Crude Birth Rate")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

5. Adolescent births (15–19) trend (line plot):

```python
plt.figure(figsize=(12,6))
sns.lineplot(data=df_fert, x="Year", y="Births1519", hue="Country", marker="o")

plt.title("Births to Adolescents (15–19 Years) — Nordic Countries")
plt.xlabel("Year")
plt.ylabel("Number of Births to Ages 15–19")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

6. Total births over time (line plot):

```python
plt.figure(figsize=(12,6))
sns.lineplot(data=df_fert, x="Year", y="Births", hue="Country", marker="o")

plt.title("Total Number of Births — Nordic Countries")
plt.xlabel("Year")
plt.ylabel("Total Births")
plt.grid(alpha=0.3)
plt.tight_layout()
plt.show()
```

---

**Reproducibility notes / tips**
- Ensure `Year` is converted to numeric (the notebook uses `pd.to_numeric(..., errors='coerce')`) before plotting or aggregating.
- The notebook filters rows with missing `TFR` — if you want the other indicators even when `TFR` is missing, change the dropna filter accordingly.
- `plt.tight_layout()` is used throughout to avoid label overlap; the FacetGrid uses `plt.suptitle(..., y=1.05)` to place the overall title.

---

If you'd like, I can:
- Execute the notebook to regenerate and save the figures as PNGs, or
- Produce a single standalone script `fertility_plots.py` that reproduces all figures (and a short `README.md` with run instructions).
