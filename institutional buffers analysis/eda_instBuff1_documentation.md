# EDA Institutional Buffers 1 - GDP per Capita & Long-Run Growth Analysis

## Overview

This notebook performs an exploratory data analysis (EDA) on GDP per capita trends across Nordic countries using two complementary datasets: Maddison historical GDP data and World Development Indicators (WDI) data.

---

## Data Processing Steps

### Step 1: Import Libraries and Load Datasets

**Purpose:** Import necessary libraries and load the cleaned GDP datasets.

```python
import pandas as pd
import matplotlib.pyplot as plt

# Load datasets
maddison_gdp = pd.read_csv('D:\\sem 5\\Data Visualization\\project\\EDA\\2\\gdp_cleaned.csv')
wdi_gdp = pd.read_csv('D:\\sem 5\\Data Visualization\\project\\EDA\\2\\wdi_cleaned.csv')
```

**What happens:**
- Imports pandas for data manipulation
- Imports matplotlib for visualization
- Loads Maddison dataset (historical GDP per capita)
- Loads WDI dataset (World Development Indicators economic data)

---

### Step 2: Initial Data Exploration

**Purpose:** Examine the structure and content of both datasets before merging.

```python
maddison_gdp.head()
wdi_gdp.head()
```

**What happens:**
- Displays first 5 rows of Maddison GDP dataset
- Displays first 5 rows of WDI dataset
- Allows verification of column structure and data format

**Key observations:**
- Both datasets contain country, year, and value columns
- Data spans different time periods and indicators
- Datasets need to be merged for comprehensive analysis

---

### Step 3: Merge Datasets

**Purpose:** Combine Maddison and WDI data on common keys (Country and Year) for comprehensive analysis.

```python
gdp_merged = pd.merge(
    maddison_gdp,
    wdi_gdp,
    left_on=['Country', 'Year'],
    right_on=['Country Name', 'Year'], 
    how='inner'
)
```

**Merge Details:**
- **Left dataset:** Maddison GDP (uses 'Country' and 'Year' columns)
- **Right dataset:** WDI data (uses 'Country Name' and 'Year' columns)
- **Join type:** Inner join - only keep rows where both datasets have matching data
- **Keys:** Country name and Year
- **Result:** Combined dataset with both GDP per capita and WDI indicators

**Data loss note:** Inner join keeps only years/countries present in BOTH datasets, ensuring data quality

---

### Step 4: Clean Merged Dataset

**Purpose:** Remove unnecessary columns and standardize the merged dataset.

```python
# Drop unnecessary columns
gdp_merged = gdp_merged.drop(columns=['Code', 'Country'])
```

**What happens:**
- Removes duplicate 'Code' column (redundant after merge)
- Removes duplicate 'Country' column (using 'Country Name' instead)
- Reduces dataset complexity

---

### Step 5: Rename Columns

**Purpose:** Standardize column naming for clarity and consistency.

```python
gdp_merged = gdp_merged.rename(columns={'Value': 'Indicator Value'})
```

**Changes:**
- 'Value' → 'Indicator Value' (more descriptive of the WDI indicator values)

---

### Step 6: Reorder Columns

**Purpose:** Arrange columns in a logical, readable order for analysis.

```python
new_order = gdp_merged[['Country Name', 'Country Code', 'Year', 'GDP per capita', 'Indicator Name', 'Indicator Code', 'Indicator Value']]
gdp = gdp_merged[new_order.columns]
```

**Column Order:**
1. `Country Name` - Country identifier
2. `Country Code` - 3-letter country code
3. `Year` - Time period
4. `GDP per capita` - Maddison GDP per capita value
5. `Indicator Name` - WDI indicator description
6. `Indicator Code` - WDI indicator code
7. `Indicator Value` - WDI indicator value

**Benefit:** Logical organization makes data easier to explore and understand

---

### Step 7: Verify Data Structure

**Purpose:** Check final merged dataset and identify available indicators.

```python
gdp.head()
gdp['Indicator Name'].unique()
```

**What happens:**
- Displays first 5 rows of final merged dataset
- Shows all unique WDI indicators in the merged dataset
- Verifies merge was successful and contains expected data

---

## Analysis and Visualization

### Step 8: Visualize GDP per Capita Trends

**Purpose:** Create line plot showing GDP per capita evolution over time for all Nordic countries.

```python
import matplotlib.pyplot as plt

# Filter for Nordic countries
nordic_countries = ['Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden', 'Faroe Islands', 'Greenland', 'Åland']
df_nordic = gdp[gdp['Country Name'].isin(nordic_countries)]

# Plot GDP per capita for each country
plt.figure(figsize=(12,6))
colors = ["#0C6276", "#DA770E", "#0C8E54", "#5F4A85", "#C323BB", "#C63F3F", "#ACAA46", "#7497CD"]
for country, color in zip(nordic_countries, colors):
    country_data = df_nordic[df_nordic['Country Name'] == country]
    plt.plot(country_data['Year'], country_data['GDP per capita'], label=country, linewidth=2, color=color)

plt.title('GDP per Capita of Nordic Countries Over Time')
plt.xlabel('Year')
plt.ylabel('GDP per Capita')
plt.legend()
plt.grid(True)
plt.show()
```

**Visualization Details:**

- **Type:** Line plot
- **Size:** 12 inches wide × 6 inches tall
- **X-axis:** Year (time progression)
- **Y-axis:** GDP per capita (economic output per person)
- **Series:** One line per Nordic country
- **Colors:** Distinct color for each country for visual differentiation
- **Styling:**
  - Line width: 2 pixels for clarity
  - Grid enabled for easier value reading
  - Legend shows country labels
  - Title describes the analysis

**Purpose of visualization:**
- Compare GDP per capita trends across Nordic countries
- Identify periods of growth or decline
- Highlight relative economic performance between countries
- Visualize long-run economic growth patterns

---

## Data Quality and Considerations

### Merge Characteristics

- **Join type:** Inner join ensures only valid country-year combinations
- **Data alignment:** Both datasets filtered to Nordic countries before this analysis
- **Temporal coverage:** Depends on overlap between Maddison and WDI data
- **Completeness:** Potential gaps where one dataset has missing years

### Variables in Final Dataset

1. **GDP per capita (Maddison)** - Historical data spanning centuries, constant prices
2. **Indicator Name/Code (WDI)** - Various economic indicators from World Development Indicators
3. **Indicator Value (WDI)** - Values for corresponding WDI indicators
4. **Country identifiers** - Name and standardized code

### Potential Analysis Extensions

- **Growth rate calculation:** Calculate year-over-year or decade-over-decade GDP growth
- **Convergence analysis:** Test if Nordic countries' GDP per capita is converging
- **Comparative analysis:** Compare Nordic GDP per capita with non-Nordic countries
- **Correlation analysis:** Examine relationship between GDP and WDI indicators
- **Statistical modeling:** Fit trend lines or growth models to GDP data

---

## Output and Next Steps

### Current Output
- Merged and cleaned dataset (`gdp`) with combined Maddison and WDI data
- Line plot visualization of GDP per capita trends over time

### Potential Outputs for Further Analysis
- GDP growth rate calculations
- Statistical summaries by country
- Correlation matrices between GDP and other indicators
- Additional visualizations (bar charts, scatter plots, heatmaps)

---

## Technical Notes

### Column Preservation
- Maintains all WDI indicators present in the merged data
- Allows for flexible analysis of multiple economic indicators alongside GDP

### Filtering Strategy
- Filters visualized data to Nordic countries already present in dataset
- Uses `isin()` for efficient country-based filtering

### Visualization Parameters
- Fixed figure size ensures consistency
- Custom color palette provides visual distinction between countries
- Line plot style suitable for time-series data

---

## Summary

This analysis provides a foundational exploratory data analysis of GDP per capita trends in Nordic countries by:

1. **Loading** two complementary GDP datasets (Maddison and WDI)
2. **Merging** datasets on country and year for comprehensive coverage
3. **Cleaning** the merged data by removing duplicates and standardizing names
4. **Organizing** columns in logical order for analysis
5. **Visualizing** GDP per capita trends across all Nordic countries over time

The result is a clean, merged dataset ready for further statistical analysis and a preliminary visualization showing long-run GDP growth patterns across the Nordic region.

---

**Analysis Type:** Exploratory Data Analysis (EDA)  
**Focus:** GDP per Capita trends in Nordic countries  
**Data Sources:** Maddison Project, World Development Indicators  
**Geographic Scope:** Nordic countries and territories  
**Key Variable:** GDP per capita (constant prices)
