# EDA Institutional Buffers 2 - Inequality Levels Analysis

## Overview

This notebook performs an exploratory data analysis on income inequality levels across Nordic countries. It examines inequality through multiple lenses: Gini index trends, income distribution by percentiles, and the effectiveness of redistribution policies (comparing pre-tax and post-tax inequality).

**Primary Data Source:** WID (Wealth Inequality Database)  
**Complementary Sources:** WDI (World Development Indicators), OECD Social Indicators  
**Geographic Focus:** Nordic countries

---

## Analysis Objectives

1. **Measure inequality levels** using the Gini index
2. **Analyze income distribution** across percentile groups (Bottom 50%, Middle 40%, Top 10%, Top 1%, etc.)
3. **Assess redistribution effectiveness** by comparing pre-tax and post-tax inequality
4. **Compare inequality trends** across individual Nordic countries
5. **Link inequality data** to macroeconomic and social indicators

---

## Data Sources and Merging Strategy

### Datasets Used

1. **WID Summary Table (Primary)**
   - Gini index
   - Top 1%, 5%, 10% income shares
   - Other income distribution measures
   - Pre-tax and post-tax income data

2. **WDI (World Development Indicators - Complementary)**
   - GDP per capita
   - Population
   - Economic growth rates
   - Provides macroeconomic context

3. **OECD Social Support (Optional)**
   - Social protection spending
   - Welfare indicators
   - Links inequality to institutional redistribution

### Merge Strategy

- **Primary merge:** WID with WDI on Country and Year (inner join)
- **Optional secondary merge:** Result with OECD Social Protection data
- **Join type:** Inner join ensures only valid country-year combinations with complete data

---

## Data Processing Steps

### Step 1: Import Libraries and Load Datasets

**Purpose:** Import analysis tools and load the three main datasets.

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets
wid = pd.read_csv('D:\\sem 5\\Data Visualization\\project\\EDA\\2\\wid_cleaned.csv')
wdi = pd.read_csv('D:\\sem 5\\Data Visualization\\project\\EDA\\2\\wdi_cleaned.csv')
oecd = pd.read_csv('D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdsocial_cleaned.csv')
```

**What happens:**
- Imports pandas for data manipulation
- Imports matplotlib for visualization
- Imports seaborn for enhanced statistical plots
- Loads WID cleaned dataset (wealth inequality)
- Loads WDI cleaned dataset (development indicators)
- Loads OECD cleaned dataset (social indicators)

---

### Step 2: Initial Data Exploration

**Purpose:** Examine structure and content of all three datasets.

```python
wid.head()
wdi.head()
oecd.head()
```

**What happens:**
- Displays first 5 rows of each dataset
- Allows verification of column structure
- Identifies available variables and data format
- Confirms data was properly cleaned

---

### Step 3: Merge WID with WDI

**Purpose:** Combine WID inequality data with WDI economic indicators on country and year.

```python
ineq_merged = pd.merge(
    wid,
    wdi,
    left_on=['Country'],
    right_on=['Country Name'], 
    how='inner'
)
```

**Merge Details:**
- **Left dataset:** WID (uses 'Country' column)
- **Right dataset:** WDI (uses 'Country Name' column)
- **Join type:** Inner join - only keeps countries present in both datasets
- **Key columns:** Country identifiers
- **Result:** Combined dataset with inequality measures and economic indicators

**Note:** OECD merge is commented out but available for optional secondary analysis

---

### Step 4: Drop Duplicate Country Code Column

**Purpose:** Remove redundant country code columns after merge.

```python
ineq_merged = ineq_merged.drop(columns=['Country Code_x'])
```

**What happens:**
- Removes 'Country Code_x' (from WID dataset)
- Keeps 'Country Code_y' (from WDI dataset) which will be renamed
- Eliminates duplicate information

---

### Step 5: Standardize Column Names

**Purpose:** Rename key columns for clarity and consistency.

```python
ineq_merged = ineq_merged.rename(columns={
    'Country Code_y': 'Country Code', 
    'Year_x': 'Time Period WID', 
    'Year_y': 'Year WDI', 
    'Value': 'Indicator Value'
})
```

**Changes:**
- `Country Code_y` → `Country Code` (standard identifier)
- `Year_x` → `Time Period WID` (WID time data)
- `Year_y` → `Year WDI` (WDI time data)
- `Value` → `Indicator Value` (more descriptive)

**Rationale:** Preserves both year columns since WID and WDI may have different temporal coverage

---

### Step 6: Drop Duplicate Country Name

**Purpose:** Remove redundant country identifier after merge.

```python
ineq_merged = ineq_merged.drop(columns=['Country Name'])
```

**What happens:**
- Removes 'Country Name' column from WDI (duplicate of 'Country' from WID)
- Keeps single 'Country' identifier
- Reduces dataset complexity

---

### Step 7: Examine Column Structure

**Purpose:** Review final merged dataset structure before reordering.

```python
ineq_merged.columns
```

**What happens:**
- Displays all column names after merging and cleaning
- Used to determine logical column order for final dataset

---

### Step 8: Reorder Columns for Logical Flow

**Purpose:** Arrange columns in meaningful order for analysis workflow.

```python
new_order = ineq_merged[[
    'Country Code', 'Country', 'Time Period WID', 'Year WDI', 
    'Short name of variable', 'Type(s) of variable',
    'Variable category', 'Variable level(s)', 'Age groups', 'Population categories', 
    'WID.world code', 'Percentiles',
    'Years available for these percentiles', 
    'Indicator Name', 'Indicator Code', 'Indicator Value'
]]
ineq = ineq_merged[new_order.columns]
```

**Column Order Logic:**
1. **Identifiers:** Country Code, Country, Time periods
2. **WID-specific metadata:** Variable name, type, category, level, demographics
3. **Technical codes:** WID.world code, Percentiles, Available years
4. **WDI indicators:** Indicator Name, Code, Value

**Benefit:** Groups related information together for easier navigation and analysis

---

### Step 9: Verify Merged Dataset

**Purpose:** Confirm merge was successful and inspect final structure.

```python
ineq.head()
```

**What happens:**
- Displays first 5 rows of final merged dataset
- Verifies all columns are present and data is properly structured

---

## Analysis and Visualization

### Analysis 1: Search for Gini Index Data

**Purpose:** Identify and extract Gini index rows for inequality measurement.

```python
gini_rows = ineq[ineq['Indicator Name'].str.contains('Gini', case=False, na=False)]
gini_rows
```

**What happens:**
- Filters dataset for rows containing "Gini" in Indicator Name (case-insensitive)
- Excludes NaN values
- Returns all Gini-related records
- Allows identification of available Gini measures

---

### Visualization 1: Nordic Average Gini Trend

**Purpose:** Show overall inequality trend across all Nordic countries combined.

```python
gini = ineq[ineq["Indicator Name"] == "Gini index"]

# Compute Nordic mean per year
nordic_mean = gini.groupby("Year WDI")["Indicator Value"].mean().reset_index()

plt.figure(figsize=(10,5))
plt.plot(nordic_mean["Year WDI"], nordic_mean["Indicator Value"], linewidth=3)

plt.title("Overall Nordic Gini Index (Average Across Countries)")
plt.xlabel("Year")
plt.ylabel("Gini Index")
plt.grid(True)
plt.show()
```

**Visualization Details:**
- **Type:** Line plot
- **Data:** Mean Gini index across all Nordic countries by year
- **X-axis:** Year
- **Y-axis:** Gini Index (0-100, where 0=perfect equality, 100=perfect inequality)
- **Styling:** 3-pixel line width for clarity, grid enabled

**Interpretation:**
- Trend shows whether Nordic inequality is increasing, decreasing, or stable
- High values indicate greater inequality
- Low values indicate more egalitarian income distribution

---

### Visualization 2: Individual Country Gini Trends

**Purpose:** Compare Gini index trends across individual Nordic countries.

```python
plt.figure(figsize=(12,6))

nordic_codes = gini["Country Code"].unique()

for c in nordic_codes:
    data = gini[gini["Country Code"] == c].sort_values("Year WDI")
    plt.plot(data["Year WDI"], data["Indicator Value"], label=c)

plt.title("Gini Index Trend for Each Nordic Country")
plt.xlabel("Year")
plt.ylabel("Gini Index")
plt.legend(title="Country")
plt.grid(True)
plt.show()
```

**Visualization Details:**
- **Type:** Multi-line plot
- **Series:** One line per Nordic country (identified by country code)
- **Size:** 12×6 inches
- **Styling:** Sorted data by year for proper line continuity, legend shows country codes, grid enabled

**Purpose:**
- Compare inequality levels between Nordic countries
- Identify which countries have higher/lower inequality
- Observe convergence or divergence patterns
- Detect country-specific inequality trends

---

### Analysis 2: Categorize Income Distribution by Percentiles

**Purpose:** Group percentile ranges into meaningful income distribution categories.

```python
mapping = {
    "p0p50": "Bottom 50%",
    "p50p90": "Middle 40%",
    "p90p99": "Top 10%",
    "p99p100": "Top 1%",
    "p99.9p100": "Top 0.1%",
    "p99.99p100": "Top 0.01%"
}

def categorize_percentile(p):
    p = p.lower()
    
    if "p0p50" in p:
        return "Bottom 50%"
    if ("p50p90" in p) or ("p0p100" in p):
        return "Middle 40%"
    if ("p90p99" in p) or ("p90p95" in p) or ("p95p99" in p):
        return "Top 10%"
    if ("p99p100" in p) or ("p95p100" in p):
        return "Top 1%"
    if ("p99.9p100" in p) or ("p99.5p100" in p):
        return "Top 0.1%"
    if ("p99.99p100" in p):
        return "Top 0.01%"
    
    return None

ineq["Percentile_Group"] = ineq["Percentiles"].apply(categorize_percentile)
ineq_clean = ineq.dropna(subset=["Percentile_Group"])
```

**What happens:**
- Creates categorization function for percentile ranges
- Maps specific percentile codes to income groups
- Handles variations in percentile naming conventions
- Applies function to create new `Percentile_Group` column
- Removes rows without valid categorization

**Categories Created:**
- **Bottom 50%:** p0p50 (poorest half of population)
- **Middle 40%:** p50p90 (middle income earners)
- **Top 10%:** p90p99 (upper income earners)
- **Top 1%:** p99p100 (highest income earners)
- **Top 0.1%:** p99.9p100 (ultra-wealthy)
- **Top 0.01%:** p99.99p100 (richest individuals)

---

### Visualization 3: Income Distribution by Percentile Groups

**Purpose:** Show income share trends for different segments of income distribution.

```python
plt.figure(figsize=(12,6))

for group in ineq_clean["Percentile_Group"].unique():
    subset = ineq_clean[ineq_clean["Percentile_Group"] == group]
    mean_series = subset.groupby("Year WDI")["Indicator Value"].mean()
    plt.plot(mean_series.index, mean_series.values, label=group)

plt.title("Nordic Income Distribution by Main Percentile Groups")
plt.xlabel("Year")
plt.ylabel("Income Share (%)")
plt.grid(True)

# Legend outside the plot
plt.legend(bbox_to_anchor=(1.05, 1), loc='upper left', title="Percentile Groups")
plt.tight_layout()
plt.show()
```

**Visualization Details:**
- **Type:** Multi-line plot
- **Series:** One line per income percentile group
- **X-axis:** Year
- **Y-axis:** Income Share (percentage)
- **Styling:** Legend positioned outside plot to avoid overlapping, grid enabled, tight layout for proper spacing

**Purpose:**
- Visualize how income is distributed across population segments
- Show income concentration trends
- Identify if top income groups are capturing increasing/decreasing share
- Observe redistribution effects over time

**Interpretation:**
- Rising top percentile lines = increasing income concentration
- Falling bottom percentile lines = declining income for poorest
- Stable lines = stable income distribution

---

### Analysis 3: Extract Pre-tax and Post-tax Inequality Data

**Purpose:** Identify records for pre-tax and post-tax income to measure redistribution effectiveness.

```python
pre_tax = ineq[ineq["Short name of variable"].str.contains("pre", case=False)]
post_tax = ineq[ineq["Short name of variable"].str.contains("post", case=False)]

pre = pre_tax.groupby("Year WDI")["Indicator Value"].mean()
post = post_tax.groupby("Year WDI")["Indicator Value"].mean()
```

**What happens:**
- Filters for rows containing "pre" in variable name (pre-tax income inequality)
- Filters for rows containing "post" in variable name (post-tax income inequality)
- Groups by year and calculates mean inequality for each period
- Results in two time series: pre-tax and post-tax inequality

**Interpretation:**
- Pre-tax inequality reflects market outcomes
- Post-tax inequality reflects outcomes after taxes and transfers
- Difference indicates redistribution effect

---

### Visualization 4: Redistribution Effectiveness

**Purpose:** Show the gap between pre-tax and post-tax inequality, demonstrating redistribution impact.

```python
plt.figure(figsize=(12,5))
plt.plot(pre.index, pre.values, label="Pre-tax Inequality")
plt.plot(post.index, post.values, label="Post-tax Inequality")
plt.fill_between(pre.index, pre.values, post.values, alpha=0.2)

plt.title("Redistribution Effectiveness – Nordics")
plt.xlabel("Year")
plt.ylabel("Inequality (Index)")
plt.legend()
plt.grid(True)
plt.show()
```

**Visualization Details:**
- **Type:** Multi-line plot with filled area
- **Series 1:** Pre-tax inequality (market distribution)
- **Series 2:** Post-tax inequality (after redistribution)
- **Filled area:** Visual representation of redistribution gap (semi-transparent)
- **Size:** 12×5 inches
- **Styling:** Legend shows data sources, grid enabled

**Purpose:**
- Visualize the magnitude of redistribution policies
- Show how taxes and transfers reduce inequality
- Demonstrate Nordic commitment to income redistribution
- Observe if redistribution effectiveness changes over time

**Interpretation:**
- **Larger gap** = more effective redistribution through taxes/transfers
- **Smaller gap** = less redistribution or weaker policies
- **Narrowing gap** = reduced redistribution effectiveness
- **Widening gap** = increasing redistribution effort

---

## Key Findings and Insights

### Inequality Measurement

- **Gini Index:** Primary measure of overall income inequality
- **Percentile shares:** Show how income is concentrated at top of distribution
- **Pre vs. Post-tax:** Reveals policy effectiveness in reducing inequality

### Nordic Context

- Nordic countries typically show:
  - Relatively low Gini indices compared to global average
  - Significant redistribution through taxes and transfers
  - Substantial safety nets and social protection
  - More equal income distribution than most developed nations

### Redistribution Effectiveness

The gap between pre-tax and post-tax inequality demonstrates:
- Strong social safety nets
- Progressive taxation systems
- Active labor market policies
- Universal social services

---

## Data Quality and Considerations

### Merge Characteristics

- **Inner join:** Only includes countries/years in both datasets
- **Temporal alignment:** WID and WDI may have different temporal coverage
- **Data completeness:** Depends on availability of both datasets

### Percentile Categorization

- **Pattern matching:** Uses string contains to identify percentile ranges
- **Fallback handling:** Accounts for variations in naming conventions
- **Incomplete categorization:** Some percentile definitions may not be captured

### Limitations

- **Data availability:** Not all countries/years have complete data
- **Variable selection:** Pre/post-tax identification relies on variable naming
- **OECD merge:** Optional secondary analysis not included in current visualization
- **Temporal gaps:** May have years missing data for some countries

---

## Technical Notes

### Filtering Strategies

- **Case-insensitive matching:** Uses `.str.contains(..., case=False)` for robust filtering
- **NaN handling:** Excludes null values with `na=False`
- **Groupby operations:** Aggregates to country or percentile group level

### Data Transformations

- **Percentile categorization:** String-based logic for flexible pattern matching
- **Year-based aggregation:** Calculates means across countries by year
- **Sorting:** Ensures data is sorted by year for proper line continuity

### Visualization Techniques

- **Multi-line plots:** Compare trends across multiple series
- **Area fill:** Visual representation of gaps/differences
- **Legend positioning:** Moved outside plot to prevent overlapping data
- **Tight layout:** Ensures all elements fit properly in figure

---

## Summary

This analysis provides a comprehensive exploratory examination of income inequality in Nordic countries through:

1. **Loading and merging** WID inequality data with WDI economic indicators
2. **Extracting and analyzing** Gini index trends (overall and by country)
3. **Categorizing income distribution** across percentile groups
4. **Measuring redistribution effectiveness** by comparing pre-tax and post-tax inequality
5. **Visualizing multiple perspectives** of inequality measurement

The result is a multi-dimensional view of Nordic inequality patterns, showing:
- Overall inequality levels and trends
- Country-specific inequality comparisons
- Income concentration patterns
- Effectiveness of redistribution policies

---

**Analysis Type:** Exploratory Data Analysis (EDA) - Income Inequality  
**Primary Focus:** Gini index, income distribution, redistribution effectiveness  
**Data Sources:** WID (Wealth Inequality Database), WDI, OECD  
**Geographic Scope:** Nordic countries  
**Key Variables:** Gini index, income percentile shares, pre-tax/post-tax inequality
