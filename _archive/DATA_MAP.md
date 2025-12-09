# Comprehensive Data Map - WDI_CSV Project

**Generated:** December 6, 2025  
**Total CSV Files:** 897  
**Raw Data Size:** ~7.4 GB  
**Processed Data:** 18 files

---

## Table of Contents
1. [Overview](#overview)
2. [Data Sources](#data-sources)
3. [Raw Data Inventory](#raw-data-inventory)
4. [Processed Data Inventory](#processed-data-inventory)
5. [Data Relationships](#data-relationships)
6. [Analysis Notebooks](#analysis-notebooks)
7. [Data Quality Notes](#data-quality-notes)

---

## Overview

This project consolidates multiple international development and socioeconomic datasets for comprehensive analysis. All raw data is centralized in `/data/raw/` and processed outputs go to `/data/processed/`.

### Data Categories
- **Economic Indicators:** GDP, GNI, wealth inequality
- **Demographic Data:** Population, urbanization, household composition
- **Health & Wellbeing:** Suicide rates, OECD wellbeing indicators
- **Development Metrics:** World Development Indicators (WDI)
- **Social Values:** World Values Survey (WVS)

---

## Data Sources

### 1. World Bank - World Development Indicators (WDI)
**Location:** `data/raw/WDI/`  
**Size:** 197 MB  
**Files:**
- `WDICSV.csv` - Main indicators dataset (403,257 rows, 1,440+ indicators, 1960-2023)
- `WDICountry.csv` - Country metadata (266 countries with regional/income classifications)
- `WDISeries.csv` - Indicator definitions and methodology
- `WDIcountry-series.csv` - Country-specific indicator notes
- `WDIseries-time.csv` - Time-specific methodology changes

**Coverage:** 266 countries/regions, 1960-2023  
**Key Indicators:**
- Economic: GDP, GNI, trade, inflation
- Social: Education, health, employment
- Environmental: CO2 emissions, energy use
- Infrastructure: Internet access, roads, electricity

---

### 2. World Values Survey (WVS)
**Location:** `data/raw/WVS.csv`  
**Size:** 1.4 GB (largest single file)  
**Timespan:** 1981-2022  
**Coverage:** 120+ countries, 7 waves

**Content:**
- Social values and attitudes
- Family importance and trust
- Political views and civic engagement
- Religious beliefs
- Work values and life satisfaction

**Processed Outputs:**
- `filtered_wvs_variables.csv` - Selected variables for analysis
- `filtered_wvs_variables_sorted.csv` - Sorted by relevance

**Scripts:**
- `WVS/check_wvs.py` - Variable exploration
- `WVS/check_countries.py` - Country coverage verification
- `WVS/hanji.py` - Custom data processing

---

### 3. Urban Population Data
**Location:** `data/raw/Urban/`  
**Size:** 62 MB  
**Files:**
- `DEBRUGAUrban.csv` - DEGURBA classification (Degree of Urbanization)
- `urbanWUP.csv` - UN World Urbanization Prospects

**Additional:**
- `WUP2025_Countries_Indicators.csv` - UN WUP 2025 revision indicators

**DEGURBA Categories:**
- City
- Dense town
- Semi-dense towns  
- Suburban/peri-urban area
- Village
- Dispersed rural area

**Processed Output:**
- `data/processed/urban_timeseries.csv` - Cleaned urbanization time series
- `data/processed/urban_national_timeseries.csv` - National-level aggregations

---

### 4. Gross National Income (GNI) Data
**Location:** `data/raw/GNI/`  
**Size:** 288 KB  
**Files:**
- `atlasGNI.csv` - GNI using Atlas method
- `PPPGNI.csv` - GNI adjusted for Purchasing Power Parity

**Methods:**
- **Atlas Method:** Uses 3-year average exchange rates to smooth volatility
- **PPP Method:** Adjusts for cost of living differences across countries

**Analysis:** `GNI/GNI_explore.ipynb` (currently empty - to be developed)

---

### 5. Suicide & Mental Health Data

#### WHO Mental Health Database
**Location:** `data/raw/suicide-rate-who-mdb.csv`  
**Size:** 135 KB  
**Coverage:** Global suicide rates by country

#### IHME Global Burden of Disease (GBD) 2021
**Location:** `data/raw/suicide GBD/`  
**Size:** 8.9 MB  
**Timespan:** 1990-2021  
**Files:**
- `IHME_GBD_2021_SUICIDE_1990_2021_CODEBOOK_Y2025M02D19.CSV` - Variable definitions
- `IHME_GBD_2021_SUICIDE_1990_2021_DEATHS_MEAN_AGE_Y2025M02D12_0.CSV` - Death counts and mean ages
- `IHME_GBD_2021_SUICIDE_1990_2021_TAB_1_DEATHS_INCIDENCE_RATIO_FIREARM_Y2025M02D12.CSV` - Firearm suicide analysis
- `IHME_GBD_2021_SUICIDE_1990_2021_TAB_2_ASMR_PERCENT_CHANGE_Y2025M02D12.CSV` - Age-standardized mortality rates

**Metrics:**
- Deaths by age group, sex, location
- Age-Standardized Mortality Rates (ASMR)
- Year-over-year percent changes
- Method-specific analysis (firearms)

**Processed Output:**
- `data/processed/global_suicide_timeseries.csv` - Cleaned global time series

**Analysis:** `Suicide/suicideAnalysis.ipynb` (currently empty - to be developed)

---

### 6. GDP Historical Data
**Location:** `data/raw/gdp-per-capita-maddison-project-database.csv`  
**Size:** 567 KB  
**Source:** Maddison Project Database  
**Timespan:** Historical GDP per capita (extends back to 1800s for some countries)

**Processed Output:**
- Part of `data/processed/merged_country_data.csv`

---

### 7. Population Data
**Location:** `data/raw/pop.csv`  
**Size:** 462 KB  
**Additional:** `data/raw/Demographic_Indicators_MediumWPP.csv` (41 MB)

**UN World Population Prospects (WPP):**
- Population by age and sex
- Fertility rates
- Mortality rates
- Migration estimates
- Population projections

**Processed Output:**
- `data/processed/pop_long.csv` - Long-format population data

---

### 8. OECD Data Collection
**Location:** `data/raw/OECD/`  
**Size:** 79 MB

**Main File:**
- `OECD-WellBeing.csv` (31 MB) - Comprehensive wellbeing indicators

**Specialized Files:**
- `AdultUnemployemntOECD.csv` - Unemployment by age groups
- `AvgHoursWorkedOECD.csv` - Working hours trends
- `FertilityOECD.csv` - Fertility rates for OECD countries
- `SF_1_1_Family_size_and_composition.xlsx` - Family structure data
- `SF_1_3_Living-arrangements-children.xls` - Children's living arrangements
- `SF_2_1_Fertility_rates.xlsx/.csv` - Detailed fertility data
- `SF_3_1_Marriage_divorce_rates.xlsx` - Marriage and divorce trends
- `SF_3-3-Cohabitation-forms-partnership.xlsx` - Partnership forms
- `PF3-3-Informal-childcare-arrangements.xlsx` - Childcare patterns
- `house_affordability.csv` - Housing affordability metrics
- `undesa_pd_2022_hh-size-composition.xlsx` - Household composition (also in raw/)
- `WEF_GCI.csv` - World Economic Forum Global Competitiveness Index
- `Data_WID_top_10_wealth.csv` - Top 10% wealth shares
- `API_SH.XPD.GHED.GD.ZS_DS2_en_csv_v2_376.csv` - Health expenditure
- `Global-Indicator-Framework-after-2025-review-English.csv` - SDG indicators

---

### 9. World Inequality Database (WID)
**Location:** `data/raw/wid_all_data/`  
**Size:** 5.7 GB (largest dataset)  
**Files:** 600+ country-specific files

**Structure:**
- `WID_countries.csv` - Country codes and metadata
- `WID_data_XX.csv` - Country data files (XX = ISO2 code)
- `WID_metadata_XX.csv` - Methodology and source notes per country
- Regional aggregates: `WID_data_OA.csv`, `WID_data_WO.csv` (World), etc.
- Special regions: US states, German regions, China urban/rural splits

**Metrics:**
- Income inequality (Gini, percentile shares)
- Wealth inequality
- National accounts aggregates
- Pre-tax vs post-tax inequality

**Processed Outputs:**
- `data/processed/wealth_inequality.csv` - Top wealth shares
- `data/processed/working_age_gini.csv` - Working-age inequality
- Used in `scripts/01_data_processing/parse_wealth.py`

---

### 10. Manual Data Collection
**Location:** `data/manual/`  
**Files:**
- `child_poverty.csv` - Child poverty rates by country

---

## Processed Data Inventory

### Location: `data/processed/`

| File | Size | Source(s) | Description |
|------|------|-----------|-------------|
| `additional_indicators.csv` | - | WDI | Additional WDI indicators |
| `analysis_results.csv` | - | Multiple | Compiled analysis results |
| `child_poverty.csv` | - | Manual | Child poverty rates |
| `country_classification_refined.csv` | - | Analysis | Country classifications with refinements |
| `country_classification.csv` | - | Analysis | Base country classifications |
| `debt_household.csv` | - | OECD | Household debt levels |
| `developmental_strain.csv` | - | Analysis | Developmental strain composite index |
| `global_classification_refined.csv` | - | Analysis | Global classification system (refined) |
| `global_classification.csv` | - | Analysis | Global classification system |
| `global_suicide_timeseries.csv` | - | GBD/WHO | Cleaned suicide data |
| `merged_country_data.csv` | - | Multiple | Master country dataset |
| `merged_data.csv` | - | Multiple | Master merged dataset |
| `pop_long.csv` | - | WPP | Population data (long format) |
| `urban_national_timeseries.csv` | - | Urban | National urbanization rates |
| `urban_timeseries.csv` | - | Urban | Detailed urban category data |
| `wealth_inequality.csv` | - | WID | Wealth inequality metrics |
| `working_age_gini.csv` | - | WID | Gini coefficients for working age |
| `WVS_English_Labels.csv` | - | WVS | WVS variable labels |

### Subdirectory: `data/processed/WDI/` (from WDI analysis)
| File | Rows | Description |
|------|------|-------------|
| `WDI_cleaned_interpolated.csv` | ~180k | Main cleaned WDI dataset |
| `WDI_long_format.csv` | Millions | Time series format |
| `WDI_indicator_quality.csv` | ~850 | Indicator completeness |
| `WDI_country_quality.csv` | ~210 | Country completeness |
| `WDI_interpolation_log.csv` | ~45k | Interpolation audit trail |
| `WDI_analysis_log.csv` | ~20 | Analysis decisions log |

---

## Data Relationships

### Master Merge Structure
```
merged_country_data.csv
├── GDP (Maddison)
├── Population (WPP)
├── WDI Indicators
├── GNI (Atlas & PPP)
├── Urban Rates
├── WID Inequality
└── OECD Wellbeing

merged_data.csv (with temporal dimension)
├── All country data (above)
└── Year-specific values
```

### Key Join Keys
- **Country:** ISO3 codes (primarily), ISO2 codes (secondary)
- **Time:** Year (integer, ranges vary by dataset)
- **Region:** World Bank regional classifications from WDICountry.csv

### Data Flow
```
RAW DATA (data/raw/)
    ↓
PROCESSING SCRIPTS (scripts/01_data_processing/)
    ↓
PROCESSED DATA (data/processed/)
    ↓
ANALYSIS SCRIPTS (scripts/02_analysis/)
    ↓
VISUALIZATIONS (outputs/visualizations/)
    ↓
REPORTS (outputs/reports/)
```

---

## Analysis Notebooks

### Current Status

| Notebook | Status | Location | Data Sources |
|----------|--------|----------|--------------|
| `GDPEDA.ipynb` | ✅ Complete | Root | GDP, Population, Maddison |
| `EDAWDI.ipynb` | ✅ Complete | WDI/ | World Development Indicators |
| `Urbananalysis.ipynb` | ✅ Complete | Completed/Urban/ | Urban/WUP |
| `GNI_explore.ipynb` | ⚠️ Empty | GNI/ | GNI Atlas/PPP |
| `suicideAnalysis.ipynb` | ⚠️ Empty | Suicide/ | GBD, WHO |
| `WVSEDA.ipynb` | 🔄 Partial | WVS/ | World Values Survey |
| `Mapping.ipynb` | 🔄 Partial | WVS/ | WVS variable mapping |

### Planned Notebooks (To Be Created)

1. **UrbanEDA.ipynb** (Root)
   - Consolidate urban analysis
   - DEGURBA vs UN WUP comparison
   - Urbanization trends by region

2. **GNIEDA.ipynb** (Root)
   - Atlas vs PPP comparison
   - GNI-GDP relationships
   - Income classification transitions

3. **SuicideEDA.ipynb** (Root)
   - Global suicide trends
   - Regional patterns
   - Age and gender analysis
   - Method analysis (firearms, etc.)

4. **WVSEDA.ipynb** (Root)
   - Social values evolution
   - Cross-country comparisons
   - Correlation with development indicators

5. **WealthEDA.ipynb** (Root - WID analysis)
   - Inequality trends
   - Top 10% wealth concentration
   - Gini coefficient evolution
   - Country comparisons

---

## Data Quality Notes

### Completeness by Dataset

| Dataset | Completeness | Time Coverage | Countries |
|---------|--------------|---------------|-----------|
| WDI | 42% average | 1960-2023 | 266 |
| GDP (Maddison) | 85% | 1800s-2020 | 169 |
| Urban | 65% | 1950-2050 | 230+ |
| GNI | 75% | 1990-2023 | 200+ |
| Suicide (GBD) | 80% | 1990-2021 | 204 |
| WVS | Variable | 1981-2022 | 120+ |
| WID | 60% | 1900-2022 | 180+ |
| OECD | 95% | 1990-2023 | 38 |

### Known Issues

1. **WDI:** 35% still missing after interpolation (conservative approach)
2. **WVS:** Uneven wave coverage across countries
3. **Urban:** Different definitions (DEGURBA vs national) cause discrepancies
4. **WID:** Methodology changes over time, requires careful interpretation
5. **GBD Suicide:** Age-standardization may mask population structure effects

### Data Interpolation

- **WDI:** Linear interpolation (max 3-year gaps)
- **Urban:** No interpolation (uses UN projections)
- **Population:** Official UN projections available
- **Others:** No interpolation applied

---

## Scripts Overview

### Data Processing (`scripts/01_data_processing/`)
- `process_data.py` - Main data processing pipeline
- `process_additional_data.py` - Additional indicators
- `process_additional.py` - Secondary processing
- `process_strain_indicators.py` - Developmental strain calculation
- `parse_wealth.py` - WID wealth data extraction

### Analysis (`scripts/02_analysis/`)
- `run_pca.py` - Principal Component Analysis
- `split_paradox.py` - Paradox analysis (likely well-being related)

### Visualization (`scripts/03_visualization/`)
- `create_main_viz.py` - Primary visualizations
- `create_clean_viz.py` - Clean, publication-ready charts
- `create_remaining_viz.py` - Additional visualizations
- `visualize_refined.py` - Refined visualizations

### Utilities (`scripts/04_utilities/`)
- Various helper functions

### Specialized Scripts
- `WDI/check_wdi_availability.py` - Check WDI data availability
- `WDI/search_wdi_codes.py` - Search for specific WDI indicators
- `WDI/data_processing.py` - WDI-specific processing
- `WVS/check_countries.py` - Verify WVS country coverage
- `WVS/check_wvs.py` - Explore WVS variables

---

## Next Steps

1. **Complete Empty Notebooks:**
   - [ ] GNI_explore.ipynb - GNI analysis
   - [ ] suicideAnalysis.ipynb - Suicide data EDA
   - [ ] WVSEDA.ipynb - Complete WVS analysis

2. **Create Consolidated Notebooks:**
   - [ ] UrbanEDA.ipynb in root
   - [ ] GNIEDA.ipynb in root
   - [ ] SuicideEDA.ipynb in root
   - [ ] WVSEDA.ipynb in root (consolidated)
   - [ ] WealthEDA.ipynb in root (WID analysis)

3. **Data Centralization:**
   - ✅ All raw data already in `data/raw/`
   - ✅ All processed data going to `data/processed/`
   - [ ] Verify all scripts use centralized paths
   - [ ] Update any hardcoded paths

4. **Documentation:**
   - [x] Complete data map (this document)
   - [ ] Document all processing decisions
   - [ ] Create data dictionary for all variables
   - [ ] Document join keys and relationships

---

## Usage Guidelines

### Reading Raw Data
```python
# All paths relative to project root
import pandas as pd

# WDI
wdi = pd.read_csv('data/raw/WDI/WDICSV.csv')

# Urban
urban = pd.read_csv('data/raw/Urban/DEBRUGAUrban.csv')

# GDP
gdp = pd.read_csv('data/raw/gdp-per-capita-maddison-project-database.csv')

# GNI
gni_atlas = pd.read_csv('data/raw/GNI/atlasGNI.csv')
gni_ppp = pd.read_csv('data/raw/GNI/PPPGNI.csv')

# Suicide
suicide_who = pd.read_csv('data/raw/suicide-rate-who-mdb.csv')

# WVS (large file, use chunksize)
wvs = pd.read_csv('data/raw/WVS.csv', chunksize=100000)

# Population
pop = pd.read_csv('data/raw/pop.csv')
```

### Writing Processed Data
```python
# Always save to data/processed/
output_path = 'data/processed/your_output.csv'
df.to_csv(output_path, index=False)
```

### Accessing Pre-processed Data
```python
# Use existing processed files
merged = pd.read_csv('data/processed/merged_country_data.csv')
urban_ts = pd.read_csv('data/processed/urban_timeseries.csv')
wdi_clean = pd.read_csv('data/processed/WDI/WDI_cleaned_interpolated.csv')
```

---

**Last Updated:** December 6, 2025  
**Maintainer:** Analysis Team  
**Version:** 1.0
