# EDA Societal Buffers 2 — Household Size & Single-Person Households (Documentation)

## Notebook: `eda_socBuff2.ipynb`

## Overview
This notebook analyzes household size (by number of children) and household types (couples, single parents, single-person households, other) using OECD household datasets. It focuses on Nordic countries and produces stacked bar charts and bar plots to compare household composition across countries.

---

## Data Sources
- `oecdhhbysize.csv` — Household counts by number of children (dataset year 2024)
- `oecdtypesofhousehold2021.csv` — Household type breakdowns (dataset year 2021)

Files are loaded from the project `EDA/2` folder.

---

## Step-by-step actions performed in the notebook

1. Import libraries

```python
import pandas as pd
import matplotlib.pyplot as plt
```

2. Load datasets

```python
df_size = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdhhbysize.csv")
df_type = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdtypesofhousehold2021.csv")

# Quick inspection
print(df_size.head())
print(df_size.columns)
print(df_type.head())
print(df_type.columns)
```

3. Filter to Nordic countries

- Define `nordics = ["Denmark", "Finland", "Iceland", "Norway", "Sweden", "Faroe Islands", "Greenland", "Åland"]`.
- Subset both datasets using `.isin(nordics)` and use `.copy()` to avoid chained-assignment issues.

```python
df_size_nordic = df_size[df_size["Country"].isin(nordics)].copy()
df_type_nordic = df_type[df_type["Country"].isin(nordics)].copy()
```

4. Rename columns for clarity

- For the size dataset, rename long column labels to concise keys:
  - `"HH with 0 children"` → `HH_0_children`
  - `"HH with 1 child"` → `HH_1_child`
  - `"HH with 2 children"` → `HH_2_children`
  - `"HH with 3 or more children"` → `HH_3plus_children`
  - `"Proportion (%) of HH with children under 6"` → `HH_with_children_under6_pct`

- For household type dataset, keep a subset of columns and rename them:
  - `Couple households Total` → `Couple_Total`
  - `Couple households With children` → `Couple_WithChildren`
  - `Couple households Without children` → `Couple_WithoutChildren`
  - `Single parent households: Total` → `SingleParent_Total`
  - `Single parent households: Single mother households` → `SingleMother`
  - `Single parent households: Single father households` → `SingleFather`
  - `Single person households` → `SinglePerson`
  - `Other household types` → `OtherHH`

```python
df_size_nordic.rename(columns={...}, inplace=True)
df_type_nordic.rename(columns={...}, inplace=True)
```

5. Convert numeric columns to numeric dtype

- Coerce potential non-numeric entries to NaN using `pd.to_numeric(..., errors='coerce')` on the selected numeric columns:

```python
num_cols_size = ["HH_0_children","HH_1_child","HH_2_children","HH_3plus_children","HH_with_children_under6_pct"]
df_size_nordic[num_cols_size] = df_size_nordic[num_cols_size].apply(pd.to_numeric, errors='coerce')

num_cols_type = ["Couple_Total","Couple_WithChildren","Couple_WithoutChildren",
                 "SingleParent_Total","SingleMother","SingleFather",
                 "SinglePerson","OtherHH"]
df_type_nordic[num_cols_type] = df_type_nordic[num_cols_type].apply(pd.to_numeric, errors='coerce')
```

6. Prepare plotting DataFrames

- For household size (by number of children), set `Country` as index and select the child-count columns:

```python
df_plot = df_size_nordic.set_index("Country")[["HH_0_children","HH_1_child","HH_2_children","HH_3plus_children"]]
```

- For household types, set `Country` as index and select the type columns:

```python
df_plot_type = df_type_nordic.set_index("Country")[["Couple_Total","SingleParent_Total","SinglePerson","OtherHH"]]
```

7. Plotting — Distribution of households by number of children (stacked bar)

- Create a stacked bar chart from `df_plot`:

```python
df_plot.plot(kind='bar', stacked=True, figsize=(10,6), colormap='cividis')
plt.title("Household Distribution by Number of Children — Nordic Countries (2024)")
plt.ylabel("Number of Households")
plt.xlabel("Country")
plt.xticks(rotation=45)
plt.legend(title="HH with children", loc="center left", bbox_to_anchor=(1, 0.5))
plt.tight_layout()
plt.show()
```

- Legend is moved outside the plot (`bbox_to_anchor=(1,0.5)`) to avoid overlap with the bars.

8. Plotting — Proportion of households with children under 6 (bar chart)

```python
plt.figure(figsize=(10,6))
plt.bar(df_size_nordic["Country"], df_size_nordic["HH_with_children_under6_pct"], color="teal")
plt.title("Proportion of Households with Children Under 6 — Nordic Countries (2024)")
plt.ylabel("Percentage (%)")
plt.xlabel("Country")
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()
```

9. Plotting — Household types (stacked bar)

```python
df_plot_type.plot(kind='bar', stacked=True, figsize=(10,6), colormap='magma')
plt.title("Household Types — Nordic Countries (2021)")
plt.ylabel("Number of Households")
plt.xlabel("Country")
plt.xticks(rotation=45)
plt.legend(title="Household Type", loc="center left", bbox_to_anchor=(1, 0.5))
plt.tight_layout()
plt.show()
```

10. Plotting — Proportion of single-person households (bar chart)

```python
plt.figure(figsize=(10,6))
plt.bar(df_type_nordic["Country"], df_type_nordic["SinglePerson"], color="orange")
plt.title("Single-Person Households — Nordic Countries (2021)")
plt.ylabel("Number of Households")
plt.xlabel("Country")
plt.xticks(rotation=45)
plt.grid(axis='y', alpha=0.3)
plt.tight_layout()
plt.show()
```

---

## Notes, Data Quality & Recommendations

- The notebook uses `.copy()` when subsetting to avoid chained-assignment warnings — good practice.
- Numeric coercion (`errors='coerce'`) helps avoid plotting issues but creates NaNs; inspect `df.isnull().sum()` if many values become NaN.
- Consider converting absolute counts into percentages of total households if countries differ greatly in size, to aid cross-country comparison.
- The legend is placed outside plots to prevent overlap; `plt.tight_layout()` is used to avoid clipping.

---

## Outputs
- Stacked bar: Household distribution by number of children (2024) for Nordic countries
- Bar chart: Proportion of households with children under 6 (2024)
- Stacked bar: Household types (2021)
- Bar chart: Single-person households (2021)

---

**Document created:** `eda_socBuff2_documentation.md` — summarizes all data cleaning, filtering and plotting steps executed in `eda_socBuff2.ipynb`.
