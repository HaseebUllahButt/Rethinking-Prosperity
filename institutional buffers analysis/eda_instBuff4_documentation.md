# EDA Institutional Buffers 4 - Demographic Stability and Institutional Capacity Analysis

## Overview

This notebook performs an exploratory data analysis on demographic stability in Nordic countries and examines the relationship between demographic pressure and institutional capacity to provide social support. It measures dependency ratios (reflecting aging and youth burden) and correlates these with perceived lack of social support, testing whether strong institutions can mitigate demographic challenges.

**Primary Data Sources:** WPP Demographic Indicators  
**Complementary Sources:** OECD Social Indicators  
**Geographic Focus:** Nordic countries  
**Key Concepts:** Dependency ratio, demographic pressure, institutional buffer capacity

---

## Analysis Objectives

1. **Measure demographic pressure** through dependency ratios
2. **Analyze age structure** of Nordic populations (youth, working-age, elderly)
3. **Calculate dependency ratios** reflecting burden on working-age population
4. **Assess relationship** between demographic pressure and social support
5. **Identify institutional capacity** to manage demographic challenges
6. **Perform quadrant analysis** to categorize demographic-institutional profiles

---

## Conceptual Framework

### Dependency Ratio
The dependency ratio measures the proportion of dependents (young and elderly) relative to the working-age population:

$$\text{Dependency Ratio} = \frac{\text{Population (0-14)} + \text{Population (65+)}}{\text{Population (15-64)}} \times 100$$

**Interpretation:**
- Higher ratio = greater burden on working-age population
- Reflects demographic pressure on economic and social systems
- Key indicator of fiscal sustainability

### Institutional Buffer
In Nordic context, strong institutions (welfare state, social protection) should mitigate negative effects of demographic pressure.

---

## Data Processing Steps

### Step 1: Import Libraries and Load Datasets

**Purpose:** Import analysis tools and load demographic and social support datasets.

```python
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

# Load datasets
dem = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\dind_cleaned.csv")
oecd = pd.read_csv("D:\\sem 5\\Data Visualization\\project\\EDA\\2\\oecdsocial_cleaned.csv")
```

**What happens:**
- Imports pandas, matplotlib, and seaborn for analysis and visualization
- Loads demographic indicators dataset (WPP - World Population Prospects)
- Loads OECD social indicators dataset
- Prepares for demographic and institutional analysis

---

### Step 2: Construct Age Group Variables

**Purpose:** Aggregate age-group columns into three main categories for dependency ratio calculation.

```python
# 0-14 years
dem['Population_0_14'] = dem[['Q5','Q0040','Q0040Male','Q0040Female']].sum(axis=1)

# 15-64 years
dem['Population_15_64'] = dem[['Q1550','Q1550Male','Q1550Female','Q1560','Q1560Male','Q1560Female']].sum(axis=1)

# 65+ years
dem['Population_65_plus'] = dem['TPopulation1July'] - (dem['Population_0_14'] + dem['Population_15_64'])
```

**What happens:**
- Creates age group variables by summing demographic columns
- **Population_0_14:** Youth population (dependent, pre-working age)
  - Sums multiple youth-related columns from WPP
  - May include data for different age bands within 0-14 range
- **Population_15_64:** Working-age population (economically active)
  - Sums multiple working-age columns
  - Core economic productive population
- **Population_65_plus:** Elderly population (post-working age dependent)
  - Calculated as residual (total - youth - working-age)
  - Represents retired/dependent elderly

**Note:** Column names (Q5, Q0040, Q1550, etc.) are WPP demographic variable codes

---

### Step 3: Calculate Dependency Ratio

**Purpose:** Quantify demographic pressure on working-age population.

```python
dem['Dependency_Ratio'] = (dem['Population_0_14'] + dem['Population_65_plus']) / dem['Population_15_64'] * 100
```

**What happens:**
- Calculates ratio of dependents to working-age population
- Result expressed as percentage
- Higher values = greater demographic pressure
- Example: 50% ratio means 50 dependents per 100 working-age people

**Interpretation:**
- **<50%:** Very favorable demographic structure (few dependents)
- **50-60%:** Good demographic structure
- **60-80%:** Moderate demographic pressure
- **>80%:** High demographic pressure (aging societies)

---

### Step 4: Examine OECD Dataset Structure

**Purpose:** Understand OECD social indicators before filtering.

```python
oecd.columns
```

**What happens:**
- Displays all column names in OECD dataset
- Used to identify correct column names for social support data
- Verifies dataset structure before filtering

---

### Step 5: Extract Social Support Data from OECD

**Purpose:** Filter and standardize OECD data for "Lack of social support" indicator.

```python
social_support = oecd[oecd['measure'] == "Lack of social support"][['country code','year','obs_value']]
social_support.rename(columns={'obs_value':'Lack_of_Social_Support'}, inplace=True)
```

**What happens:**
- Filters OECD data to rows where measure == "Lack of social support"
- Keeps relevant columns: country code, year, and observed value
- Renames 'obs_value' to 'Lack_of_Social_Support' for clarity

**Result:** Dataset with country, year, and social support perception data

---

### Step 6: Examine Demographic Dataset Columns

**Purpose:** Review demographic data structure before merging.

```python
dem.columns
```

**What happens:**
- Displays all columns in demographic dataset
- Identifies columns for merge operation
- Verifies dependency ratio calculation was successful

---

### Step 7: Merge Demographic and Social Support Data

**Purpose:** Combine dependency ratio with social support data for correlation analysis.

```python
merged = pd.merge(
    dem[['Country Code','Year','Dependency_Ratio']],
    social_support,
    left_on=['Country Code', 'Year'],
    right_on=['country code', 'year'], 
    how='inner'
)
```

**Merge Details:**
- **Left dataset:** Demographic data (selected columns only)
- **Right dataset:** Social support data
- **Join type:** Inner join - only keeps matching country-year combinations
- **Keys:** 
  - Left: Country Code, Year
  - Right: country code, year (note lowercase)
- **Result:** Combined dataset with dependency ratios and social support perceptions

---

## Analysis and Visualization

### Visualization 1: Scatter Plot - Dependency vs Social Support

**Purpose:** Show relationship between demographic pressure and institutional support capacity.

```python
plt.figure(figsize=(10,6))
sns.scatterplot(data=merged, x='Dependency_Ratio', y='Lack_of_Social_Support', 
                hue='Country Code', palette='tab10')

plt.title("Institutional Buffer vs Demographic Pressure (Nordic Countries)")
plt.xlabel("Dependency Ratio (%) - Demographic Pressure")
plt.ylabel("Lack of Social Support (OECD)")
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05,1), loc='upper left')
plt.tight_layout()
plt.show()
```

**Visualization Details:**
- **Type:** Scatter plot
- **X-axis:** Dependency Ratio (demographic pressure indicator)
- **Y-axis:** Lack of Social Support (inverse institutional capacity measure)
- **Color:** Different color per country code
- **Size:** 10×6 inches
- **Styling:** Grid enabled, legend outside plot

**Interpretation Patterns:**
- **Bottom-left quadrant (ideal):** Low dependency + Low lack of support = Strong institutions handling manageable demographics
- **Top-left quadrant:** Low dependency + High lack of support = Unusual (good demographics but weak institutions)
- **Bottom-right quadrant:** High dependency + Low lack of support = Strong institutions managing high demographic pressure
- **Top-right quadrant (concerning):** High dependency + High lack of support = Demographic pressure overwhelming institutions

**Purpose:**
- Identify Nordic countries' institutional capacity relative to demographic challenges
- Test hypothesis: Do strong Nordic institutions compensate for demographic pressure?
- Determine if any countries struggle with either metric

---

### Visualization 2: Line Plot - Dependency Ratio Trends

**Purpose:** Show how dependency ratios change over time for each Nordic country.

```python
sns.lineplot(data=merged, x='Year', y='Dependency_Ratio', hue='Country Code', marker='o')
```

**Visualization Details:**
- **Type:** Multi-line plot with markers
- **X-axis:** Year
- **Y-axis:** Dependency Ratio
- **Series:** One line per country (identified by country code)
- **Markers:** Circles at data points for clarity

**Purpose:**
- Visualize temporal trends in demographic pressure
- Identify which countries' populations are aging
- Compare speed of demographic change between countries
- Assess future demographic challenges

**Typical Pattern:**
- Rising trend indicates aging population (increasing dependency)
- Flat trend indicates stable age structure
- Declining trend indicates rejuvenation (unlikely in Nordic context)

---

### Analysis 1: Quadrant Analysis Setup

**Purpose:** Categorize countries into four quadrants based on dependency and social support medians.

```python
# Compute medians
dep_median = merged['Dependency_Ratio'].median()
support_median = merged['Lack_of_Social_Support'].median()

# Assign quadrant labels
def quadrant(row):
    if row['Dependency_Ratio'] <= dep_median and row['Lack_of_Social_Support'] <= support_median:
        return "Low Dep / Low Support"
    elif row['Dependency_Ratio'] <= dep_median and row['Lack_of_Social_Support'] > support_median:
        return "Low Dep / High Support"
    elif row['Dependency_Ratio'] > dep_median and row['Lack_of_Social_Support'] <= support_median:
        return "High Dep / Low Support"
    else:
        return "High Dep / High Support"

merged['Quadrant'] = merged.apply(quadrant, axis=1)
```

**What happens:**
- Calculates median dependency ratio across all observations
- Calculates median lack of social support across all observations
- Creates function to classify each observation into quadrants
- Applies function to create `Quadrant` column

**Quadrant Definitions:**

1. **Low Dep / Low Support (Bottom-left - Best Case)**
   - Low demographic pressure + Strong institutions
   - Sustainable demographic situation with robust social support
   - No immediate demographic challenges

2. **Low Dep / High Support (Top-left - Paradox)**
   - Low demographic pressure + Weak institutions
   - Population is young/stable but social support is lacking
   - Institutional underperformance relative to demographic situation
   - Suggests structural institutional problems

3. **High Dep / Low Support (Bottom-right - Institutional Success)**
   - High demographic pressure + Strong institutions
   - Population is aging but robust institutions maintain social support
   - Demonstrates institutional capacity to handle demographic challenges
   - Nordic model success indicator

4. **High Dep / High Support (Top-right - Crisis)**
   - High demographic pressure + Weak institutions
   - Aging population coincides with institutional capacity gaps
   - Potentially unsustainable situation
   - Indicates institutional stress under demographic pressure

---

### Visualization 3: Quadrant Analysis Plot

**Purpose:** Visualize country positions relative to demographic pressure and institutional capacity.

```python
plt.figure(figsize=(10,6))
sns.scatterplot(data=merged, x='Dependency_Ratio', y='Lack_of_Social_Support',
                hue='Quadrant', style='Country Code', palette='Set2', s=100)

plt.axvline(dep_median, color='gray', linestyle='--')  # vertical median
plt.axhline(support_median, color='gray', linestyle='--')  # horizontal median

plt.title("Quadrant Analysis: Dependency vs Institutional Buffer (Nordics)")
plt.xlabel("Dependency Ratio (%)")
plt.ylabel("Lack of Social Support (OECD)")
plt.grid(True)
plt.legend(bbox_to_anchor=(1.05,1), loc='upper left')
plt.tight_layout()
plt.show()
```

**Visualization Details:**
- **Type:** Scatter plot with quadrant overlay
- **X-axis:** Dependency Ratio
- **Y-axis:** Lack of Social Support
- **Color:** Quadrant classification
- **Shape/Style:** Different marker for each country code
- **Size:** 100 (medium-sized points)
- **Reference lines:** 
  - Vertical dashed line at dependency median
  - Horizontal dashed line at support median
- **Styling:** Grid enabled, legend outside plot

**Visual Elements:**
- **Quadrant lines:** Divide space into four regions
- **Color coding:** Visual grouping by quadrant type
- **Marker styles:** Country identification within quadrants
- **Grid:** Facilitates reading exact values

**Interpretation:**
- **Distribution across quadrants:** Shows Nordic institutional resilience
- **Bottom-right concentration:** Indicates successful Nordic model (handling demographic pressure)
- **Outliers:** Countries deviating from expected patterns
- **Clustering:** Countries with similar demographic-institutional profiles

---

## Key Insights and Interpretations

### Dependency Ratio Interpretation
- **Nordic context:** Typically moderate to high (aging populations)
- **Trend:** Generally increasing due to demographic aging
- **Sustainability:** Depends on economic growth and institutional capacity

### Social Support Perception
- **Measured by OECD:** Percentage lacking strong social support
- **Nordic baseline:** Generally low (strong social safety nets)
- **Variation:** Some Nordic countries may show higher lack of support

### Nordic Model Testing
The analysis tests whether Nordic institutions successfully buffer demographic pressure:
- **Hypothesis:** Strong institutions should keep lack of support low despite high dependency
- **Expected pattern:** Concentration in "High Dep / Low Support" quadrant
- **Alternative outcome:** Stress on institutions visible in upper-right quadrant

---

## Data Quality and Considerations

### Age Group Construction
- **Column assumption:** WPP uses specific demographic variable codes
- **Potential issues:** 
  - Column names may vary by dataset version
  - Age groupings may not align exactly
  - Some columns may be missing or null
- **Residual calculation:** Elderly population calculated as total minus others (may accumulate errors)

### Dependency Ratio Limitations
- **Simplified measure:** Doesn't account for disability, unemployment, or actual work participation
- **Economic context:** High ratio doesn't automatically mean fiscal stress (depends on productivity, tax base)
- **Assumption:** Working-age population fully employed and productive

### Social Support Measure
- **Subjective:** Perception-based indicator
- **Temporal variation:** May reflect temporary economic conditions
- **Definition:** OECD measure may have changed over time

### Merge Characteristics
- **Inner join:** Only includes country-years in both datasets
- **Data coverage:** Limited to overlapping time periods
- **Missing years:** May have gaps in demographic data for specific countries

---

## Technical Notes

### Seaborn Visualization
- **scatterplot:** Flexible point plotting with hue and style parameters
- **lineplot:** Automatically handles multiple series (hue parameter)
- **Color palettes:** 'tab10', 'Set2' provide distinct colors for categories

### Pandas Aggregation
- **sum(axis=1):** Row-wise summation of columns
- **apply(function):** Row-wise function application for custom logic
- **Inner merge:** Preserves only matching records across datasets

### Quadrant Analysis
- **Median-based divisions:** Divides data symmetrically (50% in each quadrant ideally)
- **Flexible categorization:** Can use quartiles, percentiles, or domain-specific thresholds
- **Visual partitioning:** Reference lines make quadrants clearly visible

---

## Analysis Extensions and Possibilities

1. **Time series analysis:** Track country movement through quadrants over time
2. **Correlation analysis:** Calculate correlation coefficient between dependency and support
3. **Regional patterns:** Compare Nordic region with other OECD regions
4. **Policy analysis:** Link quadrant position to specific social/fiscal policies
5. **Forecasting:** Project future dependency ratios and institutional stress
6. **Disaggregation:** Analyze old-age vs youth dependency separately
7. **Economic indicators:** Correlate with GDP growth, employment, tax burden
8. **Comparative analysis:** Test Nordic model effectiveness vs. other countries

---

## Summary

This analysis provides a comprehensive examination of demographic challenges and institutional capacity in Nordic countries through:

1. **Calculating dependency ratios** from age-structured population data
2. **Extracting social support perceptions** from OECD indicators
3. **Merging datasets** to enable demographic-institutional analysis
4. **Visualizing relationships** between demographic pressure and institutional capacity
5. **Categorizing countries** into quadrants based on these dimensions
6. **Testing Nordic model effectiveness** in managing demographic challenges

The result is a multi-dimensional assessment showing:
- Whether strong Nordic institutions successfully buffer demographic pressure
- Which countries show institutional stress under demographic weight
- Quadrant positions revealing demographic-institutional sustainability profiles
- Temporal trends in demographic pressure across Nordic countries

---

**Analysis Type:** Exploratory Data Analysis (EDA) - Demographic-Institutional Analysis  
**Primary Focus:** Dependency ratio, demographic pressure, institutional capacity, social support  
**Data Sources:** WPP Demographic Indicators, OECD Social Indicators  
**Geographic Scope:** Nordic countries  
**Key Variables:** 
- Dependency Ratio = (Population 0-14 + Population 65+) / Population 15-64 × 100
- Lack of Social Support (OECD perception measure)
- Country Code, Year
