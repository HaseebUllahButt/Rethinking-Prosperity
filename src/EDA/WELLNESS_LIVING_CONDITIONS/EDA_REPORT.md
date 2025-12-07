# Exploratory Data Analysis: WELLNESS_LIVING_CONDITIONS

**Generated:** December 7, 2025
**Components:** 6
**Countries:** 20

---


## 1. Data Integrity
### Missing Values
- **No missing values detected** ✓

### Duplicates
- **No duplicate rows** ✓

### Outliers (IQR Method)
- `WELLNESS_LIVING_CONDITIONS_PC1`: 2 outliers (10.0%)
- `WELLNESS_LIVING_CONDITIONS_PC3`: 1 outliers (5.0%)

## 2. Univariate Distributions
**Summary statistics saved to:** `summary_statistics.csv`

### Distribution Characteristics

| Component | Mean | Std | Skewness | Kurtosis | Shape |
|-----------|------|-----|----------|----------|-------|
| WELLNESS_LIVING_CONDITIONS_PC1 | 0.00 | 4.23 | 2.63 | 7.76 | Right-skewed, Heavy-tailed |
| WELLNESS_LIVING_CONDITIONS_PC2 | 0.00 | 3.20 | 0.55 | -1.02 | Right-skewed |
| WELLNESS_LIVING_CONDITIONS_PC3 | 0.00 | 2.49 | 1.02 | 1.01 | Right-skewed |
| WELLNESS_LIVING_CONDITIONS_PC4 | 0.00 | 2.20 | 0.35 | 0.28 | Symmetric |
| WELLNESS_LIVING_CONDITIONS_PC5 | 0.00 | 1.90 | -0.04 | -0.27 | Symmetric |
| WELLNESS_LIVING_CONDITIONS_PC6 | -0.00 | 1.77 | 0.06 | -0.62 | Symmetric |

**Distribution plots:** `distributions.png`

## 3. Correlations & Relationships
### Strong Correlations (|r| > 0.5)

- **No strong correlations found** (components are well-separated) ✓

**Correlation heatmap:** `correlation_heatmap.png`

## 4. Component Loadings Analysis
### Top Contributing Indicators per Component

#### WELLNESS_LIVING_CONDITIONS_PC1

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Air transport, passengers carried... | 0.220 | + |
| Electricity production from renewable sources, excluding hyd... | 0.220 | + |
| Air transport, registered carrier departures worldwide... | 0.219 | + |
| Carbon dioxide (CO2) emissions from Transport (Energy) (Mt C... | 0.218 | + |
| Nitrous oxide (N2O) emissions from Transport (Energy) (Mt CO... | 0.218 | + |

#### WELLNESS_LIVING_CONDITIONS_PC2

| Indicator | Loading | Direction |
|-----------|---------|----------|
| People practicing open defecation, rural (% of rural populat... | 0.257 | + |
| People using at least basic sanitation services, rural (% of... | 0.253 | - |
| Access to electricity (% of population)... | 0.242 | - |
| Urban population growth (annual %)... | 0.240 | + |
| Access to electricity, urban (% of urban population)... | 0.238 | - |

#### WELLNESS_LIVING_CONDITIONS_PC3

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Rural land area where elevation is below 5 meters (% of tota... | 0.315 | + |
| Electricity production from oil, gas and coal sources (% of ... | 0.313 | + |
| Urban land area where elevation is below 5 meters (% of tota... | 0.301 | + |
| Renewable electricity output (% of total electricity output)... | 0.298 | - |
| Electricity production from hydroelectric sources (% of tota... | 0.258 | - |

#### WELLNESS_LIVING_CONDITIONS_PC4

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Machinery and transport equipment (% of value added in manuf... | 0.311 | + |
| Rural population (% of total population)... | 0.294 | - |
| Urban population (% of total population)... | 0.294 | + |
| Rural population growth (annual %)... | 0.222 | - |
| Electricity production from coal sources (% of total)... | 0.218 | + |

#### WELLNESS_LIVING_CONDITIONS_PC5

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Electricity production from oil sources (% of total)... | 0.337 | + |
| Transport services (% of service imports, BoP)... | 0.327 | + |
| Transport services (% of commercial service imports)... | 0.323 | + |
| Machinery and transport equipment (% of value added in manuf... | 0.273 | - |
| Population living in slums (% of urban population)... | 0.232 | - |

#### WELLNESS_LIVING_CONDITIONS_PC6

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Electricity production from renewable sources, excluding hyd... | 0.318 | + |
| International tourism, receipts for passenger transport item... | 0.304 | + |
| Rural population (% of total population)... | 0.279 | + |
| Urban population (% of total population)... | 0.279 | - |
| Electricity production from natural gas sources (% of total)... | 0.262 | - |


**Loadings heatmap (top 20):** `loadings_heatmap.png`

## 5. Country Profiles
### Country Rankings

Top 3 and Bottom 3 countries per component:

#### WELLNESS_LIVING_CONDITIONS_PC1

**Highest:**
1. India: 15.71
2. Philippines: 4.25
3. Pakistan: 1.47

**Lowest:**
1. Cameroon: -3.40
2. Angola: -4.20
3. Haiti: -4.95

#### WELLNESS_LIVING_CONDITIONS_PC2

**Highest:**
1. Angola: 6.10
2. Nigeria: 5.59
3. India: 4.36

**Lowest:**
1. Ecuador: -3.12
2. Morocco: -3.42
3. Jamaica: -3.88

#### WELLNESS_LIVING_CONDITIONS_PC3

**Highest:**
1. Bangladesh: 6.74
2. Haiti: 4.03
3. Jamaica: 3.06

**Lowest:**
1. Kenya: -2.36
2. Angola: -3.13
3. Paraguay: -3.80

#### WELLNESS_LIVING_CONDITIONS_PC4

**Highest:**
1. Botswana: 5.32
2. Morocco: 2.87
3. Haiti: 2.41

**Lowest:**
1. Kenya: -1.95
2. Pakistan: -2.85
3. Bangladesh: -4.32

#### WELLNESS_LIVING_CONDITIONS_PC5

**Highest:**
1. Haiti: 3.20
2. Nicaragua: 3.17
3. India: 2.38

**Lowest:**
1. Nigeria: -2.00
2. Botswana: -2.07
3. Philippines: -4.23

#### WELLNESS_LIVING_CONDITIONS_PC6

**Highest:**
1. Kenya: 3.40
2. Philippines: 2.65
3. Haiti: 1.94

**Lowest:**
1. Paraguay: -2.09
2. Nigeria: -2.43
3. Ecuador: -3.41


**Country profiles heatmap:** `country_profiles_heatmap.png`

## 6. Variance & Stability
### Component Variance

| Component | Variance | Coefficient of Variation |
|-----------|----------|-------------------------|
| WELLNESS_LIVING_CONDITIONS_PC1 | 17.908 | 470569288676917504.0% |
| WELLNESS_LIVING_CONDITIONS_PC2 | 10.248 | 1601899366861913600.0% |
| WELLNESS_LIVING_CONDITIONS_PC3 | 6.208 | 975728523384204160.0% |
| WELLNESS_LIVING_CONDITIONS_PC4 | 4.831 | 1414080092487198464.0% |
| WELLNESS_LIVING_CONDITIONS_PC5 | 3.616 | 706305418251432704.0% |
| WELLNESS_LIVING_CONDITIONS_PC6 | 3.139 | 10639290398330562560.0% |

**Variance plot:** `variance_plot.png`

## 7. Normality Tests
### Shapiro-Wilk Test for Normality

| Component | Statistic | p-value | Normal? |
|-----------|-----------|---------|--------|
| WELLNESS_LIVING_CONDITIONS_PC1 | 0.7003 | 0.0000 | ✗ |
| WELLNESS_LIVING_CONDITIONS_PC2 | 0.9040 | 0.0489 | ✗ |
| WELLNESS_LIVING_CONDITIONS_PC3 | 0.9325 | 0.1723 | ✓ |
| WELLNESS_LIVING_CONDITIONS_PC4 | 0.9827 | 0.9640 | ✓ |
| WELLNESS_LIVING_CONDITIONS_PC5 | 0.9672 | 0.6955 | ✓ |
| WELLNESS_LIVING_CONDITIONS_PC6 | 0.9828 | 0.9654 | ✓ |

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
