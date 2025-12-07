# Exploratory Data Analysis: WELLNESS_EDUCATION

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
- `WELLNESS_EDUCATION_PC1`: 2 outliers (10.0%)
- `WELLNESS_EDUCATION_PC2`: 2 outliers (10.0%)
- `WELLNESS_EDUCATION_PC3`: 2 outliers (10.0%)
- `WELLNESS_EDUCATION_PC5`: 1 outliers (5.0%)
- `WELLNESS_EDUCATION_PC6`: 2 outliers (10.0%)
- `WELLNESS_EDUCATION_PC8`: 1 outliers (5.0%)

## 2. Univariate Distributions
**Summary statistics saved to:** `summary_statistics.csv`

### Distribution Characteristics

| Component | Mean | Std | Skewness | Kurtosis | Shape |
|-----------|------|-----|----------|----------|-------|
| WELLNESS_EDUCATION_PC1 | -0.00 | 6.15 | -0.58 | -0.36 | Left-skewed |
| WELLNESS_EDUCATION_PC2 | -0.00 | 4.07 | -0.66 | 0.58 | Left-skewed |
| WELLNESS_EDUCATION_PC3 | 0.00 | 3.87 | 0.24 | 0.49 | Symmetric |
| WELLNESS_EDUCATION_PC4 | 0.00 | 3.70 | 0.12 | -0.52 | Symmetric |
| WELLNESS_EDUCATION_PC5 | 0.00 | 3.24 | 0.84 | 0.99 | Right-skewed |
| WELLNESS_EDUCATION_PC6 | 0.00 | 3.02 | 0.58 | -0.12 | Right-skewed |
| WELLNESS_EDUCATION_PC7 | 0.00 | 2.81 | -0.03 | -0.68 | Symmetric |
| WELLNESS_EDUCATION_PC8 | 0.00 | 2.75 | -0.49 | -0.24 | Symmetric |

**Distribution plots:** `distributions.png`

## 3. Correlations & Relationships
### Strong Correlations (|r| > 0.5)

- **No strong correlations found** (components are well-separated) ✓

**Correlation heatmap:** `correlation_heatmap.png`

## 4. Component Loadings Analysis
### Top Contributing Indicators per Component

#### WELLNESS_EDUCATION_PC1

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Educational attainment, at least completed primary, populati... | 0.141 | + |
| Educational attainment, at least completed primary, populati... | 0.139 | + |
| School enrollment, secondary (% gross)... | 0.139 | + |
| Literacy rate, adult female (% of females ages 15 and above)... | 0.138 | + |
| Literacy rate, youth total (% of people ages 15-24)... | 0.137 | + |

#### WELLNESS_EDUCATION_PC2

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Primary education, duration (years)... | 0.217 | + |
| Secondary education, vocational pupils... | 0.188 | - |
| Lower secondary school starting age (years)... | 0.185 | + |
| Secondary education, teachers... | 0.177 | - |
| Secondary education, teachers, female... | 0.176 | - |

#### WELLNESS_EDUCATION_PC3

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Unemployment with advanced education (% of total labor force... | 0.178 | + |
| Unemployment with advanced education, male (% of male labor ... | 0.177 | + |
| Labor force with basic education (% of total working-age pop... | 0.169 | - |
| Unemployment with basic education, female (% of female labor... | 0.168 | + |
| Unemployment with basic education, male (% of male labor for... | 0.164 | + |

#### WELLNESS_EDUCATION_PC4

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Educational attainment, at least completed lower secondary, ... | 0.189 | + |
| Expenditure on primary education (% of government expenditur... | 0.185 | - |
| Educational attainment, at least completed post-secondary, p... | 0.179 | + |
| Educational attainment, at least completed post-secondary, p... | 0.171 | + |
| Educational attainment, at least completed upper secondary, ... | 0.166 | + |

#### WELLNESS_EDUCATION_PC5

| Indicator | Loading | Direction |
|-----------|---------|----------|
| School enrollment, primary, female (% gross)... | 0.222 | + |
| School enrollment, primary (% gross)... | 0.216 | + |
| School enrollment, primary, male (% gross)... | 0.208 | + |
| Current education expenditure, tertiary (% of total expendit... | 0.183 | + |
| Pupil-teacher ratio, tertiary... | 0.176 | - |

#### WELLNESS_EDUCATION_PC6

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Pupil-teacher ratio, preprimary... | 0.201 | + |
| Labor force with basic education (% of total working-age pop... | 0.181 | + |
| Labor force with basic education, male (% of male working-ag... | 0.164 | + |
| Adjusted savings: education expenditure (current US$)... | 0.158 | + |
| Current education expenditure, primary (% of total expenditu... | 0.147 | - |

#### WELLNESS_EDUCATION_PC7

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Expenditure on tertiary education (% of government expenditu... | 0.231 | + |
| Share of youth not in education, employment or training, fem... | 0.192 | + |
| Educational attainment, at least completed post-secondary, p... | 0.186 | + |
| Share of youth not in education, employment or training, tot... | 0.186 | + |
| Trained teachers in secondary education, female (% of female... | 0.182 | - |

#### WELLNESS_EDUCATION_PC8

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Current education expenditure, total (% of total expenditure... | 0.241 | + |
| Current education expenditure, secondary (% of total expendi... | 0.220 | + |
| Adolescents out of school, female (% of female lower seconda... | 0.207 | + |
| Adolescents out of school (% of lower secondary school age)... | 0.189 | + |
| Government expenditure on education, total (% of government ... | 0.170 | + |


**Loadings heatmap (top 20):** `loadings_heatmap.png`

## 5. Country Profiles
### Country Rankings

Top 3 and Bottom 3 countries per component:

#### WELLNESS_EDUCATION_PC1

**Highest:**
1. Ecuador: 8.43
2. Philippines: 7.60
3. Sri Lanka: 7.39

**Lowest:**
1. Pakistan: -8.30
2. Haiti: -11.71
3. Angola: -12.88

#### WELLNESS_EDUCATION_PC2

**Highest:**
1. Botswana: 8.14
2. Haiti: 3.75
3. Jamaica: 2.85

**Lowest:**
1. Bangladesh: -5.77
2. Pakistan: -5.98
3. India: -10.04

#### WELLNESS_EDUCATION_PC3

**Highest:**
1. Morocco: 8.29
2. Botswana: 6.87
3. India: 4.08

**Lowest:**
1. Angola: -2.55
2. Cambodia: -3.90
3. Nigeria: -8.86

#### WELLNESS_EDUCATION_PC4

**Highest:**
1. Nigeria: 7.92
2. Botswana: 5.00
3. India: 3.73

**Lowest:**
1. Cambodia: -4.85
2. Guatemala: -5.69
3. Nicaragua: -6.27

#### WELLNESS_EDUCATION_PC5

**Highest:**
1. Haiti: 8.85
2. India: 4.58
3. Nigeria: 2.96

**Lowest:**
1. Sri Lanka: -3.62
2. Cameroon: -4.26
3. Angola: -4.97

#### WELLNESS_EDUCATION_PC6

**Highest:**
1. Angola: 6.58
2. India: 5.95
3. Cambodia: 3.76

**Lowest:**
1. Sri Lanka: -3.86
2. Pakistan: -3.97
3. Haiti: -4.32

#### WELLNESS_EDUCATION_PC7

**Highest:**
1. Botswana: 5.53
2. Nicaragua: 3.30
3. Bangladesh: 3.14

**Lowest:**
1. Sri Lanka: -3.67
2. Haiti: -3.68
3. Kenya: -5.26

#### WELLNESS_EDUCATION_PC8

**Highest:**
1. Cameroon: 4.30
2. Honduras: 3.95
3. Guatemala: 3.86

**Lowest:**
1. Angola: -3.75
2. Bangladesh: -4.40
3. Sri Lanka: -6.03


**Country profiles heatmap:** `country_profiles_heatmap.png`

## 6. Variance & Stability
### Component Variance

| Component | Variance | Coefficient of Variation |
|-----------|----------|-------------------------|
| WELLNESS_EDUCATION_PC1 | 37.813 | 3258078257270280192.0% |
| WELLNESS_EDUCATION_PC2 | 16.596 | 4238946294210895360.0% |
| WELLNESS_EDUCATION_PC3 | 14.981 | 4357772022224907776.0% |
| WELLNESS_EDUCATION_PC4 | 13.693 | 2777523801512595456.0% |
| WELLNESS_EDUCATION_PC5 | 10.504 | 7297883499246319616.0% |
| WELLNESS_EDUCATION_PC6 | 9.131 | 477495257920445696.0% |
| WELLNESS_EDUCATION_PC7 | 7.875 | 2246719493151398400.0% |
| WELLNESS_EDUCATION_PC8 | 7.589 | 2757004772644081664.0% |

**Variance plot:** `variance_plot.png`

## 7. Normality Tests
### Shapiro-Wilk Test for Normality

| Component | Statistic | p-value | Normal? |
|-----------|-----------|---------|--------|
| WELLNESS_EDUCATION_PC1 | 0.9347 | 0.1903 | ✓ |
| WELLNESS_EDUCATION_PC2 | 0.9264 | 0.1314 | ✓ |
| WELLNESS_EDUCATION_PC3 | 0.9347 | 0.1901 | ✓ |
| WELLNESS_EDUCATION_PC4 | 0.9801 | 0.9358 | ✓ |
| WELLNESS_EDUCATION_PC5 | 0.9512 | 0.3850 | ✓ |
| WELLNESS_EDUCATION_PC6 | 0.9411 | 0.2516 | ✓ |
| WELLNESS_EDUCATION_PC7 | 0.9809 | 0.9456 | ✓ |
| WELLNESS_EDUCATION_PC8 | 0.9426 | 0.2681 | ✓ |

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
