# Exploratory Data Analysis: WELLNESS_DEMOGRAPHICS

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
- `WELLNESS_DEMOGRAPHICS_PC2`: 1 outliers (5.0%)
- `WELLNESS_DEMOGRAPHICS_PC6`: 1 outliers (5.0%)

## 2. Univariate Distributions
**Summary statistics saved to:** `summary_statistics.csv`

### Distribution Characteristics

| Component | Mean | Std | Skewness | Kurtosis | Shape |
|-----------|------|-----|----------|----------|-------|
| WELLNESS_DEMOGRAPHICS_PC1 | 0.00 | 11.49 | 0.39 | -0.86 | Symmetric |
| WELLNESS_DEMOGRAPHICS_PC2 | -0.00 | 8.78 | 2.30 | 5.84 | Right-skewed, Heavy-tailed |
| WELLNESS_DEMOGRAPHICS_PC3 | 0.00 | 6.92 | -0.38 | 0.02 | Symmetric |
| WELLNESS_DEMOGRAPHICS_PC4 | -0.00 | 6.38 | -0.36 | -0.66 | Symmetric |
| WELLNESS_DEMOGRAPHICS_PC5 | -0.00 | 5.64 | -0.18 | -0.12 | Symmetric |
| WELLNESS_DEMOGRAPHICS_PC6 | -0.00 | 5.10 | -0.66 | 0.51 | Left-skewed |
| WELLNESS_DEMOGRAPHICS_PC7 | 0.00 | 4.90 | -0.24 | -1.10 | Symmetric |
| WELLNESS_DEMOGRAPHICS_PC8 | -0.00 | 4.50 | -0.29 | -0.03 | Symmetric |

**Distribution plots:** `distributions.png`

## 3. Correlations & Relationships
### Strong Correlations (|r| > 0.5)

- **No strong correlations found** (components are well-separated) ✓

**Correlation heatmap:** `correlation_heatmap.png`

## 4. Component Loadings Analysis
### Top Contributing Indicators per Component

#### WELLNESS_DEMOGRAPHICS_PC1

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Birth rate, crude (per 1,000 people)... | 0.084 | + |
| Multidimensional poverty headcount ratio (UNDP) (% of popula... | 0.084 | + |
| Population ages 0-14, male (% of male population)... | 0.084 | + |
| Population ages 0-14 (% of total population)... | 0.084 | + |
| Population ages 0-14, female (% of female population)... | 0.083 | + |

#### WELLNESS_DEMOGRAPHICS_PC2

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Population ages 0-14, female... | 0.110 | + |
| Population ages 0-14, total... | 0.110 | + |
| Population ages 0-14, male... | 0.110 | + |
| Number of deaths ages 15-19 years... | 0.109 | + |
| Urban population... | 0.108 | + |

#### WELLNESS_DEMOGRAPHICS_PC3

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Employment to population ratio, 15+, male (%) (national esti... | 0.135 | + |
| Employment to population ratio, 15+, male (%) (modeled ILO e... | 0.134 | + |
| Employment to population ratio, ages 15-24, total (%) (natio... | 0.129 | + |
| Employment to population ratio, ages 15-24, total (%) (model... | 0.128 | + |
| Employment to population ratio, ages 15-24, male (%) (modele... | 0.125 | + |

#### WELLNESS_DEMOGRAPHICS_PC4

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Account ownership at a financial institution or with a mobil... | 0.118 | + |
| Account ownership at a financial institution or with a mobil... | 0.114 | + |
| Account ownership at a financial institution or with a mobil... | 0.113 | + |
| Educational attainment, at least completed primary, populati... | 0.111 | + |
| Account ownership at a financial institution or with a mobil... | 0.110 | + |

#### WELLNESS_DEMOGRAPHICS_PC5

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Labor force participation rate for ages 15-24, male (%) (nat... | 0.104 | + |
| Coverage of social safety net programs in 3rd quintile (% of... | 0.103 | + |
| Coverage of social safety net programs in 4th quintile (% of... | 0.101 | + |
| Population ages 25-29, male (% of male population)... | 0.098 | + |
| Coverage of social safety net programs in 2nd quintile (% of... | 0.098 | + |

#### WELLNESS_DEMOGRAPHICS_PC6

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Government Effectiveness: Number of Sources... | 0.115 | + |
| School enrollment, primary, female (% gross)... | 0.108 | - |
| PM2.5 pollution, population exposed to levels exceeding WHO ... | 0.106 | + |
| Access to electricity, urban (% of urban population)... | 0.106 | + |
| School enrollment, primary (% gross)... | 0.104 | - |

#### WELLNESS_DEMOGRAPHICS_PC7

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Part time employment, total (% of total employment)... | 0.148 | + |
| Part time employment, male (% of total male employment)... | 0.134 | + |
| Part time employment, female (% of total female employment)... | 0.124 | + |
| Claims on central government (annual growth as % of broad mo... | 0.124 | - |
| Adjusted net savings, excluding particulate emission damage ... | 0.117 | - |

#### WELLNESS_DEMOGRAPHICS_PC8

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Population ages 25-29, female (% of female population)... | 0.155 | + |
| School enrollment, primary and secondary (gross), gender par... | 0.146 | + |
| Literacy rate, youth (ages 15-24), gender parity index (GPI)... | 0.139 | + |
| Population ages 20-24, female (% of female population)... | 0.139 | + |
| School enrollment, primary, male (% net)... | 0.133 | - |


**Loadings heatmap (top 20):** `loadings_heatmap.png`

## 5. Country Profiles
### Country Rankings

Top 3 and Bottom 3 countries per component:

#### WELLNESS_DEMOGRAPHICS_PC1

**Highest:**
1. Angola: 21.90
2. Nigeria: 19.41
3. Cameroon: 15.66

**Lowest:**
1. Ecuador: -12.44
2. Sri Lanka: -16.26
3. Jamaica: -16.53

#### WELLNESS_DEMOGRAPHICS_PC2

**Highest:**
1. India: 31.01
2. Pakistan: 8.81
3. Bangladesh: 6.98

**Lowest:**
1. Jamaica: -6.63
2. Paraguay: -7.94
3. Botswana: -8.20

#### WELLNESS_DEMOGRAPHICS_PC3

**Highest:**
1. Cambodia: 12.30
2. Nigeria: 8.09
3. Bangladesh: 7.82

**Lowest:**
1. Haiti: -6.79
2. Morocco: -8.41
3. Botswana: -16.76

#### WELLNESS_DEMOGRAPHICS_PC4

**Highest:**
1. Nigeria: 11.42
2. Kenya: 6.76
3. Ghana: 6.16

**Lowest:**
1. Haiti: -9.30
2. Pakistan: -11.08
3. Morocco: -12.27

#### WELLNESS_DEMOGRAPHICS_PC5

**Highest:**
1. Botswana: 10.60
2. India: 7.97
3. Nicaragua: 6.06

**Lowest:**
1. Kenya: -7.31
2. Ghana: -7.57
3. Sri Lanka: -12.69

#### WELLNESS_DEMOGRAPHICS_PC6

**Highest:**
1. Pakistan: 8.68
2. Kenya: 5.51
3. Cameroon: 4.75

**Lowest:**
1. Sri Lanka: -4.74
2. Angola: -6.01
3. Haiti: -13.37

#### WELLNESS_DEMOGRAPHICS_PC7

**Highest:**
1. Cameroon: 8.07
2. Nicaragua: 5.50
3. Haiti: 5.06

**Lowest:**
1. Bangladesh: -5.92
2. Botswana: -7.03
3. Nigeria: -9.24

#### WELLNESS_DEMOGRAPHICS_PC8

**Highest:**
1. Haiti: 8.73
2. Bangladesh: 6.05
3. Botswana: 4.40

**Lowest:**
1. Morocco: -4.20
2. Cameroon: -5.67
3. Angola: -10.46


**Country profiles heatmap:** `country_profiles_heatmap.png`

## 6. Variance & Stability
### Component Variance

| Component | Variance | Coefficient of Variation |
|-----------|----------|-------------------------|
| WELLNESS_DEMOGRAPHICS_PC1 | 132.032 | 12937165634905096192.0% |
| WELLNESS_DEMOGRAPHICS_PC2 | 77.109 | 4056102342539239424.0% |
| WELLNESS_DEMOGRAPHICS_PC3 | 47.884 | inf% |
| WELLNESS_DEMOGRAPHICS_PC4 | 40.737 | 3593049330744123392.0% |
| WELLNESS_DEMOGRAPHICS_PC5 | 31.802 | 4617694210033359872.0% |
| WELLNESS_DEMOGRAPHICS_PC6 | 25.979 | 1093074840863166976.0% |
| WELLNESS_DEMOGRAPHICS_PC7 | 23.982 | inf% |
| WELLNESS_DEMOGRAPHICS_PC8 | 20.231 | 595789908690845440.0% |

**Variance plot:** `variance_plot.png`

## 7. Normality Tests
### Shapiro-Wilk Test for Normality

| Component | Statistic | p-value | Normal? |
|-----------|-----------|---------|--------|
| WELLNESS_DEMOGRAPHICS_PC1 | 0.9514 | 0.3885 | ✓ |
| WELLNESS_DEMOGRAPHICS_PC2 | 0.7485 | 0.0002 | ✗ |
| WELLNESS_DEMOGRAPHICS_PC3 | 0.9769 | 0.8887 | ✓ |
| WELLNESS_DEMOGRAPHICS_PC4 | 0.9585 | 0.5146 | ✓ |
| WELLNESS_DEMOGRAPHICS_PC5 | 0.9627 | 0.5993 | ✓ |
| WELLNESS_DEMOGRAPHICS_PC6 | 0.9501 | 0.3687 | ✓ |
| WELLNESS_DEMOGRAPHICS_PC7 | 0.9495 | 0.3596 | ✓ |
| WELLNESS_DEMOGRAPHICS_PC8 | 0.9813 | 0.9497 | ✓ |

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
