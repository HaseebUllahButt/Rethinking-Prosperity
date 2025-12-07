# Exploratory Data Analysis: WELLNESS_ENVIRONMENT

**Generated:** December 7, 2025
**Components:** 4
**Countries:** 20

---


## 1. Data Integrity
### Missing Values
- **No missing values detected** ✓

### Duplicates
- **No duplicate rows** ✓

### Outliers (IQR Method)
- `WELLNESS_ENVIRONMENT_PC1`: 3 outliers (15.0%)
- `WELLNESS_ENVIRONMENT_PC4`: 2 outliers (10.0%)

## 2. Univariate Distributions
**Summary statistics saved to:** `summary_statistics.csv`

### Distribution Characteristics

| Component | Mean | Std | Skewness | Kurtosis | Shape |
|-----------|------|-----|----------|----------|-------|
| WELLNESS_ENVIRONMENT_PC1 | 0.00 | 6.16 | 3.77 | 13.08 | Right-skewed, Heavy-tailed |
| WELLNESS_ENVIRONMENT_PC2 | 0.00 | 3.56 | -0.16 | -1.10 | Symmetric |
| WELLNESS_ENVIRONMENT_PC3 | 0.00 | 2.06 | 0.73 | 0.57 | Right-skewed |
| WELLNESS_ENVIRONMENT_PC4 | 0.00 | 2.02 | 1.59 | 5.09 | Right-skewed, Heavy-tailed |

**Distribution plots:** `distributions.png`

## 3. Correlations & Relationships
### Strong Correlations (|r| > 0.5)

- **No strong correlations found** (components are well-separated) ✓

**Correlation heatmap:** `correlation_heatmap.png`

## 4. Component Loadings Analysis
### Top Contributing Indicators per Component

#### WELLNESS_ENVIRONMENT_PC1

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Total greenhouse gas emissions including LULUCF (Mt CO2e)... | 0.166 | + |
| Agriculture, forestry, and fishing, value added (constant 20... | 0.166 | + |
| Nitrous oxide (N2O) emissions from Waste (Mt CO2e)... | 0.166 | + |
| F-gases emissions from Industrial Processes (Mt CO2e)... | 0.166 | + |
| Methane (CH4) emissions from Transport (Energy) (Mt CO2e)... | 0.166 | + |

#### WELLNESS_ENVIRONMENT_PC2

| Indicator | Loading | Direction |
|-----------|---------|----------|
| People using at least basic sanitation services (% of popula... | 0.265 | + |
| People using at least basic sanitation services, rural (% of... | 0.250 | + |
| People using at least basic sanitation services, urban (% of... | 0.244 | + |
| Mortality rate attributed to household and ambient air pollu... | 0.229 | - |
| Mortality rate attributed to household and ambient air pollu... | 0.225 | - |

#### WELLNESS_ENVIRONMENT_PC3

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Renewable electricity output (% of total electricity output)... | 0.409 | + |
| Renewable internal freshwater resources per capita (cubic me... | 0.289 | + |
| Carbon dioxide (CO2) net fluxes from LULUCF - Deforestation ... | 0.269 | + |
| Agriculture, forestry, and fishing, value added per worker (... | 0.233 | + |
| Agriculture, forestry, and fishing, value added (annual % gr... | 0.223 | + |

#### WELLNESS_ENVIRONMENT_PC4

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Carbon dioxide (CO2) net fluxes from LULUCF - Forest Land (M... | 0.376 | + |
| Total greenhouse gas emissions excluding LULUCF (% change fr... | 0.330 | - |
| Methane (CH4) emissions (total) excluding LULUCF (% change f... | 0.309 | - |
| Adjusted savings: net forest depletion (% of GNI)... | 0.245 | - |
| Methane (CH4) emissions from Building (Energy) (Mt CO2e)... | 0.240 | + |


**Loadings heatmap (top 20):** `loadings_heatmap.png`

## 5. Country Profiles
### Country Rankings

Top 3 and Bottom 3 countries per component:

#### WELLNESS_ENVIRONMENT_PC1

**Highest:**
1. India: 25.41
2. Nigeria: 2.58
3. Pakistan: 2.17

**Lowest:**
1. Haiti: -2.60
2. Sri Lanka: -2.66
3. Nicaragua: -2.69

#### WELLNESS_ENVIRONMENT_PC2

**Highest:**
1. Jamaica: 5.89
2. Ecuador: 5.27
3. Morocco: 3.30

**Lowest:**
1. Cameroon: -4.72
2. Nigeria: -5.54
3. Ghana: -5.92

#### WELLNESS_ENVIRONMENT_PC3

**Highest:**
1. Paraguay: 5.47
2. Nigeria: 2.15
3. Ecuador: 2.13

**Lowest:**
1. Botswana: -2.71
2. Morocco: -2.75
3. Bangladesh: -2.85

#### WELLNESS_ENVIRONMENT_PC4

**Highest:**
1. Nigeria: 6.83
2. Botswana: 1.29
3. Jamaica: 1.20

**Lowest:**
1. Nicaragua: -1.37
2. Kenya: -2.37
3. Ghana: -3.89


**Country profiles heatmap:** `country_profiles_heatmap.png`

## 6. Variance & Stability
### Component Variance

| Component | Variance | Coefficient of Variation |
|-----------|----------|-------------------------|
| WELLNESS_ENVIRONMENT_PC1 | 37.920 | 6162816828983065600.0% |
| WELLNESS_ENVIRONMENT_PC2 | 12.699 | 573177934255198208.0% |
| WELLNESS_ENVIRONMENT_PC3 | 4.243 | 488250427870865728.0% |
| WELLNESS_ENVIRONMENT_PC4 | 4.098 | 72938202009691070464.0% |

**Variance plot:** `variance_plot.png`

## 7. Normality Tests
### Shapiro-Wilk Test for Normality

| Component | Statistic | p-value | Normal? |
|-----------|-----------|---------|--------|
| WELLNESS_ENVIRONMENT_PC1 | 0.4211 | 0.0000 | ✗ |
| WELLNESS_ENVIRONMENT_PC2 | 0.9525 | 0.4069 | ✓ |
| WELLNESS_ENVIRONMENT_PC3 | 0.9402 | 0.2423 | ✓ |
| WELLNESS_ENVIRONMENT_PC4 | 0.8087 | 0.0012 | ✗ |

*Note: p-value > 0.05 suggests normality*

## Summary

## Generated Files

1. `EDA_REPORT.md` - This comprehensive report
2. `summary_statistics.csv` - Descriptive statistics
3. `correlation_matrix.csv` - Component correlations
4. `distributions.png` - Distribution plots
5. `correlation_heatmap.png` - Correlation visualization
6. `loadings_heatmap.png` - Indicator contributions
7. `country_profiles_heatmap.png` - Country comparisons
8. `variance_plot.png` - Variance across components
9. `eda_metadata.json` - Machine-readable summary
