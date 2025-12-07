# Exploratory Data Analysis: WELLNESS_SOCIAL

**Generated:** December 7, 2025
**Components:** 3
**Countries:** 20

---


## 1. Data Integrity
### Missing Values
- **No missing values detected** ✓

### Duplicates
- **No duplicate rows** ✓

### Outliers (IQR Method)
- `WELLNESS_SOCIAL_PC2`: 1 outliers (5.0%)

## 2. Univariate Distributions
**Summary statistics saved to:** `summary_statistics.csv`

### Distribution Characteristics

| Component | Mean | Std | Skewness | Kurtosis | Shape |
|-----------|------|-----|----------|----------|-------|
| WELLNESS_SOCIAL_PC1 | -0.00 | 3.76 | 0.32 | -1.26 | Symmetric |
| WELLNESS_SOCIAL_PC2 | -0.00 | 1.95 | 0.91 | 0.20 | Right-skewed |
| WELLNESS_SOCIAL_PC3 | 0.00 | 1.84 | -0.18 | -1.32 | Symmetric |

**Distribution plots:** `distributions.png`

## 3. Correlations & Relationships
### Strong Correlations (|r| > 0.5)

- **No strong correlations found** (components are well-separated) ✓

**Correlation heatmap:** `correlation_heatmap.png`

## 4. Component Loadings Analysis
### Top Contributing Indicators per Component

#### WELLNESS_SOCIAL_PC1

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Poverty gap at $8.30 a day (2021 PPP) (%)... | 0.260 | + |
| Poverty headcount ratio at $4.20 a day (2021 PPP) (% of popu... | 0.255 | + |
| Multidimensional poverty headcount ratio (World Bank) (% of ... | 0.253 | + |
| Vulnerable employment, female (% of female employment) (mode... | 0.247 | + |
| Poverty headcount ratio at $8.30 a day (2021 PPP) (% of popu... | 0.245 | + |

#### WELLNESS_SOCIAL_PC2

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Contributing family workers, female (% of female employment)... | 0.403 | + |
| Proportion of population pushed further below the 60% median... | 0.388 | - |
| Proportion of population pushed or further pushed below the ... | 0.342 | - |
| Contributing family workers, total (% of total employment) (... | 0.309 | + |
| Proportion of population pushed below the $3.65 ($ 2017 PPP)... | 0.278 | + |

#### WELLNESS_SOCIAL_PC3

| Indicator | Loading | Direction |
|-----------|---------|----------|
| Proportion of population pushed below the $2.15 ($ 2017 PPP)... | 0.372 | + |
| Proportion of population pushed or further pushed below the ... | 0.331 | + |
| Proportion of population pushed below the $3.65 ($ 2017 PPP)... | 0.301 | + |
| Proportion of population pushed below the 60% median consump... | 0.295 | + |
| Proportion of population pushed or further pushed below the ... | 0.280 | + |


**Loadings heatmap (top 20):** `loadings_heatmap.png`

## 5. Country Profiles
### Country Rankings

Top 3 and Bottom 3 countries per component:

#### WELLNESS_SOCIAL_PC1

**Highest:**
1. Nigeria: 6.18
2. Haiti: 5.65
3. Kenya: 5.53

**Lowest:**
1. Sri Lanka: -4.15
2. Paraguay: -4.23
3. Jamaica: -5.59

#### WELLNESS_SOCIAL_PC2

**Highest:**
1. India: 4.87
2. Bangladesh: 3.27
3. Pakistan: 2.81

**Lowest:**
1. Nigeria: -2.08
2. Honduras: -2.21
3. Cameroon: -2.29

#### WELLNESS_SOCIAL_PC3

**Highest:**
1. India: 2.43
2. Angola: 2.43
3. Nicaragua: 2.12

**Lowest:**
1. Ghana: -2.09
2. Botswana: -2.69
3. Kenya: -3.23


**Country profiles heatmap:** `country_profiles_heatmap.png`

## 6. Variance & Stability
### Component Variance

| Component | Variance | Coefficient of Variation |
|-----------|----------|-------------------------|
| WELLNESS_SOCIAL_PC1 | 14.142 | 1693588838551221760.0% |
| WELLNESS_SOCIAL_PC2 | 3.819 | 4400534445721604096.0% |
| WELLNESS_SOCIAL_PC3 | 3.393 | 4147621316616930304.0% |

**Variance plot:** `variance_plot.png`

## 7. Normality Tests
### Shapiro-Wilk Test for Normality

| Component | Statistic | p-value | Normal? |
|-----------|-----------|---------|--------|
| WELLNESS_SOCIAL_PC1 | 0.9197 | 0.0976 | ✓ |
| WELLNESS_SOCIAL_PC2 | 0.9115 | 0.0680 | ✓ |
| WELLNESS_SOCIAL_PC3 | 0.9308 | 0.1601 | ✓ |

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
