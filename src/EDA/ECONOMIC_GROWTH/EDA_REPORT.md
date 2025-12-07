# Exploratory Data Analysis: ECONOMIC_GROWTH

**Generated:** December 7, 2025
**Components:** 8
**Countries:** 20

---


## 1. Data Integrity
### Missing Values
- **No missing values detected** ✓

### Duplicates
- **No duplicate rows** ✓

### Outliers (IQR Method)
- `ECONOMIC_GROWTH_PC1`: 1 outliers (5.0%)
- `ECONOMIC_GROWTH_PC2`: 2 outliers (10.0%)
- `ECONOMIC_GROWTH_PC3`: 2 outliers (10.0%)
- `ECONOMIC_GROWTH_PC4`: 2 outliers (10.0%)
- `ECONOMIC_GROWTH_PC5`: 1 outliers (5.0%)
- `ECONOMIC_GROWTH_PC8`: 1 outliers (5.0%)

## 2. Univariate Distributions
**Summary statistics saved to:** `summary_statistics.csv`

### Distribution Characteristics

| Component | Mean | Std | Skewness | Kurtosis | Shape |
|-----------|------|-----|----------|----------|-------|
| ECONOMIC_GROWTH_PC1 | -0.00 | 12.03 | 3.45 | 11.54 | Right-skewed, Heavy-tailed |
| ECONOMIC_GROWTH_PC2 | 0.00 | 7.38 | 1.02 | 0.96 | Right-skewed |
| ECONOMIC_GROWTH_PC3 | 0.00 | 7.02 | -0.64 | -0.12 | Left-skewed |
| ECONOMIC_GROWTH_PC4 | -0.00 | 6.25 | 1.74 | 2.41 | Right-skewed |
| ECONOMIC_GROWTH_PC5 | 0.00 | 5.30 | -0.73 | 0.78 | Left-skewed |
| ECONOMIC_GROWTH_PC6 | -0.00 | 4.96 | -0.19 | -0.67 | Symmetric |
| ECONOMIC_GROWTH_PC7 | 0.00 | 4.63 | -0.23 | -0.84 | Symmetric |
| ECONOMIC_GROWTH_PC8 | 0.00 | 4.31 | -0.09 | 0.49 | Symmetric |

**Distribution plots:** `distributions.png`

## 3. Correlations & Relationships
### Strong Correlations (|r| > 0.5)

- **No strong correlations found** (components are well-separated) ✓

**Correlation heatmap:** `correlation_heatmap.png`

## 4. Component Loadings Analysis
### Top Contributing Indicators per Component

#### ECONOMIC_GROWTH_PC1

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Manufacturing, value added (constant 2015 US$)... | 0.084 | + |
| External debt stocks, long-term (DOD, current US$)... | 0.084 | + |
| External debt stocks, total (DOD, current US$)... | 0.084 | + |
| Imports of goods and services (constant 2015 US$)... | 0.084 | + |
| Merchandise imports (current US$)... | 0.083 | + |

#### ECONOMIC_GROWTH_PC2

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Domestic credit to private sector by banks (% of GDP)... | 0.109 | + |
| Monetary Sector credit to private sector (% GDP)... | 0.109 | + |
| Domestic credit to private sector (% of GDP)... | 0.103 | + |
| Exports of goods and services (constant LCU)... | 0.103 | + |
| Exports as a capacity to import (constant LCU)... | 0.103 | + |

#### ECONOMIC_GROWTH_PC3

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Services, value added (% of GDP)... | 0.122 | + |
| Labor force participation rate for ages 15-24, female (%) (m... | 0.108 | - |
| Labor force participation rate for ages 15-24, female (%) (n... | 0.107 | - |
| Government expenditure on education, total (% of GDP)... | 0.102 | + |
| Firms using banks to finance investment (% of firms)... | 0.102 | + |

#### ECONOMIC_GROWTH_PC4

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Industry (including construction), value added per worker (c... | 0.148 | + |
| Unemployment, male (% of male labor force) (modeled ILO esti... | 0.133 | + |
| Unemployment, male (% of male labor force) (national estimat... | 0.130 | + |
| Unemployment, total (% of total labor force) (modeled ILO es... | 0.128 | + |
| Unemployment, total (% of total labor force) (national estim... | 0.126 | + |

#### ECONOMIC_GROWTH_PC5

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Account ownership at a financial institution or with a mobil... | 0.142 | + |
| Account ownership at a financial institution or with a mobil... | 0.135 | + |
| Account ownership at a financial institution or with a mobil... | 0.135 | + |
| Transport services (% of commercial service imports)... | 0.134 | - |
| Transport services (% of service imports, BoP)... | 0.133 | - |

#### ECONOMIC_GROWTH_PC6

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Lead time to import, median case (days)... | 0.120 | + |
| Gross savings (% of GNI)... | 0.110 | + |
| Energy use (kg of oil equivalent) per $1,000 GDP (constant 2... | 0.109 | - |
| Gross savings (% of GDP)... | 0.108 | + |
| Energy intensity level of primary energy (MJ/$2017 PPP GDP)... | 0.106 | - |

#### ECONOMIC_GROWTH_PC7

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Personal remittances, received (% of GDP)... | 0.128 | + |
| Merchandise imports from low- and middle-income economies in... | 0.125 | - |
| Armed forces personnel (% of total labor force)... | 0.122 | - |
| Merchandise imports from low- and middle-income economies ou... | 0.117 | - |
| Merchandise exports to low- and middle-income economies in E... | 0.116 | - |

#### ECONOMIC_GROWTH_PC8

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Merchandise exports to low- and middle-income economies in L... | 0.147 | + |
| Food exports (% of merchandise exports)... | 0.137 | + |
| Net financial flows, RDB concessional (NFL, current US$)... | 0.135 | - |
| Merchandise imports from low- and middle-income economies in... | 0.134 | + |
| Terms of trade adjustment (constant LCU)... | 0.121 | - |


**Loadings heatmap (top 20):** `loadings_heatmap.png`

## 5. Country Profiles
### Country Rankings

Top 3 and Bottom 3 countries per component:

#### ECONOMIC_GROWTH_PC1

**Highest:**
1. India: 48.36
2. Philippines: 5.09
3. Pakistan: 3.97

**Lowest:**
1. Angola: -6.63
2. Botswana: -7.16
3. Haiti: -8.98

#### ECONOMIC_GROWTH_PC2

**Highest:**
1. Paraguay: 18.50
2. Cambodia: 16.06
3. Guatemala: 3.94

**Lowest:**
1. Cameroon: -7.32
2. Angola: -7.98
3. Haiti: -11.26

#### ECONOMIC_GROWTH_PC3

**Highest:**
1. Botswana: 10.89
2. Morocco: 9.69
3. Sri Lanka: 6.33

**Lowest:**
1. Cambodia: -10.81
2. Nigeria: -13.01
3. Angola: -15.32

#### ECONOMIC_GROWTH_PC4

**Highest:**
1. Botswana: 17.66
2. Angola: 14.63
3. India: 4.04

**Lowest:**
1. Cameroon: -3.99
2. Bangladesh: -5.72
3. Pakistan: -7.41

#### ECONOMIC_GROWTH_PC5

**Highest:**
1. Ghana: 9.08
2. Kenya: 5.59
3. Nigeria: 5.57

**Lowest:**
1. Pakistan: -4.38
2. Cambodia: -7.16
3. Haiti: -14.15

#### ECONOMIC_GROWTH_PC6

**Highest:**
1. Angola: 8.87
2. Bangladesh: 5.53
3. Pakistan: 5.27

**Lowest:**
1. Kenya: -5.00
2. Paraguay: -8.09
3. Haiti: -10.04

#### ECONOMIC_GROWTH_PC7

**Highest:**
1. Nicaragua: 7.29
2. Philippines: 6.04
3. Guatemala: 5.90

**Lowest:**
1. Bangladesh: -5.69
2. Paraguay: -6.28
3. Sri Lanka: -9.28

#### ECONOMIC_GROWTH_PC8

**Highest:**
1. Pakistan: 8.23
2. Paraguay: 7.76
3. Guatemala: 4.79

**Lowest:**
1. Philippines: -3.51
2. Ghana: -5.00
3. Cambodia: -10.42


**Country profiles heatmap:** `country_profiles_heatmap.png`

## 6. Variance & Stability
### Component Variance

| Component | Variance | Coefficient of Variation |
|-----------|----------|-------------------------|
| ECONOMIC_GROWTH_PC1 | 144.606 | 1917054935467317248.0% |
| ECONOMIC_GROWTH_PC2 | 54.432 | 16613395127747209216.0% |
| ECONOMIC_GROWTH_PC3 | 49.241 | 987585696477900032.0% |
| ECONOMIC_GROWTH_PC4 | 39.036 | 37517259979459125248.0% |
| ECONOMIC_GROWTH_PC5 | 28.071 | 701798980661880704.0% |
| ECONOMIC_GROWTH_PC6 | 24.611 | 5585514303407784960.0% |
| ECONOMIC_GROWTH_PC7 | 21.437 | 1303239173695018496.0% |
| ECONOMIC_GROWTH_PC8 | 18.552 | 9698999466301290496.0% |

**Variance plot:** `variance_plot.png`

## 7. Normality Tests
### Shapiro-Wilk Test for Normality

| Component | Statistic | p-value | Normal? |
|-----------|-----------|---------|--------|
| ECONOMIC_GROWTH_PC1 | 0.5384 | 0.0000 | ✗ |
| ECONOMIC_GROWTH_PC2 | 0.8973 | 0.0368 | ✗ |
| ECONOMIC_GROWTH_PC3 | 0.9431 | 0.2745 | ✓ |
| ECONOMIC_GROWTH_PC4 | 0.7845 | 0.0005 | ✗ |
| ECONOMIC_GROWTH_PC5 | 0.9557 | 0.4615 | ✓ |
| ECONOMIC_GROWTH_PC6 | 0.9678 | 0.7085 | ✓ |
| ECONOMIC_GROWTH_PC7 | 0.9674 | 0.6995 | ✓ |
| ECONOMIC_GROWTH_PC8 | 0.9576 | 0.4968 | ✓ |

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
