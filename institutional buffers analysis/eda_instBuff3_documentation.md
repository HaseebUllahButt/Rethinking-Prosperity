# EDA Institutional Buffers 3 - Urbanization Quality Analysis

## Overview

This notebook performs an exploratory data analysis on urbanization trends and their relationship with social support in Nordic countries. It examines urban population growth, urbanization patterns, and explores the connection between urbanization levels and perceived lack of social support.

**Primary Data Sources:** WUP (World Urbanization Prospects), Population data  
**Complementary Sources:** OECD Social Indicators  
**Geographic Focus:** Nordic countries  
**Key Metric:** Urban population percentage and social support

---

## Analysis Objectives

1. **Measure urbanization trends** in Nordic countries over time
2. **Compare urbanization levels** across individual Nordic countries
3. **Track urban population growth** and demographic shifts
4. **Correlate urbanization** with social support availability
5. **Visualize relationships** between urban development and social indicators

---

## Data Processing Steps

### Step 1: Import Libraries and Load Datasets

**Purpose:** Import analysis tools and load urbanization and population datasets.

```python
import pandas as pd
import matplotlib.pyplot as plt

urb = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\urb_cleaned.csv")
pop = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\pop_cleaned.csv")
```

**What happens:**
- Imports pandas for data manipulation
- Imports matplotlib for visualization
- Loads urbanization cleaned dataset (WUP data with urban statistics)
- Loads population cleaned dataset (demographic data)

---

### Step 2: Initial Data Exploration

**Purpose:** Examine structure and content of both datasets.

```python
urb.head()
pop.head()
```

**What happens:**
- Displays first 5 rows of urbanization dataset
- Displays first 5 rows of population dataset
- Verifies data was properly cleaned
- Identifies available columns and data format

---

### Step 3: Merge Urbanization and Population Datasets

**Purpose:** Combine urbanization data with population data on matching country and year.

```python
merged = pd.merge(
    urb,
    pop,
    left_on=['Country', 'Year'],
    right_on=['Country', 'Year'], 
    how='inner'
)
```

**Merge Details:**
- **Left dataset:** Urbanization data (uses 'Country' and 'Year')
- **Right dataset:** Population data (uses 'Country' and 'Year')
- **Join type:** Inner join - only keeps rows where both datasets have data
- **Keys:** Country and Year (exact matching)
- **Result:** Combined dataset with urbanization and population metrics

---

### Step 4: Remove Duplicate Country Code Column

**Purpose:** Eliminate redundant country code columns after merge.

```python
merged = merged.drop(columns=['Country Code_y'])
```

**What happens:**
- Removes 'Country Code_y' (from population dataset)
- Keeps 'Country Code_x' (from urbanization dataset) which will be renamed
- Reduces dataset complexity

---

### Step 5: Rename Country Code Column

**Purpose:** Standardize column name after removing duplicate.

```python
merged = merged.rename(columns={'Country Code_x': 'Country Code'})
```

**Changes:**
- `Country Code_x` → `Country Code` (standard identifier)

---

### Step 6: Examine Column Structure

**Purpose:** Review all columns in merged dataset before reordering.

```python
merged.columns
```

**What happens:**
- Displays all column names from both datasets
- Used to determine logical column order for final dataset

---

### Step 7: Reorder Columns for Logical Flow

**Purpose:** Arrange columns in meaningful order for analysis workflow.

```python
new_order = merged[[
    'Country Code', 'Country', 'Year', 'LocID', 'Index', 'Notes', 'ISO2_Code',
    'SDMX_Code', 'LocType', 'LocTypeName', 'ParentID', 'Category_order',
    'Category', 'Pop_1Jan', 'AREA_km2_1Jan', 'BU_km2_1Jan',
    'BU_m2_per_person_1Jan', 'percPop_1Jan', 'percAREA_km2_1Jan',
    'percBU_km2_1Jan', 'TimeMid', 'Pop', 'AREA_km2', 'BU_km2',
    'BU_m2_per_capita', 'percPop', 'percAREA_km2', 'percBU_km2', 'Pop_rate',
    'AREA_km2_rate', 'BU_km2_rate', 'percPop_rate', 'percAREA_km2_rate',
    'percBU_km2_rate', 'Population'
]]
merged_data = merged[new_order.columns]
```

**Column Organization:**
1. **Identifiers:** Country Code, Country, Year, Location IDs
2. **Metadata:** Index, Notes, ISO codes, Location type information
3. **January snapshot:** Population and area metrics as of January 1
4. **Calculated metrics (January):** Percentages and per-capita values
5. **Mid-year metrics:** Central year population and area figures
6. **Calculated metrics (mid-year):** Percentages and per-capita values
7. **Rate of change:** Growth rates for various metrics
8. **Population reference:** Total population from population dataset

**Key columns for analysis:**
- `percPop` - Percentage of urban population (mid-year)
- `Pop` - Urban population count
- `Population` - Total population reference

---

### Step 8: Filter for Nordic Countries

**Purpose:** Restrict analysis to Nordic countries only.

```python
nordic_countries = ['Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden', 'Faroe Islands', 'Greenland', 'Åland']
df = merged_data[merged_data['Country'].isin(nordic_countries)].copy()
```

**What happens:**
- Filters merged dataset to include only Nordic countries
- Creates independent copy to avoid modifying original data
- Prepares subset for Nordic-specific analysis

---

## Analysis and Visualization

### Analysis 1: Prepare Pivot Table for Urban Population Percentage

**Purpose:** Reorganize data to facilitate comparison of urbanization percentages across countries.

```python
df_pivot = df.pivot_table(
    index='Year',
    columns='Country',
    values='percPop',
    aggfunc='mean'
)
```

**What happens:**
- Creates pivot table with:
  - **Index:** Years
  - **Columns:** Country names
  - **Values:** Urban population percentage (`percPop`)
  - **Aggregation:** Mean (handles potential duplicates for same year/country)
- Result: Matrix showing urbanization % for each country by year

**Structure:**
```
           Denmark  Finland  Iceland  ...  Sweden
Year
1950       50.1     45.2     62.3   ...   67.5
1951       50.5     45.8     62.8   ...   67.8
...
```

---

### Analysis 2: Aggregate Population Data and Handle Duplicates

**Purpose:** Prepare clean urban population data for visualization across multiple countries.

```python
agg_data = merged_data.groupby(['Country', 'Year'], as_index=False)['Pop'].mean()

nordic_countries = ['Denmark', 'Finland', 'Iceland', 'Norway', 'Sweden']
agg_data = agg_data[agg_data['Country'].isin(nordic_countries)]
```

**What happens:**
- Groups by Country and Year
- Calculates mean urban population for each country-year combination
- Handles potential duplicate entries
- Filters to main Nordic countries (5 core countries)

---

### Visualization 1: Urban Population Trends by Country

**Purpose:** Show urban population growth trends for each Nordic country.

```python
plt.figure(figsize=(12,6))

for country in nordic_countries:
    country_data = agg_data[agg_data['Country'] == country]
    plt.plot(country_data['Year'], country_data['Pop'], label=country, linewidth=2)

plt.title(f'Urban Population Trend in {country}')
plt.xlabel('Year')
plt.ylabel('Urban Population')
plt.legend(title='Country', bbox_to_anchor=(1.05, 1), loc='upper left')
plt.grid(True)
plt.show()
```

**Visualization Details:**
- **Type:** Multi-line plot
- **Size:** 12×6 inches
- **X-axis:** Year
- **Y-axis:** Urban population (absolute numbers)
- **Series:** One line per Nordic country
- **Styling:**
  - 2-pixel line width
  - Legend positioned outside plot
  - Grid enabled for readability

**Purpose:**
- Compare urban population growth across Nordic countries
- Identify fastest-growing urban centers
- Observe demographic transition patterns
- Detect urbanization acceleration or deceleration

---

### Visualization 2: Nordic Mean Urbanization with Range

**Purpose:** Show average urbanization trend across Nordic countries with variability band.

```python
plt.figure(figsize=(12,6))
plt.plot(df_pivot.index, df_pivot.mean(axis=1), color='blue', linewidth=3, label='Nordic Mean')
plt.fill_between(df_pivot.index, df_pivot.min(axis=1), df_pivot.max(axis=1), color='lightblue', alpha=0.3, label='Range (min-max)')

plt.title('Urban Population Trend in Nordic Countries')
plt.xlabel('Year')
plt.ylabel('Urban Population (%)')
plt.legend()
plt.grid(True)
plt.show()
```

**Visualization Details:**
- **Type:** Line plot with filled area band
- **Size:** 12×6 inches
- **X-axis:** Year
- **Y-axis:** Urban population percentage
- **Main line:** Mean urbanization across all Nordic countries (blue, 3-pixel width)
- **Filled area:** Range between minimum and maximum urbanization rates
- **Styling:**
  - Semi-transparent fill (alpha=0.3)
  - Light blue color
  - Grid enabled
  - Legend identifies both line and band

**Purpose:**
- Show overall Nordic urbanization trend
- Visualize convergence or divergence of urbanization rates
- Identify periods of rapid urbanization or stabilization
- Display variation between countries at each time point

**Interpretation:**
- **Rising line:** Overall urbanization increasing
- **Narrowing band:** Countries becoming more similar in urbanization
- **Widening band:** Growing differences in urbanization rates between countries

---

### Step 9: Load OECD Social Support Dataset

**Purpose:** Prepare social support data for correlation analysis with urbanization.

```python
soc = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdsocial_cleaned.csv")
soc.head()
```

**What happens:**
- Loads OECD social indicators dataset
- Displays first 5 rows
- Verifies data availability and structure

---

### Analysis 3: Extract Lack of Social Support Data

**Purpose:** Filter OECD data for the specific indicator: "Lack of social support".

```python
oecd_social = soc[soc['measure'] == 'Lack of social support'].copy()

oecd_social.rename(columns={'obs_value':'lack_social_support'}, inplace=True)
```

**What happens:**
- Filters for rows where measure equals 'Lack of social support'
- Renames 'obs_value' column to 'lack_social_support' for clarity
- Creates independent copy to preserve original data

**Result:** Dataset containing only lack of social support observations

---

### Step 10: Merge Urbanization with Social Support Data

**Purpose:** Combine urbanization and social support data for correlation analysis.

```python
combined = pd.merge(
    urb,
    oecd_social,
    left_on=['Country', 'Year'],
    right_on=['country', 'year'],
    how='inner'
)
```

**Merge Details:**
- **Left dataset:** Urbanization data
- **Right dataset:** OECD social support data
- **Join type:** Inner join - only keeps matching countries and years
- **Keys:** Country and Year (handles column name differences)
- **Result:** Combined dataset with both urbanization and social support metrics

---

### Analysis 4: Aggregate by Year for Trend Analysis

**Purpose:** Calculate average values across Nordic countries by year.

```python
combined['Year'] = combined['Year'].astype(int)

nordic_mean = combined.groupby('Year').agg({
    'percPop': 'mean',
    'lack_social_support': 'mean'
}).reset_index()
```

**What happens:**
- Converts Year to integer type for proper sorting
- Groups data by Year
- Calculates mean urbanization percentage across countries
- Calculates mean lack of social support across countries
- Creates clean aggregated dataset with yearly averages

---

### Visualization 3: Dual-Axis Plot - Urbanization vs Social Support

**Purpose:** Visualize relationship between urbanization and lack of social support over time.

```python
fig, ax1 = plt.subplots(figsize=(10,6))

# Urbanization (left axis)
ax1.plot(nordic_mean['Year'], nordic_mean['percPop'], color='tab:blue', linewidth=2, label='Urban Population (%)')
ax1.set_xlabel('Year')
ax1.set_ylabel('Urban Population (%)', color='tab:blue')
ax1.tick_params(axis='y', labelcolor='tab:blue')

# Lack of social support (right axis)
ax2 = ax1.twinx()
ax2.plot(nordic_mean['Year'], nordic_mean['lack_social_support'], color='tab:red', linewidth=2, linestyle='--', label='Lack of Social Support')
ax2.set_ylabel('Lack of Social Support', color='tab:red')
ax2.tick_params(axis='y', labelcolor='tab:red')

# Title and legends
fig.tight_layout()
plt.title('Average Urbanization vs Lack of Social Support in Nordic Countries')
lines, labels = ax1.get_legend_handles_labels()
lines2, labels2 = ax2.get_legend_handles_labels()
ax1.legend(lines + lines2, labels + labels2, loc='upper left')
plt.show()
```

**Visualization Details:**
- **Type:** Dual-axis line plot
- **Size:** 10×6 inches
- **Left axis (blue):**
  - Urbanization percentage (solid line)
  - Scale and label in blue
- **Right axis (red):**
  - Lack of social support (dashed line)
  - Scale and label in red
- **Styling:**
  - Different line styles (solid vs dashed) for visual distinction
  - Color-coded axes for clarity
  - Combined legend showing both metrics
  - Tight layout for proper spacing

**Purpose:**
- Examine relationship between urbanization and social support
- Identify correlations or divergences over time
- Understand if urbanization correlates with reduced social support
- Assess effectiveness of Nordic social policies during urbanization

**Interpretation:**
- **Both rising:** Urbanization increasing AND social support perception declining
- **Both falling:** Urbanization stabilizing AND social support improving
- **Diverging trends:** Urbanization and social support moving in opposite directions
- **Parallel movement:** Strong correlation between metrics

---

## Key Metrics and Variables

### Urbanization Metrics
- **percPop:** Percentage of population living in urban areas
- **Pop:** Absolute number of urban population
- **Pop_rate:** Growth rate of urban population
- **BU_km2:** Built-up area in square kilometers

### Urban Development Metrics
- **BU_m2_per_capita:** Built-up area per person (quality of urban space)
- **BU_km2_rate:** Growth rate of built-up area
- **percAREA_km2:** Percentage of country area that is urbanized

### Social Support
- **lack_social_support:** Percentage of population reporting lack of social support
- Measured by OECD social indicators
- Proxy for social cohesion and institutional support

---

## Data Quality and Considerations

### Merge Characteristics
- **Inner join:** Only includes years/countries in both datasets
- **Data coverage:** Limited by overlapping years between datasets
- **Column name alignment:** Handled differences (Country vs country, Year vs year)

### Aggregation Methods
- **Mean aggregation:** Used to handle potential duplicate entries
- **Alternative:** Median could be used if outliers are significant concern

### Temporal Coverage
- Varies by dataset (urbanization data spans 1950s-2020s)
- Social support data may have more recent coverage
- Inner join reduces dataset to available overlapping years

### Data Limitations
- **Urban definition:** May vary between datasets and countries
- **Social support perception:** Subjective measure; may change with survey methodology
- **Geographic differences:** Nordic small territories may have incomplete data
- **Causality:** Correlation doesn't imply causation between urbanization and social support

---

## Technical Notes

### Pivot Table Usage
- Efficiently reorganizes data for multi-country comparison
- Mean aggregation handles duplicate country-year combinations
- Maintains temporal structure for trend analysis

### Dual-Axis Plotting
- Necessary when metrics have different scales and units
- Color-coded axes prevent confusion
- Combined legend ensures clarity
- Enables simultaneous visualization of two independent series

### Groupby Operations
- `groupby(['Country', 'Year'])`: Groups at country-year level
- `groupby('Year')`: Groups across all countries for average trends
- Aggregation functions (mean, min, max) summarize grouped data

---

## Analysis Extensions and Possibilities

1. **Regional analysis:** Compare urban center growth with peripheral areas
2. **Built-up area efficiency:** Analyze quality of urban development (m² per capita)
3. **Country-specific correlations:** Examine individual country urbanization-social support relationships
4. **Temporal lag analysis:** Test if urbanization effects on social support are delayed
5. **Statistical regression:** Model relationship between urbanization and social support
6. **Urbanization rate analysis:** Compare speed of urbanization across countries
7. **Demographic impact:** Correlate with aging, migration, employment patterns

---

## Summary

This analysis provides a comprehensive exploration of urbanization in Nordic countries and its relationship with social support through:

1. **Loading and merging** urbanization data with population demographics
2. **Cleaning and standardizing** column names and structure
3. **Analyzing trends** in urban population growth across countries
4. **Visualizing urbanization patterns** both individually and collectively
5. **Correlating urbanization** with social support availability
6. **Examining relationships** between urban development and social cohesion

The result is a multi-perspective view of Nordic urbanization showing:
- Urban growth trends over decades
- Convergence/divergence of urbanization rates
- Relationship between urbanization and perceived social support
- Institutional capacity to maintain social cohesion during urban transition

---

**Analysis Type:** Exploratory Data Analysis (EDA) - Urbanization & Social Integration  
**Primary Focus:** Urban population trends, urbanization quality, social support correlation  
**Data Sources:** WUP (World Urbanization Prospects), Population data, OECD Social Indicators  
**Geographic Scope:** Nordic countries  
**Key Variables:** Urban population percentage, urban growth rate, lack of social support, built-up area
