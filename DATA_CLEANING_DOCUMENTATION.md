# Data Cleaning Documentation

**Project:** Material Progress vs. Wellness Analysis  
**Timeline:** 1950-2022  
**Date:** November 27, 2025  
**Script:** `data-cleaning.py`

---

## Table of Contents

1. [Overview](#overview)
2. [Country Standardization](#country-standardization)
3. [Dataset-Specific Cleaning](#dataset-specific-cleaning)
4. [Common Transformations](#common-transformations)
5. [Output Files](#output-files)
6. [Data Quality Notes](#data-quality-notes)

---

## Overview

### Objectives

The data cleaning pipeline prepares multiple global development datasets for visualization and exploratory data analysis to test the hypothesis: **"Material progress is not a good indicator of wellness."**

### Key Transformations

1. **Country name standardization** across all datasets
2. **Temporal filtering** to 1950-2022 range
3. **Format conversion** from wide to long for time-series analysis
4. **Country group assignment** for comparative analysis
5. **Missing data handling** with documentation
6. **Column renaming** for consistency and clarity

### Target Country Groups

| Group | Countries |
|-------|-----------|
| **High-Inequality West** | United States, United Kingdom, Canada, Australia |
| **Nordic** | Denmark, Sweden, Norway, Finland, Iceland |
| **Rapid Asia** | China, Japan, South Korea, Singapore |
| **Developing** | Pakistan, India, Bangladesh, Vietnam, Indonesia |

---

## Country Standardization

### Rationale

Different datasets use varying country name conventions (e.g., "United States", "USA", "United States of America"). Standardization ensures reliable joins across datasets.

### Mapping Rules

```python
COUNTRY_MAPPING = {
    'United States': 'United States',
    'USA': 'United States',
    'United States of America': 'United States',
    'Korea, Rep.': 'South Korea',
    'Republic of Korea': 'South Korea',
    'Viet Nam': 'Vietnam',
    # ... etc.
}
```

### Implementation

- **Exact matching**: First checks for exact name in mapping
- **Partial matching**: Falls back to case-insensitive substring matching
- **ISO codes**: Used where available for reliable identification
- **Special cases**: Handled manually (e.g., Korea variations)

### Group Assignment

Each country is assigned to one of four target groups or "Other" using the `get_country_group()` function.

---

## Dataset-Specific Cleaning

### 1. Maddison GDP per Capita

**Source:** `datasets/Maddison-gdp-per-capita-maddison-project-database.csv`  
**Output:** `cleaned_datasets/maddison_gdp_clean.csv`

#### Cleaning Steps

1. **Column Renaming:**
   - `Entity` → `Country`
   - `Code` → `Country_Code`
   - `GDP per capita` → `GDP_per_capita`

2. **Temporal Filtering:**
   - Filtered to years 1950-2022
   - Original range: 1-2022 (removed historical data before 1950)

3. **Column Removal:**
   - Dropped annotation columns (>99% missing values)
   - Kept only essential columns: Country, Country_Code, Country_Group, Year, GDP_per_capita

4. **Missing Data:**
   - Removed rows with missing GDP values
   - No imputation performed

5. **Standardization:**
   - Applied country name mapping
   - Added Country_Group column

#### Output Schema

| Column | Type | Description |
|--------|------|-------------|
| Country | string | Standardized country name |
| Country_Code | string | ISO country code |
| Country_Group | string | Assigned group (High-Inequality, Nordic, etc.) |
| Year | integer | Year (1950-2022) |
| GDP_per_capita | float | Real GDP per capita in 2011 USD |

---

### 2. Maddison Population

**Source:** `datasets/Maddison-Population.csv`  
**Output:** `cleaned_datasets/maddison_population_clean.csv`

#### Cleaning Steps

1. **Format Conversion:**
   - Original: Wide format (years as columns)
   - Converted to: Long format (year as row)
   - Method: `pd.melt()` with year columns

2. **Column Selection:**
   - Identified 301 year columns (1800-2100)
   - Filtered to 73 columns in range 1950-2022

3. **Temporal Filtering:**
   - Kept only data for 1950-2022

4. **Column Renaming:**
   - `name` → `Country`
   - `geo` → `Country_Code`

5. **Missing Data:**
   - Removed rows with missing population values
   - No interpolation performed

6. **Standardization:**
   - Applied country name mapping
   - Added Country_Group column

#### Output Schema

| Column | Type | Description |
|--------|------|-------------|
| Country | string | Standardized country name |
| Country_Code | string | ISO country code |
| Country_Group | string | Assigned group |
| Year | integer | Year (1950-2022) |
| Population | float | Total population |

---

### 3. OECD Well-Being

**Source:** `datasets/OECD-WellBeing.csv`  
**Output:** `cleaned_datasets/oecd_wellbeing_clean.csv`

#### Cleaning Steps

1. **Column Removal:**
   - Dropped columns with >95% missing data
   - Removed: Time period, Observation value (duplicate), Base period, BASE_PER

2. **Column Renaming:**
   - `REF_AREA` → `Country_Code`
   - `Reference area` → `Country`
   - `TIME_PERIOD` → `Year`
   - `OBS_VALUE` → `Value`
   - `MEASURE` → `Measure_Code`
   - `DOMAIN` → `Domain_Code`

3. **Temporal Filtering:**
   - Filtered to 2004-2022 (OECD data starts in 2004)
   - **Note:** Limited historical coverage for 1950s-1990s analysis

4. **Missing Data:**
   - Removed rows with missing Value
   - Preserved multi-dimensional structure (Domain, Measure, Age, Sex, Education)

5. **Standardization:**
   - Applied country name mapping
   - Added Country_Group column

#### Output Schema

| Column | Type | Description |
|--------|------|-------------|
| Country | string | Standardized country name |
| Country_Code | string | ISO country code |
| Country_Group | string | Assigned group |
| Year | integer | Year (2004-2022) |
| Value | float | Indicator value |
| Measure | string | Measure name |
| Domain | string | Well-being domain |
| [Other dimensions] | various | Sex, Age, Education level |

#### Important Notes

- **Limited temporal coverage:** Only 2004+ data available
- **Use case:** Suitable for recent period comparisons, not full 1950-2022 trend
- **Multi-dimensional:** Multiple breakdowns (sex, age, education) available

---

### 4. WHO Suicide Rates

**Source:** `datasets/WHO-suicide-rate-mdb.csv`  
**Output:** `cleaned_datasets/who_suicide_clean.csv`

#### Cleaning Steps

1. **Column Renaming:**
   - `Entity` → `Country`
   - `Code` → `Country_Code`
   - Long suicide rate column → `Suicide_Rate`

2. **Temporal Filtering:**
   - Filtered to 1950-2022
   - Original range: 1950-2023

3. **Missing Data:**
   - No missing values in original dataset (0% missing)
   - All rows retained after filtering

4. **Standardization:**
   - Applied country name mapping
   - Added Country_Group column

5. **Column Selection:**
   - Kept only: Country, Country_Code, Country_Group, Year, Suicide_Rate

#### Output Schema

| Column | Type | Description |
|--------|------|-------------|
| Country | string | Standardized country name |
| Country_Code | string | ISO country code |
| Country_Group | string | Assigned group |
| Year | integer | Year (1950-2022) |
| Suicide_Rate | float | Age-standardized death rate per 100,000 population |

#### Important Notes

- **Complete data:** No missing values
- **Standardized rates:** Age-standardized for comparability
- **Coverage gaps:** Some target countries missing (noted in analysis)

---

### 5. WDI Indicators (World Development Indicators)

**Source:** `datasets/WDICSV.csv`  
**Outputs:** 
- `cleaned_datasets/wdi_indicators_clean.csv` (long format)
- `cleaned_datasets/wdi_indicators_wide_clean.csv` (wide format)

#### Selected Indicators

| Indicator Code | Short Name | Description |
|----------------|------------|-------------|
| NY.GNP.PCAP.CD | GNI_per_capita | GNI per capita (current USD) |
| NY.GDP.PCAP.CD | GDP_per_capita | GDP per capita (current USD) |
| NE.CON.PRVT.KD | Household_consumption | Household final consumption (constant USD) |
| EG.ELC.ACCS.ZS | Electricity_access | Access to electricity (% population) |
| SH.H2O.SAFE.ZS | Clean_water_access | Access to clean water (% population) |
| EG.CFT.ACCS.ZS | Clean_fuel_access | Access to clean fuels and technologies (% population) |
| SP.DYN.LE00.IN | Life_expectancy | Life expectancy at birth (years) |
| SI.POV.GINI | GINI_index | GINI index (inequality measure) |
| SP.URB.TOTL.IN.ZS | Urban_population_pct | Urban population (% of total) |

#### Cleaning Steps

1. **Indicator Selection:**
   - Original: 1,516 indicators
   - Selected: 9 key indicators relevant to hypothesis

2. **Format Conversion:**
   - Original: Wide format (years as columns)
   - Converted to: Long format
   - Created both long and wide outputs for flexibility

3. **Temporal Filtering:**
   - Year columns: 1960-2024 in original
   - Filtered to: 1950-2022
   - **Note:** 1950-1959 missing in WDI (inherent data limitation)

4. **Column Renaming:**
   - `Country Name` → `Country`
   - `Country Code` → `Country_Code`
   - Added `Indicator_Short` column with readable names

5. **Missing Data:**
   - Removed rows with missing values
   - High missingness expected in early years (1960s)
   - No imputation performed

6. **Standardization:**
   - Applied country name mapping
   - Added Country_Group column

#### Output Schema (Long Format)

| Column | Type | Description |
|--------|------|-------------|
| Country | string | Standardized country name |
| Country_Code | string | ISO country code |
| Country_Group | string | Assigned group |
| Year | integer | Year (1960-2022, 1950-1959 unavailable) |
| Indicator Code | string | WDI indicator code |
| Indicator Name | string | Full indicator name |
| Indicator_Short | string | Short readable name |
| Value | float | Indicator value |

#### Output Schema (Wide Format)

| Column | Type | Description |
|--------|------|-------------|
| Country | string | Standardized country name |
| Country_Code | string | ISO country code |
| Country_Group | string | Assigned group |
| Year | integer | Year (1960-2022) |
| GNI_per_capita | float | GNI per capita value |
| GDP_per_capita | float | GDP per capita value |
| Household_consumption | float | Household consumption value |
| [Other indicators] | float | Other indicator values |

#### Important Notes

- **1950-1959 unavailable:** WDI data starts in 1960
- **Two formats:** Long format for analysis, wide format for convenience
- **Missing data:** Early years (1960s) have significant missingness
- **Indicator selection:** Can be expanded by modifying `key_indicators` dict

---

### 6. WPP Demographics (UN Population Prospects)

**Source:** `datasets/WPP-Demographic_Indicators_MediumWPP.csv`  
**Output:** `cleaned_datasets/wpp_demographics_clean.csv`

#### Selected Indicators

- Total_Population
- Population_Density
- Median_Age
- Crude_Birth_Rate
- Crude_Death_Rate
- Total_Fertility_Rate
- Life_Expectancy (total, male, female)
- Infant_Mortality_Rate
- Population_Growth_Rate

#### Cleaning Steps

1. **Column Renaming:**
   - `Location` → `Country`
   - `ISO3_code` → `Country_Code`
   - `Time` → `Year`
   - Renamed demographic indicators for clarity

2. **Level Filtering:**
   - Original: Includes regional aggregates
   - Filtered to: Country-level only (LocTypeID == 4)

3. **Temporal Filtering:**
   - Filtered to 1950-2022
   - Original range: 1950-2101 (includes projections)

4. **Column Selection:**
   - Original: 67 columns
   - Selected: ~15 key demographic indicators
   - Dropped: Projection-specific columns, less relevant indicators

5. **Missing Data:**
   - Regional aggregates lack ISO codes (expected)
   - Minimal missing data for country-level observations

6. **Standardization:**
   - Applied country name mapping
   - Added Country_Group column

#### Output Schema

| Column | Type | Description |
|--------|------|-------------|
| Country | string | Standardized country name |
| Country_Code | string | ISO country code |
| Country_Group | string | Assigned group |
| Year | integer | Year (1950-2022) |
| Total_Population | float | Total population (thousands) |
| Population_Density | float | Population per sq km |
| Median_Age | float | Median age of population |
| Crude_Birth_Rate | float | Births per 1,000 population |
| Crude_Death_Rate | float | Deaths per 1,000 population |
| Total_Fertility_Rate | float | Children per woman |
| Life_Expectancy | float | Life expectancy at birth (years) |
| Life_Expectancy_Male | float | Male life expectancy |
| Life_Expectancy_Female | float | Female life expectancy |
| Infant_Mortality_Rate | float | Deaths per 1,000 live births |
| Population_Growth_Rate | float | Annual growth rate (%) |

---

### 7. WUP Urbanization (UN World Urbanization Prospects)

**Source:** `datasets/WUP-Urbanization.csv`  
**Output:** `cleaned_datasets/wup_urbanization_clean.csv`

#### Cleaning Steps

1. **Column Renaming:**
   - `Location` → `Country`
   - `ISO3_Code` → `Country_Code`
   - `Pop` → `Urban_Population`
   - `percPop` → `Urban_Population_Percent`
   - `Pop_rate` → `Urbanization_Rate`

2. **Category Filtering:**
   - Original: Multiple urbanization categories (rural, suburban, city, etc.)
   - Filtered to: "Total (level 2)" only for aggregate urbanization

3. **Level Filtering:**
   - Filtered to country-level data (LocType == 4)
   - Removed regional aggregates

4. **Temporal Filtering:**
   - Filtered to 1950-2022
   - Original range: 1950-2050

5. **Missing Data:**
   - Removed rows with all value columns missing
   - Preserved rows with partial data

6. **Standardization:**
   - Applied country name mapping
   - Added Country_Group column

#### Output Schema

| Column | Type | Description |
|--------|------|-------------|
| Country | string | Standardized country name |
| Country_Code | string | ISO country code |
| Country_Group | string | Assigned group |
| Year | integer | Year (1950-2022) |
| Urban_Population | float | Urban population (thousands) |
| Urban_Population_Percent | float | Urban % of total population |
| Urbanization_Rate | float | Annual urbanization rate (%) |

---

## Common Transformations

### 1. Wide to Long Format Conversion

**Applied to:** Maddison Population, WDI Main Data

**Method:**
```python
df_long = df.melt(
    id_vars=['Country', 'Country_Code'],
    value_vars=year_columns,
    var_name='Year',
    value_name='Value'
)
```

**Rationale:** Long format is optimal for:
- Time-series analysis
- Plotting with libraries (matplotlib, seaborn)
- Statistical modeling
- Database storage

### 2. Country Name Standardization

**Applied to:** All datasets

**Process:**
1. Check exact match in mapping dictionary
2. Fall back to case-insensitive partial matching
3. Return original if no match found
4. Log variations for manual review

### 3. Country Group Assignment

**Applied to:** All datasets

**Function:** `get_country_group(country)`

**Output:** One of:
- High-Inequality
- Nordic
- Rapid Asia
- Developing
- Other

### 4. Temporal Filtering

**Applied to:** All datasets

**Range:** 1950-2022

**Exceptions:**
- WDI: 1960-2022 (data unavailable before 1960)
- OECD: 2004-2022 (data unavailable before 2004)

### 5. Missing Data Strategy

**Philosophy:** Conservative - document but don't fabricate

**Approach:**
- **Drop:** Columns with >95% missing
- **Remove:** Rows with missing key values (GDP, population, etc.)
- **Preserve:** Rows with partial data where some indicators present
- **No imputation:** Gaps in time series remain as NaN
- **Document:** All missingness patterns logged

---

## Output Files

### Cleaned Datasets

| Filename | Description | Rows | Format |
|----------|-------------|------|--------|
| `maddison_gdp_clean.csv` | GDP per capita 1950-2022 | ~12K | Long |
| `maddison_population_clean.csv` | Population 1950-2022 | ~14K | Long |
| `oecd_wellbeing_clean.csv` | Well-being indicators 2004-2022 | ~110K | Long (multi-dim) |
| `who_suicide_clean.csv` | Suicide rates 1950-2022 | ~4.8K | Long |
| `wdi_indicators_clean.csv` | WDI key indicators 1960-2022 | ~100K | Long |
| `wdi_indicators_wide_clean.csv` | WDI key indicators 1960-2022 | ~10K | Wide |
| `wpp_demographics_clean.csv` | Demographic indicators 1950-2022 | ~40K | Long |
| `wup_urbanization_clean.csv` | Urbanization 1950-2022 | ~5K | Long |

### Documentation Files

| Filename | Description |
|----------|-------------|
| `cleaning_log.txt` | Detailed step-by-step cleaning log |
| `cleaning_summary.csv` | Summary table of all cleaned datasets |
| `DATA_CLEANING_DOCUMENTATION.md` | This file |

---

## Data Quality Notes

### Temporal Coverage by Dataset

| Dataset | Start Year | End Year | Coverage |
|---------|------------|----------|----------|
| Maddison GDP | 1950 | 2022 | ✅ Complete |
| Maddison Population | 1950 | 2022 | ✅ Complete |
| OECD Well-Being | 2004 | 2022 | ⚠️ Limited (recent only) |
| WHO Suicide | 1950 | 2022 | ✅ Complete |
| WDI | 1960 | 2022 | ⚠️ Missing 1950-1959 |
| WPP Demographics | 1950 | 2022 | ✅ Complete |
| WUP Urbanization | 1950 | 2022 | ✅ Complete |

### Country Coverage in Target Groups

#### High-Inequality West
- ✅ United States: Present in all datasets
- ✅ United Kingdom: Present in all datasets
- ✅ Canada: Present in all datasets
- ✅ Australia: Present in all datasets

#### Nordic
- ✅ Denmark: Present in most datasets
- ✅ Sweden: Present in most datasets
- ✅ Norway: Present in most datasets
- ✅ Finland: Present in most datasets
- ⚠️ Iceland: Limited coverage (small country)

#### Rapid Asia
- ✅ China: Present in most datasets
- ⚠️ China: Missing from WHO
- ✅ Japan: Present in all datasets
- ⚠️ South Korea: Name variations (Korea, Rep.)
- ✅ Singapore: Present in most datasets

#### Developing
- ✅ India: Present in most datasets
- ⚠️ India: Missing from WHO
- ✅ Pakistan: Present in most datasets
- ⚠️ Pakistan: Missing from WHO
- ✅ Bangladesh: Present in most datasets
- ⚠️ Bangladesh: Missing from WHO
- ⚠️ Vietnam: Limited coverage
- ⚠️ Indonesia: Missing from WHO

### Known Limitations

1. **WDI 1950-1959 Gap:**
   - World Development Indicators start in 1960
   - No GNI, household consumption data for 1950s
   - Use Maddison GDP as proxy for economic indicators

2. **OECD Recent Only:**
   - Well-being data only from 2004 onward
   - Cannot analyze long-term trends 1950-2004
   - Use for recent period comparisons only

3. **WHO Country Gaps:**
   - Several Asian developing countries missing
   - China, India, Pakistan, Bangladesh not in dataset
   - Limits suicide analysis for these countries

4. **Country Name Variations:**
   - "Korea" ambiguity (North vs South)
   - "China" may include/exclude territories
   - Document assumptions in analysis

5. **Missing Data Patterns:**
   - Early years (1950s-1960s) have more missingness
   - Developing countries have less data coverage
   - Some indicators sparse (e.g., GINI index)

### Validation Checks Performed

✅ No duplicate rows after cleaning  
✅ Year range validated (1950-2022 or documented exception)  
✅ Numeric columns checked for negative values where inappropriate  
✅ Country names standardized across datasets  
✅ Group assignments validated  
✅ Missing data patterns documented  
✅ Output files created successfully  

---

## Usage Recommendations

### For Time-Series Analysis (1950-2022)

**Best datasets:**
- Maddison GDP per capita
- Maddison Population
- WHO Suicide Rates
- WPP Demographics
- WUP Urbanization

**Limitations:**
- Use WDI from 1960 onward only
- Exclude OECD for pre-2004 analysis

### For Cross-Country Comparisons

**Best approach:**
- Use country groups for aggregation
- Focus on target groups (High-Inequality, Nordic, Rapid Asia, Developing)
- Document country-specific gaps

### For Hypothesis Testing

**Phase 1 (Material Progress):**
- Primary: Maddison GDP, WDI indicators (1960+)
- Supporting: WPP life expectancy, WUP urbanization

**Phase 2 (Wellness Disconnect):**
- Primary: OECD well-being (2004+), WHO suicide
- Supporting: WPP demographic stress indicators

### For Merging Datasets

**Recommended join key:** `(Country, Year)`

**Merge strategy:**
- Inner join for complete cases only
- Document N lost to missing data
- Consider different time ranges per dataset

**Example merge order:**
1. Start with Maddison GDP (broadest coverage)
2. Add Maddison Population
3. Add WPP Demographics
4. Add WDI indicators (1960+)
5. Add WHO Suicide
6. Add OECD (2004+ only)
7. Add WUP Urbanization

---

## Change Log

| Date | Version | Changes |
|------|---------|---------|
| 2025-11-27 | 1.0 | Initial cleaning pipeline implementation |

---

## Contact & Maintenance

**Script:** `data-cleaning.py`  
**Documentation:** `DATA_CLEANING_DOCUMENTATION.md`  
**Log:** `cleaned_datasets/cleaning_log.txt`

For questions or issues with data cleaning, refer to the cleaning log for detailed step-by-step information.

---

**End of Documentation**
