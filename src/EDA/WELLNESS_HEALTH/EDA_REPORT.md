# Exploratory Data Analysis: WELLNESS_HEALTH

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
- `WELLNESS_HEALTH_PC2`: 1 outliers (5.0%)
- `WELLNESS_HEALTH_PC3`: 2 outliers (10.0%)
- `WELLNESS_HEALTH_PC6`: 2 outliers (10.0%)

## 2. Univariate Distributions
**Summary statistics saved to:** `summary_statistics.csv`

### Distribution Characteristics

| Component | Mean | Std | Skewness | Kurtosis | Shape |
|-----------|------|-----|----------|----------|-------|
| WELLNESS_HEALTH_PC1 | -0.00 | 5.91 | 0.24 | -0.77 | Symmetric |
| WELLNESS_HEALTH_PC2 | 0.00 | 3.72 | -0.45 | 0.11 | Symmetric |
| WELLNESS_HEALTH_PC3 | -0.00 | 3.33 | -1.44 | 1.40 | Left-skewed |
| WELLNESS_HEALTH_PC4 | 0.00 | 2.60 | -0.20 | -0.77 | Symmetric |
| WELLNESS_HEALTH_PC5 | -0.00 | 2.31 | 0.16 | -0.81 | Symmetric |
| WELLNESS_HEALTH_PC6 | -0.00 | 2.24 | 1.48 | 2.11 | Right-skewed |

**Distribution plots:** `distributions.png`

## 3. Correlations & Relationships
### Strong Correlations (|r| > 0.5)

- **No strong correlations found** (components are well-separated) ✓

**Correlation heatmap:** `correlation_heatmap.png`

## 4. Component Loadings Analysis
### Top Contributing Indicators per Component

#### WELLNESS_HEALTH_PC1

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Mortality rate attributed to unsafe water, unsafe sanitation... | 0.165 | + |
| Mortality rate, under-5, female (per 1,000 live births)... | 0.154 | + |
| Mortality rate, under-5 (per 1,000 live births)... | 0.154 | + |
| Mortality rate, under-5, male (per 1,000 live births)... | 0.153 | + |
| Proportion of population pushed further below the $3.65 ($ 2... | 0.152 | + |

#### WELLNESS_HEALTH_PC2

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Mortality rate attributed to unintentional poisoning, female... | 0.212 | + |
| Mortality rate attributed to unintentional poisoning (per 10... | 0.203 | + |
| Mortality caused by road traffic injury (per 100,000 populat... | 0.189 | + |
| Mortality rate attributed to unintentional poisoning, male (... | 0.181 | + |
| Incidence of HIV, all (per 1,000 uninfected population)... | 0.177 | + |

#### WELLNESS_HEALTH_PC3

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Proportion of population pushed or further pushed below the ... | 0.242 | + |
| External health expenditure per capita, PPP (current interna... | 0.224 | - |
| Proportion of population pushed further below the 60% median... | 0.219 | + |
| External health expenditure per capita (current US$)... | 0.218 | - |
| Prevalence of HIV, male (% ages 15-24)... | 0.200 | - |

#### WELLNESS_HEALTH_PC4

| Indicator | Loading | Direction |
|-----------|---------|----------|
| External health expenditure (% of current health expenditure... | 0.296 | + |
| Adults (ages 15+) and children (ages 0-14) newly infected wi... | 0.180 | - |
| Domestic private health expenditure per capita (current US$)... | 0.179 | - |
| Current health expenditure per capita (current US$)... | 0.175 | - |
| Current health expenditure per capita, PPP (current internat... | 0.166 | - |

#### WELLNESS_HEALTH_PC5

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Prevalence of stunting, height for age, male (% of children ... | 0.226 | + |
| Death rate, crude (per 1,000 people)... | 0.224 | - |
| Prevalence of stunting, height for age, male (modeled estima... | 0.222 | + |
| Prevalence of stunting, height for age (modeled estimate, % ... | 0.221 | + |
| Prevalence of stunting, height for age, female (modeled esti... | 0.220 | + |

#### WELLNESS_HEALTH_PC6

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Mortality from CVD, cancer, diabetes or CRD between exact ag... | 0.286 | + |
| Incidence of tuberculosis (per 100,000 people)... | 0.277 | + |
| Mortality from CVD, cancer, diabetes or CRD between exact ag... | 0.267 | + |
| Antiretroviral therapy coverage (% of people living with HIV... | 0.259 | - |
| Mortality from CVD, cancer, diabetes or CRD between exact ag... | 0.214 | + |


**Loadings heatmap (top 20):** `loadings_heatmap.png`

## 5. Country Profiles
### Country Rankings

Top 3 and Bottom 3 countries per component:

#### WELLNESS_HEALTH_PC1

**Highest:**
1. Nigeria: 12.65
2. Angola: 7.44
3. Cameroon: 6.74

**Lowest:**
1. Ecuador: -7.87
2. Jamaica: -7.97
3. Paraguay: -8.51

#### WELLNESS_HEALTH_PC2

**Highest:**
1. Botswana: 7.16
2. Kenya: 4.56
3. Cameroon: 3.17

**Lowest:**
1. Sri Lanka: -3.84
2. Bangladesh: -6.02
3. India: -8.64

#### WELLNESS_HEALTH_PC3

**Highest:**
1. Nigeria: 3.21
2. Angola: 3.13
3. Guatemala: 2.80

**Lowest:**
1. India: -4.57
2. Sri Lanka: -6.02
3. Botswana: -9.32

#### WELLNESS_HEALTH_PC4

**Highest:**
1. Haiti: 5.03
2. Ghana: 2.68
3. Bangladesh: 2.29

**Lowest:**
1. Angola: -3.27
2. Guatemala: -3.38
3. India: -5.06

#### WELLNESS_HEALTH_PC5

**Highest:**
1. Guatemala: 4.71
2. Angola: 2.94
3. Botswana: 2.79

**Lowest:**
1. Paraguay: -3.01
2. Jamaica: -3.34
3. Nigeria: -3.40

#### WELLNESS_HEALTH_PC6

**Highest:**
1. Philippines: 6.54
2. Pakistan: 4.23
3. Botswana: 2.14

**Lowest:**
1. Kenya: -1.80
2. Nigeria: -2.17
3. Sri Lanka: -3.16


**Country profiles heatmap:** `country_profiles_heatmap.png`

## 6. Variance & Stability
### Component Variance

| Component | Variance | Coefficient of Variation |
|-----------|----------|-------------------------|
| WELLNESS_HEALTH_PC1 | 34.887 | 3325055554378665984.0% |
| WELLNESS_HEALTH_PC2 | 13.809 | 2574691702772490240.0% |
| WELLNESS_HEALTH_PC3 | 11.067 | 1362031905586786304.0% |
| WELLNESS_HEALTH_PC4 | 6.753 | 835953682802834944.0% |
| WELLNESS_HEALTH_PC5 | 5.331 | 20796171639810039808.0% |
| WELLNESS_HEALTH_PC6 | 5.018 | 1681355627726268416.0% |

**Variance plot:** `variance_plot.png`

## 7. Normality Tests
### Shapiro-Wilk Test for Normality

| Component | Statistic | p-value | Normal? |
|-----------|-----------|---------|--------|
| WELLNESS_HEALTH_PC1 | 0.9597 | 0.5385 | ✓ |
| WELLNESS_HEALTH_PC2 | 0.9786 | 0.9146 | ✓ |
| WELLNESS_HEALTH_PC3 | 0.8335 | 0.0029 | ✗ |
| WELLNESS_HEALTH_PC4 | 0.9558 | 0.4640 | ✓ |
| WELLNESS_HEALTH_PC5 | 0.9618 | 0.5805 | ✓ |
| WELLNESS_HEALTH_PC6 | 0.8584 | 0.0074 | ✗ |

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
