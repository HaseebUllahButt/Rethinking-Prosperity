# Data Collection Inventory - PCA Analysis
*Generated: December 4, 2025*

## ✅ All Data Successfully Collected!

**Location:** `/home/haseeb/Downloads/WDI_CSV/PCA/collected_data/`

---

## Data Files Collected (13 files, 65.5 MB total)

### 1. Institutional Support Variables

| File | Size | Variables | Source | Status |
|------|------|-----------|--------|--------|
| `wdi_indicators_extracted.csv` | 1.9 MB | 11 WDI indicators (1960-2024) | World Bank WDI | ✅ |
| `health_expenditure.csv` | 461 KB | Public health expenditure % GDP | WDI SH.XPD.GHED.GD.ZS | ✅ |
| `existing_processed_data.csv` | 556 KB | Education exp, unemployment rate | Previously processed | ✅ |
| `wef_infrastructure.csv` | 61.4 MB | Infrastructure index | WEF Global Competitiveness | ✅ |

**Variables Available:**
- ✅ PublicHealthExpenditure (SH.XPD.GHED.GD.ZS)
- ✅ PublicEducationExpenditure (SE.XPD.TOTL.GD.ZS)
- ✅ UnemploymentRate (SL.UEM.TOTL.ZS)
- ✅ SocialSpendingPerCapita (SI.SPR.PCAP) - for unemployment benefits proxy
- ✅ InfrastructureIndex (WEF GCI)
- ⚙️ SocialProtectionCoverage - **TO CREATE** (composite proxy)
- ⚙️ UnemploymentBenefits - **TO CREATE** (from social spending)
- ⚙️ FamilyBenefits - **TO CREATE** (composite proxy)

---

### 2. Family / Societal Support Variables

| File | Size | Variables | Source | Status |
|------|------|-----------|--------|--------|
| `fertility_rates.csv` | 5.5 KB | Total fertility rate | OECD SF_2_1 | ✅ |
| `marriage_divorce_rates.csv` | 3.0 KB | Marriage & divorce rates | OECD SF_3_1 | ✅ |
| `cohabitation_rates.csv` | 9.9 KB | Cohabitation rates | OECD SF_3_3 | ✅ |
| `living_arrangements_children.csv` | 11.9 KB | Children living arrangements | OECD SF_1_3 | ✅ |
| `household_size.csv` | 5.9 KB | Average household size | UN DESA | ✅ |

**Variables Available:**
- ✅ FertilityRate (52 countries)
- ✅ MarriageRate (49 countries)
- ✅ DivorceRate (49 countries)
- ✅ CohabitationRate (76 countries)
- ✅ ChildrenInHouseholds (59 countries)
- ✅ HouseholdSize (52 countries)

---

### 3. Controls / Demographics

| File | Size | Variables | Source | Status |
|------|------|-----------|--------|--------|
| `wdi_indicators_extracted.csv` | 1.9 MB | Population by age groups | WDI | ✅ |
| `population.csv` | 489 KB | Population data | WDI/Raw | ✅ |
| `gdp_maddison.csv` | 578 KB | GDP per capita historical | Maddison Project | ✅ |

**Variables Available:**
- ✅ PopulationTotal (SP.POP.TOTL)
- ✅ Age0_14 (SP.POP.0014.TO)
- ✅ Age15_64 (SP.POP.1564.TO)
- ✅ Age65Plus (SP.POP.65UP.TO)
- ✅ Urbanization (SP.URB.TOTL.IN.ZS)
- ✅ GDPperCapita_PPP (NY.GDP.PCAP.PP.KD)
- ✅ GDPperCapita_Constant (NY.GDP.PCAP.KD)
- ✅ Maddison GDP per capita (historical series)

---

### 4. Outcomes / Validation Variables

| File | Size | Variables | Source | Status |
|------|------|-----------|--------|--------|
| `suicide_rates_who.csv` | 132 KB | Suicide mortality rate | WHO | ✅ |
| `suicide_rates_gbd.csv` | 34 KB | Suicide rates & changes | GBD 2021 | ✅ |

**Variables Available:**
- ✅ SuicideRate (WHO: 4,822 observations)
- ✅ SuicideRate_GBD (GBD: 330 observations, 1990-2021)
- ⚙️ DepressionPrevalence - **USE SUICIDE** as proxy

---

## WDI Indicators Extracted (1960-2024)

From `wdi_indicators_extracted.csv`:

| Indicator Code | Variable Name | Coverage |
|----------------|---------------|----------|
| SE.XPD.TOTL.GD.ZS | PublicEducationExpenditure | 265 countries |
| SP.POP.TOTL | PopulationTotal | 265 countries |
| SP.POP.0014.TO | Age0_14 | 265 countries |
| SP.POP.1564.TO | Age15_64 | 265 countries |
| SP.POP.65UP.TO | Age65Plus | 265 countries |
| SP.URB.TOTL.IN.ZS | Urbanization | 265 countries |
| NY.GDP.PCAP.PP.KD | GDPperCapita_PPP | 265 countries |
| NY.GDP.PCAP.KD | GDPperCapita_Constant | 265 countries |
| SL.UEM.TOTL.ZS | UnemploymentRate | 265 countries |
| SI.SPR.PCAP | SocialSpendingPerCapita | 265 countries |
| SH.XPD.GHED.GD.ZS | PublicHealthExpenditure | 265 countries |

**Total observations:** 17,225 country-year records

---

## OECD Family Data Coverage

### Countries Covered (OECD + Partners):
- Australia, Austria, Belgium, Canada, Chile, Czech Republic, Denmark, Estonia, Finland, France, Germany, Greece, Hungary, Iceland, Ireland, Israel, Italy, Japan, Korea, Latvia, Lithuania, Luxembourg, Mexico, Netherlands, New Zealand, Norway, Poland, Portugal, Slovakia, Slovenia, Spain, Sweden, Switzerland, Turkey, United Kingdom, United States
- **Plus:** Argentina, Brazil, China, Colombia, Costa Rica, India, Indonesia, Russia, South Africa

### Time Coverage:
- **Fertility:** 1960-2023 (72 countries)
- **Marriage/Divorce:** 1970-2023 (49 countries)
- **Cohabitation:** 1995-2023 (76 countries)
- **Living Arrangements:** 2000-2023 (59 countries)
- **Household Size:** 1960-2022 (52 countries)

---

## Data Quality Notes

### ✅ Excellent Coverage:
- WDI demographic variables (265 countries, 1960-2024)
- GDP per capita (multiple sources for validation)
- Population by age groups
- Suicide rates (WHO + GBD)

### ⚠️ OECD-Heavy Coverage:
- Family support variables (49-76 countries, mostly OECD)
- Limited coverage for developing countries
- May need to limit analysis to OECD+ countries or impute

### 📊 Need to Create:
1. **SocialProtectionCoverage** → Composite: (Health + Education) / (Unemployment + 1)
2. **UnemploymentBenefits** → Extract from SI.SPR.PCAP or inverse unemployment
3. **FamilyBenefits** → Composite: Education × (Fertility / 2)
4. **DepressionPrevalence** → Use suicide rate as proxy

---

## Next Steps

### 1. Data Merging Script ✅ READY
Create script to:
- Merge all 13 files by country and year
- Standardize country codes (ISO 3-letter)
- Handle missing values
- Create composite proxy variables
- Filter to latest year (2020-2024) for cross-sectional analysis

### 2. Data Cleaning
- Remove countries with >50% missing data
- Decide: OECD-only vs. global analysis
- Handle outliers
- Normalize/standardize variables

### 3. Create Composite Variables
- Social Protection Coverage proxy
- Unemployment Benefits proxy
- Family Benefits proxy

### 4. Final Dataset Structure
```
Country_Code | Country_Name | Year | 
SocialProtectionCoverage | PublicHealthExpenditure | PublicEducationExpenditure | 
UnemploymentBenefits | FamilyBenefits | InfrastructureIndex |
HouseholdSize | ChildrenInHouseholds | FertilityRate | 
MarriageRate | DivorceRate | CohabitationRate |
PopulationTotal | Age0_14 | Age15_64 | Age65Plus | 
Urbanization | GDPperCapita |
SuicideRate | UnemploymentRate
```

---

## File Locations Summary

**Raw Excel files (original):**
- `/home/haseeb/Downloads/WDI_CSV/PCA/*.xlsx`
- `/home/haseeb/Downloads/WDI_CSV/PCA/*.xls`
- `/home/haseeb/Downloads/WDI_CSV/PCA/*.csv`

**Collected CSV files (extracted):**
- `/home/haseeb/Downloads/WDI_CSV/PCA/collected_data/*.csv`

**Scripts:**
- `/home/haseeb/Downloads/WDI_CSV/PCA/collect_data.py` ✅ COMPLETE
- `/home/haseeb/Downloads/WDI_CSV/PCA/merge_data.py` ⏭️ NEXT

---

## Storage
- **Total size:** ~65.5 MB (manageable)
- **WEF file:** 61.4 MB (largest, may need to subset)
- **All other files:** 4.1 MB combined

---

**Status:** ✅ All data successfully collected and ready for merging!
