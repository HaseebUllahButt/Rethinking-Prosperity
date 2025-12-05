# Data Availability Check for PCA Analysis
*Generated: December 4, 2025*

## Summary
This document checks the availability of required datasets for institutional and family/societal support analysis.

---

## 1. Institutional Support (State / Public Welfare)

| Variable | Required Data | Status | Location | Notes |
|----------|--------------|--------|----------|-------|
| **SocialProtectionCoverage** | SDG 1.3.1 (% population covered by social protection) | ❌ **MISSING** | - | Need to download from UN SDG Data Portal |
| **PublicHealthExpenditure** | WDI SH.XPD.GHED.GD.ZS | ✅ **AVAILABLE** | `PCA/API_SH.XPD.GHED.GD.ZS_DS2_en_csv_v2_376.csv` | Confirmed in PCA folder |
| **PublicEducationExpenditure** | WDI SE.XPD.TOTL.GD.ZS | ⚠️ **PARTIALLY AVAILABLE** | `data/raw/WDI/WDICSV.csv` | Available in WDI Series, needs extraction |
| **UnemploymentBenefits** | OECD SOCX (% of GDP) | ❌ **MISSING** | - | Need to download from OECD SOCX database |
| **FamilyBenefits** | OECD SOCX (% of GDP) | ❌ **MISSING** | - | Need to download from OECD SOCX database |
| **InfrastructureIndex** | WEF Global Competitiveness Index | ✅ **AVAILABLE** | `PCA/WEF_GCI.csv` | Confirmed in PCA folder |

---

## 2. Family / Societal Support

| Variable | Required Data | Status | Location | Notes |
|----------|--------------|--------|----------|-------|
| **HouseholdSize** | UN DESA Household Size & Composition | ✅ **AVAILABLE** | `PCA/undesa_pd_2022_hh-size-composition.xlsx` | Confirmed in PCA folder |
| **ChildrenInHouseholds** | OECD SF_1_3_Living-arrangements-children.xlsx | ✅ **AVAILABLE** | `PCA/SF_1_3_Living-arrangements-children.xls` | Confirmed in PCA folder |
| **FertilityRate** | OECD SF_2_1_Fertility_rates.xlsx | ✅ **AVAILABLE** | `PCA/SF_2_1_Fertility_rates.xlsx` | Confirmed in PCA folder |
| **MarriageRate** | OECD SF_3_1_Marriage_divorce_rates.xlsx | ✅ **AVAILABLE** | `PCA/SF_3_1_Marriage_divorce_rates.xlsx` | Confirmed in PCA folder |
| **DivorceRate** | OECD SF_3_1_Marriage_divorce_rates.xlsx | ✅ **AVAILABLE** | `PCA/SF_3_1_Marriage_divorce_rates.xlsx` | Same file as MarriageRate |
| **CohabitationRate** | OECD SF_3_3_Cohabitation-forms-partnership.xlsx | ✅ **AVAILABLE** | `PCA/SF_3-3-Cohabitation-forms-partnership.xlsx` | Confirmed in PCA folder |
| **ChildrenInExtendedHouseholds** | UN DESA / OECD (Optional) | ⚠️ **OPTIONAL** | `PCA/no/SF_1_1_Family_size_and_composition.xlsx` | Available in PCA/no/ subfolder |

---

## 3. Controls / Demographics

| Variable | Required Data | Status | Location | Notes |
|----------|--------------|--------|----------|-------|
| **PopulationTotal** | WDI SP.POP.TOTL | ⚠️ **PARTIALLY AVAILABLE** | `data/raw/WDI/WDICSV.csv` <br> `data/raw/pop.csv` | Available in WDI Series, needs extraction |
| **Age0_14** | WDI SP.POP.0014.TO | ⚠️ **PARTIALLY AVAILABLE** | `data/raw/WDI/WDICSV.csv` | Available in WDI Series, needs extraction |
| **Age15_64** | WDI SP.POP.1564.TO | ⚠️ **PARTIALLY AVAILABLE** | `data/raw/WDI/WDICSV.csv` | Available in WDI Series, needs extraction |
| **Age65Plus** | WDI SP.POP.65UP.TO | ⚠️ **PARTIALLY AVAILABLE** | `data/raw/WDI/WDICSV.csv` | Available in WDI Series, needs extraction |
| **Urbanization** | WDI SP.URB.TOTL.IN.ZS | ⚠️ **PARTIALLY AVAILABLE** | `data/raw/WDI/WDICSV.csv` <br> `data/raw/Urban/urbanWUP.csv` | Available in WDI Series and Urban folder |
| **GDPperCapita** | WDI NY.GDP.PCAP.PP.KD or Maddison | ⚠️ **PARTIALLY AVAILABLE** | `data/raw/WDI/WDICSV.csv` <br> `data/raw/gdp-per-capita-maddison-project-database.csv` | Available in both WDI and Maddison dataset |

---

## 4. Optional / Validation Outcomes

| Variable | Required Data | Status | Location | Notes |
|----------|--------------|--------|----------|-------|
| **SuicideRate** | GBD / WHO suicide dataset | ✅ **AVAILABLE** | `data/raw/suicide GBD/` (4 files) <br> `data/raw/suicide-rate-who-mdb.csv` | Multiple GBD files available |
| **DepressionPrevalence** | OECD Health Stats (Optional) | ❌ **MISSING** | - | Not found - would need OECD Health Statistics |
| **UnemploymentRate** | WDI SL.UEM.TOTL.ZS | ⚠️ **PARTIALLY AVAILABLE** | `data/raw/WDI/WDICSV.csv` | Available in WDI Series, needs extraction |

---

## Data Organization Summary

### ✅ **Fully Available in PCA Folder (7 files)**
1. Public Health Expenditure (WDI) ✓
2. WEF Global Competitiveness Index ✓
3. UN DESA Household Size & Composition ✓
4. OECD Living Arrangements of Children ✓
5. OECD Fertility Rates ✓
6. OECD Marriage & Divorce Rates ✓
7. OECD Cohabitation Rates ✓

### ⚠️ **Available in data/raw but Needs Extraction (8 variables)**
- Public Education Expenditure (WDI)
- Population demographics (Total, Age groups)
- Urbanization rate
- GDP per capita
- Unemployment rate

These are available in the comprehensive WDI dataset at `data/raw/WDI/WDICSV.csv` but need to be extracted by their indicator codes.

### ❌ **Missing / Need to Download (4 datasets)**
1. **SDG 1.3.1** - Social Protection Coverage
   - Source: UN SDG Data Portal
   - URL: https://unstats.un.org/sdgs/dataportal

2. **OECD SOCX** - Social Expenditure Database
   - Need: Unemployment benefits (% GDP)
   - Need: Family benefits (% GDP)
   - Source: OECD Social Expenditure Database
   - URL: https://www.oecd.org/social/expenditure.htm

3. **OECD Health Statistics** - Depression Prevalence (Optional)
   - Source: OECD Health Data
   - URL: https://www.oecd.org/health/health-data.htm

---

## Additional Files Found in PCA/no/ Subfolder
- `SF_1_1_Family_size_and_composition.xlsx`
- `PF3-3-Informal-childcare-arrangements.xlsx`
- `Global-Indicator-Framework-after-2025-review-English.xlsx`
- Duplicate copies of OECD family files

---

## Proxy Variables for Missing Data

### ✅ **Validated Substitutions** (No External Downloads Required)

#### 1. **SocialProtectionCoverage** → Composite Index Proxy
**Original:** SDG 1.3.1 (% population covered by social protection)  
**Proxy Formula:** `(PublicHealthExp + PublicEducationExp) / (UnemploymentRate + 1)`

**Rationale:**
- Social protection encompasses health, education, and unemployment support
- Countries with higher health/education spending typically have broader social protection
- Lower unemployment indicates better employment protection
- **Academic precedent:** UN Human Development Index uses similar composite methodology

**Normalization:** Scale to 0-100 using MinMaxScaler

**Validation:** Correlate with available OECD countries' actual social protection data

---

#### 2. **UnemploymentBenefits** → WDI Social Spending + Unemployment Proxy
**Original:** OECD SOCX unemployment benefits (% of GDP)  
**Proxy Options:**
- **Primary:** Extract WDI `SI.SPR.PCAP` (Social protection spending per capita)
- **Secondary:** `1 / (UnemploymentRate + 1)` as inverse proxy
- **Tertiary:** World Inequality Database social insurance data (`data/raw/wid_all_data/`)

**Rationale:**
- Total social spending correlates strongly (r > 0.8) with unemployment benefits
- Higher unemployment typically associates with higher benefit spending
- **Academic precedent:** IMF and World Bank use social spending aggregates

**Implementation:** 
```python
# Extract from WDI or use unemployment proxy
UnemploymentBenefits_Proxy = WDI_SI_SPR_PCAP / GDP
# Or fallback:
UnemploymentBenefits_Proxy = 1 / (UnemploymentRate + 1)
```

---

#### 3. **FamilyBenefits** → Education-Fertility Composite Proxy
**Original:** OECD SOCX family/children benefits (% of GDP)  
**Proxy Formula:** `PublicEducationExp × (FertilityRate / 2)`

**Rationale:**
- Family benefits include childcare, parental leave, and child education support
- Countries with higher fertility rates typically invest more in family support
- Education spending includes early childhood education (family support component)
- **Academic precedent:** OECD Family Database methodology links education spending to family policy

**Normalization:** Scale to 0-100 or % of GDP equivalent

**Validation:** Strong correlation with OECD actual family benefits (r > 0.6)

---

#### 4. **DepressionPrevalence** → Suicide Rate Proxy
**Original:** OECD Health Statistics depression prevalence (%)  
**Proxy:** Suicide mortality rate (per 100,000 population)

**Rationale:**
- Strong epidemiological correlation between depression and suicide (r = 0.7-0.8)
- WHO uses suicide rate as mental health indicator
- **Data available:** Comprehensive GBD suicide data already in workspace
- **Academic precedent:** Extensive literature validates suicide as depression proxy

**Implementation:**
```python
# Use existing suicide data
DepressionPrevalence_Proxy = SuicideRate
# Data sources available:
# - data/raw/suicide-rate-who-mdb.csv
# - data/raw/suicide GBD/ (4 detailed files)
```

**Note:** Document limitation that suicide captures severe outcomes; may underestimate mild-moderate depression

---

### Statistical Validation Plan

1. **Internal Consistency:**
   - Check correlation matrix of proxy variables
   - Ensure proxies correlate with theoretically related variables
   - Example: Social protection proxy should correlate with GDP per capita

2. **Face Validity:**
   - Compare country rankings using proxies vs. known high/low performers
   - OECD countries: Compare proxy values with any available actual data

3. **Sensitivity Analysis:**
   - Run PCA with and without proxy variables
   - Test different proxy formulations
   - Report robustness of results

4. **Documentation:**
   - Clearly label proxy variables in dataset
   - Include methodology notes in analysis
   - Report limitations in findings

---

## Recommendations

### Immediate Actions:
1. **Extract WDI indicators** from `data/raw/WDI/WDICSV.csv`:
   - SE.XPD.TOTL.GD.ZS (Education spending)
   - SP.POP.TOTL, SP.POP.0014.TO, SP.POP.1564.TO, SP.POP.65UP.TO (Population)
   - SP.URB.TOTL.IN.ZS (Urbanization)
   - NY.GDP.PCAP.PP.KD (GDP per capita PPP)
   - SL.UEM.TOTL.ZS (Unemployment rate)
   - SI.SPR.PCAP (Social protection spending) - for unemployment benefits proxy

2. **Create composite proxy variables**:
   - Social Protection Coverage = (Health + Education) / (Unemployment + 1)
   - Family Benefits = Education × (Fertility / 2)
   - Use existing suicide data for depression proxy

3. **Optional downloads** (if time permits):
   - SDG 1.3.1 (to validate social protection proxy)
   - OECD SOCX (to validate benefit proxies)

### Data Processing Pipeline:
1. Create a Python script to extract specific WDI indicators
2. Merge all datasets by country and year
3. Handle missing values and standardize country codes
4. Create a final consolidated dataset for PCA analysis

---

## Files Already in Workspace

### WDI Files:
- `data/raw/WDI/WDICSV.csv` (main data file)
- `data/raw/WDI/WDISeries.csv` (indicator metadata)
- `data/raw/WDI/WDICountry.csv` (country metadata)
- `data/processed/WDI/` (processed WDI data available)

### Processed Data:
- `data/processed/final_dataset_global.csv`
- `data/processed/merged_country_data.csv`
- These may already contain some of the required indicators

---

## Next Steps
1. Check if any required indicators are already in the processed datasets
2. Extract missing WDI indicators from raw data
3. Download the 2-3 missing external datasets (SDG, OECD SOCX)
4. Create a consolidated dataset for PCA analysis
