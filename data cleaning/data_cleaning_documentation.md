# Data Cleaning Process Documentation

## Overview
This document outlines the step-by-step data cleaning and standardization procedures applied to multiple datasets in this project. The cleaning process focuses on Nordic countries (Denmark, Finland, Iceland, Norway, Sweden, Faroe Islands, Greenland, and Åland).

---

## General Cleaning Steps Applied Across All Datasets

The following steps are consistently applied to each dataset:

1. **Load the CSV file** into a pandas DataFrame
2. **Filter for Nordic countries** - Keep only data from Nordic countries/territories
3. **Reset index** after filtering to ensure consistent indexing
4. **Check and handle missing values** - Identify and remove/handle nulls
5. **Check for duplicates** - Identify and remove duplicate rows
6. **Standardize column names** - Rename columns for consistency and clarity
7. **Convert data types** - Ensure columns have appropriate data types
8. **Save cleaned CSV** to a standardized filename

---

## Dataset-Specific Cleaning Procedures

### 1. World Development Indicators (WDI)

**Original file:** `WDICSV.csv`  
**Cleaned output:** `wdi_cleaned.csv`

#### Cleaning Steps:
- **Filter**: Used country codes `['DNK', 'FIN', 'ISL', 'NOR', 'SWE', 'FRO', 'GRL', 'ALA']`
- **Format conversion**: Converted from wide format (years as columns) to long format using `melt()`
  - ID variables: `Country Code`, `Country Name`, `Indicator Name`, `Indicator Code`
  - Value variables: Years 1960-2023
  - Created columns: `Year`, `Value`
- **Missing values**: Removed rows where `Value` column is null (no data for that year)
- **Duplicates**: Removed duplicate rows
- **Index**: Reset after all transformations

#### Result: Long-format dataset with country, indicator, year, and value columns

---

### 2. Maddison GDP Dataset

**Original file:** `gdp-per-capita-maddison-project-database.csv`  
**Cleaned output:** `gdp_cleaned.csv`

#### Cleaning Steps:
- **Column removal**: Dropped unnecessary column `900793-annotations`
- **Filter**: Included only Nordic countries by `Entity` name
- **Column renaming**: Standardized `Entity` → `Country`
- **Column cleanup**: Stripped leading/trailing whitespace from all column names
- **Verification**: Checked for duplicates (none found)

#### Result: Standardized GDP per capita data for Nordic countries

---

### 3. Urbanization Dataset

**Original file:** `Urbanization.csv`  
**Cleaned output:** `urb_cleaned.csv`

#### Cleaning Steps:
- **Filter**: Used location names to identify Nordic countries
- **Column renaming**: Standardized columns:
  - `Location` → `Country`
  - `ISO3_Code` → `Country Code`
- **Column cleanup**: Stripped whitespace from all column names
- **Verification**: Ensured correct country codes in dataset

#### Result: Standardized urbanization data for Nordic regions

---

### 4. Population Dataset

**Original file:** `pop.csv`  
**Cleaned output:** `pop_cleaned.csv`

#### Cleaning Steps:
- **Filter**: Filtered by country name (`name` column) for Nordic countries
- **Format conversion**: Converted from wide to long format using `melt()`
  - ID variables: `geo`, `name`
  - Value variables: Years 1800-2099
  - Created columns: `Year`, `Population`
- **Data type conversion**: Converted country codes to uppercase
- **Column renaming**: Standardized columns:
  - `name` → `Country`
  - `geo` → `Country Code`
- **Verification**: Checked for missing values and duplicates (none found)

#### Result: Long-format population data spanning 1800-2099

---

### 5. Suicide Rate Dataset (WHO)

**Original file:** `suicide-rate-who-mdb.csv`  
**Cleaned output:** `sui_cleaned.csv`

#### Cleaning Steps:
- **Column renaming**: Simplified long column names:
  - `Age-standardized death rate from self-inflicted injuries per 100,000 population - Sex: Both sexes - Age group: all ages` → `Suicide Rate`
  - `Entity` → `Country`
  - `Code` → `Country Code`
- **Filter**: Included only Nordic countries
- **Column cleanup**: Stripped whitespace from all column names
- **Verification**: Checked info() for data structure

#### Result: Age-standardized suicide rates for Nordic countries per 100,000 population

---

### 6. WPP Demographic Indicators

**Original file:** `Demographic_Indicators_MediumWPP.csv`  
**Cleaned output:** `dind_cleaned.csv`

#### Cleaning Steps:
- **Special filtering**: Used dual filtering criteria:
  - By location name: Nordic country names in `Location` column
  - By country code: Nordic codes in `ISO3_code` column
  - Used OR condition to capture all Nordic entries (including "Northern Europe" region codes)
- **Column renaming**: Standardized columns:
  - `Time` → `Year`
  - `Location` → `Country`
  - `ISO3_code` → `Country Code`
- **Column cleanup**: Stripped whitespace from all column names
- **Verification**: Checked for duplicates (none found)

#### Result: Demographic indicators for Nordic countries

---

### 7. WID Summary Table (Wealth Inequality)

**Original file:** `WID_SummaryTable_24May2019.csv`  
**Cleaned output:** `wid_cleaned.csv`

#### Cleaning Steps:
- **Column removal**: Dropped unnecessary descriptive columns:
  - `Simple description of variable`
  - `Technical description of variable`
  - `Method used for computation`
  - `Source`
  - `data_quality`
- **Filter**: Included only Nordic countries
- **Column renaming**: 
  - `Years` → `Year`
- **Column cleanup**: Stripped whitespace from all column names
- **Verification**: Checked for duplicates (none found)

#### Result: Wealth inequality data for Nordic countries

---

### 8. World Value Survey (Household Characteristics)

**Original file:** `WVS-HHsizeAndComposition.csv`  
**Cleaned output:** `wvs_cleaned.csv`

#### Cleaning Steps:
- **Filter**: Included only Nordic countries by `Country or area` column
- **Extensive column renaming**: Simplified 43+ descriptive column names to short, standardized names, organized into categories:
  - **Household Size**: `hh_size_avg`, `hh_size_1`, `hh_size_2_3`, `hh_size_4_5`, `hh_size_6plus`
  - **Female Head**: `female_head`
  - **Head Age**: `head_age_u20`, `head_age_20_64`, `head_age_60plus`, `head_age_65plus`
  - **Members in Age Range**: `member_u15`, `member_u18`, `member_u20`, `member_60plus`, `member_65plus`
  - **Multi-Age Ranges**: `u15_60plus`, `u15_65plus`, `u18_60plus`, `u18_65plus`, `u20_60plus`, `u20_65plus`
  - **Average Members by Age**: `avg_u15_all`, `avg_u15_present`, `avg_u20_all`, `avg_u20_present`, `avg_20_64`
  - **Household Types**: `type_one_person`, `type_couple`, `type_couple_children`, `type_single_parent`, `type_single_mother`, `type_single_father`, `type_extended`, `type_non_relatives`, `type_unknown`
  - **Intergenerational Types**: `igen_nuclear`, `igen_multi_gen`, `igen_three_gen`, `igen_skip_gen`
- **Column cleanup**: Stripped whitespace and converted to lowercase
- **Data type conversion**: 
  - Converted all percentage/numeric columns to float (coerced errors to NaN)
  - Converted `reference_date` to datetime format (day-first parsing)
- **Column removal**: Dropped unnamed columns (`Unnamed: 43`, `Unnamed: 44`)

#### Result: Comprehensive household composition and size data with standardized column names

---

### 9. OECD Social Indicators

**Original file:** `OECD.WISE.WDP,DSD_HSL.csv`  
**Cleaned output:** `oecdsocial_cleaned.csv`

#### Cleaning Steps:
- **Column cleanup**: 
  - Stripped whitespace from all column names
  - Converted all column names to lowercase
- **Verification**: Reviewed data structure with info()

#### Result: Social indicators from OECD in standardized format

---

### 10. OECD Wellbeing Indicators

**Original file:** `OECD-WellBeing.csv`  
**Cleaned output:** `oecdwellbeing_cleaned.csv`

#### Cleaning Steps:
- **Filter**: Included only Nordic countries by `Country` column
- **Duplicates**: Identified and removed duplicate rows
- **Column cleanup**: 
  - Stripped whitespace from all column names
  - Converted all column names to lowercase
- **Verification**: Reviewed data structure with info()

#### Result: Wellbeing indicators for Nordic countries

---

## Filtering Strategy: Nordic Countries

All datasets are filtered to include the following Nordic countries and territories:

```python
nordic_countries = [
    'Denmark', 
    'Finland', 
    'Iceland', 
    'Norway', 
    'Sweden',
    'Faroe Islands', 
    'Greenland', 
    'Åland'
]
```

**Country codes used:**
- DNK (Denmark)
- FIN (Finland)
- ISL (Iceland)
- NOR (Norway)
- SWE (Sweden)
- FRO (Faroe Islands)
- GRL (Greenland)
- ALA (Åland Islands)

---

## Data Type Conversions

### Common conversions applied:

1. **Numeric percentages**: Converted to float using `pd.to_numeric(errors='coerce')`
2. **Dates**: Converted using `pd.to_datetime()` with appropriate date parsing
3. **Country codes**: Converted to uppercase for consistency
4. **Column names**: Standardized to lowercase, whitespace-stripped, shortened for readability

---

## Quality Assurance Checks

For each dataset, the following checks were performed:

- **Missing values**: Checked with `.isnull().sum()`
- **Duplicates**: Identified with `.duplicated().sum()`
- **Data info**: Reviewed with `.info()` to verify data types and structure
- **Unique values**: Verified correct countries present with `.unique()`
- **Sample review**: Displayed with `.head()` to verify cleaning results

---

## Output Files Generated

All cleaned datasets are saved as CSV files in the same directory:

1. `wdi_cleaned.csv` - World Development Indicators
2. `gdp_cleaned.csv` - Maddison GDP per capita
3. `urb_cleaned.csv` - Urbanization rates
4. `pop_cleaned.csv` - Population data
5. `sui_cleaned.csv` - Suicide rates
6. `dind_cleaned.csv` - Demographic indicators
7. `wid_cleaned.csv` - Wealth inequality
8. `wvs_cleaned.csv` - World Value Survey (household data)
9. `oecdsocial_cleaned.csv` - OECD social indicators
10. `oecdwellbeing_cleaned.csv` - OECD wellbeing indicators

---

## Format Conversions Applied

### Wide to Long Format

Several datasets were converted from wide format (years/indicators as columns) to long format:

**Datasets converted:**
- WDI (years 1960-2023 as separate columns → Year column)
- Population (years 1800-2099 as separate columns → Year column)

**Method used:** `pandas.melt()`

**Benefits:**
- More suitable for time-series analysis
- Easier to work with in visualization tools
- Facilitates filtering and aggregation by year

---

## Standardization Conventions

### Column Naming Standards

1. **Lowercase**: All column names converted to lowercase
2. **Underscore separation**: Multi-word columns use underscores (e.g., `country_code`)
3. **Short names**: Descriptive but concise (e.g., `hh_size_avg` instead of `average_household_size`)
4. **Consistent prefixes**: Related columns grouped with prefixes:
   - `type_*` for household types
   - `member_*` for household members
   - `igen_*` for intergenerational household types

### Country References

- **Country names**: Full proper names (e.g., "Denmark", not "DNK")
- **Country codes**: 3-letter ISO codes in uppercase (e.g., "DNK")
- Consistent across all datasets for merging capability

---

## Notes and Observations

- **Geographic coverage**: Åland Islands and Greenland included despite small population
- **Temporal coverage**: Varies by dataset (1800-2099 for population; 1960-2024 for most others)
- **Missing data handling**: Missing values removed only when cleaning required it; NaN values generally preserved for proper analysis
- **Data integrity**: All duplicates removed; no data modification beyond standardization and format conversion
- **Coding consistency**: Column names designed to be intuitive and machine-readable

---

## How to Use the Cleaned Data

All cleaned datasets are ready for:

1. **Exploratory Data Analysis (EDA)** - Quick statistical summaries
2. **Data merging** - Common `Country` and `Year` columns enable joins
3. **Visualization** - Standardized formats support plotting libraries
4. **Time-series analysis** - Long format suitable for temporal analysis
5. **Comparative analysis** - Consistent structure across datasets enables side-by-side comparison

---

**Last Updated:** December 2025  
**Total Datasets Cleaned:** 10  
**Geographic Focus:** Nordic Countries and Territories
