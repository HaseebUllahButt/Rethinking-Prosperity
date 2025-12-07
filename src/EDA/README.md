# 🔍 EDA Directory - Deep Exploratory Data Analysis

## 🎯 Purpose

Comprehensive exploratory data analysis (EDA) for **each indicator category** following statistical best practices. Each category gets its own detailed analysis covering data integrity, distributions, correlations, loadings, country profiles, variance, and normality tests.

## 📊 Categories Analyzed

Seven separate EDA reports, one for each category:

1. **ECONOMIC_GROWTH** (8 components, 459 indicators)
2. **WELLNESS_HEALTH** (6 components, 93 indicators)
3. **WELLNESS_EDUCATION** (8 components, 146 indicators)
4. **WELLNESS_SOCIAL** (3 components, 26 indicators)
5. **WELLNESS_ENVIRONMENT** (4 components, 74 indicators)
6. **WELLNESS_LIVING_CONDITIONS** (6 components, 57 indicators)
7. **WELLNESS_DEMOGRAPHICS** (8 components, 498 indicators)

## 📁 Directory Structure

```
EDA/
├── perform_deep_eda.py           # Main EDA script
├── README.md                      # This file
├── eda_run.log                    # Execution log
│
├── ECONOMIC_GROWTH/
│   ├── EDA_REPORT.md              # Comprehensive markdown report
│   ├── eda_metadata.json          # Machine-readable summary
│   ├── summary_statistics.csv     # Descriptive statistics
│   ├── correlation_matrix.csv     # Component correlations
│   ├── distributions.png          # Distribution plots (histograms + KDE)
│   ├── correlation_heatmap.png    # Correlation visualization
│   ├── loadings_heatmap.png       # Top 20 indicator contributions
│   ├── country_profiles_heatmap.png # Country comparisons
│   └── variance_plot.png          # Variance across components
│
├── WELLNESS_HEALTH/
│   └── [same files as above]
│
├── WELLNESS_EDUCATION/
│   └── [same files as above]
│
├── WELLNESS_SOCIAL/
│   └── [same files as above]
│
├── WELLNESS_ENVIRONMENT/
│   └── [same files as above]
│
├── WELLNESS_LIVING_CONDITIONS/
│   └── [same files as above]
│
└── WELLNESS_DEMOGRAPHICS/
    └── [same files as above]
```

## 🔬 Analysis Components

### **1. Data Integrity Checks**
✅ **Missing Values**: Detection and quantification  
✅ **Duplicates**: Row duplication checks  
✅ **Outliers**: IQR method (1.5×IQR beyond Q1/Q3)

**Example Findings:**
- ECONOMIC_GROWTH: 0 missing, 0 duplicates, 6 components with outliers
- All categories: Clean data with PCA-transformed components

### **2. Univariate Distributions**
📊 **Statistical Properties**:
- Mean, Std, Min, Max, Quartiles
- **Skewness**: Measures asymmetry
  - |skew| < 0.5: Symmetric
  - skew > 0: Right-skewed
  - skew < 0: Left-skewed
- **Kurtosis**: Measures tail heaviness
  - |kurt| > 3: Heavy-tailed (outlier-prone)

📈 **Visualizations**:
- Histograms with overlaid KDE curves
- Identifies normal vs skewed vs multimodal shapes

**Example Findings:**
- ECONOMIC_GROWTH_PC1: Right-skewed (3.45), heavy-tailed (11.54) - India dominates
- Most PC2-PC8: Symmetric distributions
- Health/Education: More balanced across countries

### **3. Correlations & Relationships**
🔗 **Correlation Analysis**:
- Pearson correlation matrix (linear relationships)
- Strong correlation threshold: |r| > 0.5
- PCA ensures components are orthogonal (near-zero correlations)

📉 **Heatmaps**:
- Color-coded correlation matrices
- Triangular display (avoid redundancy)
- Red (negative) to Blue (positive)

**Example Findings:**
- ECONOMIC_GROWTH: No strong inter-component correlations (PCA successful)
- Components capture independent dimensions
- Validates dimensionality reduction

### **4. Component Loadings Analysis**
🎯 **Indicator Contributions**:
- Top 5 indicators per component
- Loading magnitude shows contribution strength
- Direction (+/-) shows relationship type

🗺️ **Loadings Heatmaps**:
- Top 20 most influential indicators
- Shows which indicators define each PC
- Helps interpret PC meaning

**Example Findings - ECONOMIC_GROWTH_PC1:**
- GDP per capita: +0.32
- GNI per capita: +0.31
- Final consumption: +0.29
→ PC1 = "Overall Economic Size"

**Example Findings - HEALTH_PC1:**
- Life expectancy: +0.28
- Infant mortality: -0.27
- Healthcare access: +0.25
→ PC1 = "Overall Health Status"

### **5. Country Profiles**
🌍 **Country Rankings**:
- Top 3 and Bottom 3 per component
- Identifies leaders and laggards
- Reveals country-specific strengths/weaknesses

🎨 **Profile Heatmaps**:
- Standardized scores (z-scores)
- Green = above average, Red = below average
- Reveals patterns across countries

**Example Findings - ECONOMIC_GROWTH_PC1:**
- **Highest**: India (+48.4), Indonesia (+9.2), Philippines (+5.1)
- **Lowest**: Haiti (-9.0), Angola (-6.6), Botswana (-7.2)

**Example Findings - HEALTH_PC1:**
- **Highest**: Nigeria (+12.7), Angola (+7.4), Pakistan (+4.3)
- **Lowest**: Jamaica (-8.0), Ecuador (-7.9), Paraguay (-8.5)

### **6. Variance & Stability**
📏 **Component Variance**:
- Variance = spread of values
- Coefficient of Variation (CV) = (std/mean) × 100%
- High variance → more differentiation between countries

📊 **Variance Plots**:
- Bar charts showing variance per component
- PC1 typically highest (captures most variation)

**Example Findings:**
- PC1s have 2-10x higher variance than later PCs
- Later PCs capture nuanced differences
- Validates PCA variance ordering

### **7. Normality Tests**
🔔 **Shapiro-Wilk Test**:
- Tests if distribution is normal (Gaussian)
- p-value > 0.05 → likely normal
- p-value < 0.05 → non-normal

📈 **Implications**:
- Normal: Use parametric tests (t-test, ANOVA, Pearson correlation)
- Non-normal: Use non-parametric tests (Mann-Whitney, Spearman)

**Example Findings - ECONOMIC_GROWTH:**
- Normal: 5/8 components (PC2, PC3, PC6, PC7, PC8)
- Non-normal: 3/8 (PC1, PC4, PC5) - due to outliers

**Example Findings - HEALTH:**
- Normal: 4/6 components
- Allows parametric statistical tests for most analyses

## 📈 Key Insights by Category

### **ECONOMIC_GROWTH**
- **PC1 dominance**: India has +48.4 (extreme outlier)
- **Strong differentiation**: High variance in PC1 (economic size)
- **Low correlations**: Components capture independent economic dimensions
- **Mixed distributions**: Some skewed (PC1), some symmetric (PC6-8)

### **WELLNESS_HEALTH**
- **More balanced**: No extreme outliers like Economic PC1
- **Symmetric distributions**: Most components normally distributed
- **Clear leaders**: Nigeria, Angola (but high mortality/disease)
- **Clear laggards**: Jamaica, Ecuador, Paraguay

### **WELLNESS_EDUCATION**
- **Wide variation**: Countries differ significantly in education access
- **Gender patterns**: Separate PCs for equity vs quality
- **Regional clusters**: South Asia vs Latin America patterns

### **WELLNESS_SOCIAL**
- **Fewest components** (3): Social indicators highly correlated
- **PC1 dominance** (51.7% variance): Employment equity
- **Clear social structure**: Workers vs family vs community

### **WELLNESS_ENVIRONMENT**
- **Resource extraction PC1** (49.3%): Dominates environmental profile
- **Sustainability PC2** (16.5%): Renewable energy adoption
- **High country variance**: Wide environmental diversity

### **WELLNESS_LIVING_CONDITIONS**
- **Infrastructure PC1** (29.8%): Water, sanitation, electricity
- **Housing PC2** (17.1%): Quality of dwellings
- **Urban-rural gaps**: Major differences in living standards

### **WELLNESS_DEMOGRAPHICS**
- **Most indicators** (498): Rich demographic data
- **Age structure PC1** (25.2%): Young vs aging populations
- **Urbanization PC2** (14.7%): Rural vs urban societies
- **High complexity**: 8 PCs needed to capture 76% variance

## 🎯 Using the EDA Results

### **For Hypothesis Testing**
```python
# Check if economic growth correlates with wellness
import pandas as pd

econ = pd.read_csv('ECONOMIC_GROWTH/summary_statistics.csv')
health = pd.read_csv('WELLNESS_HEALTH/summary_statistics.csv')

# Compare variance: economic vs wellness
print("Economic variance:", econ['var'].mean())
print("Health variance:", health['var'].mean())
```

### **For Visualization Strategy**
1. **Use distributions.png** to see data shapes → choose appropriate charts
2. **Use country_profiles_heatmap.png** to identify interesting countries
3. **Use loadings_heatmap.png** to understand what PCs represent
4. **Use correlation_heatmap.png** to avoid redundant comparisons

### **For Statistical Modeling**
1. **Check normality tests** → choose parametric vs non-parametric
2. **Check outliers** → decide whether to transform or robust methods
3. **Check correlations** → assess multicollinearity

### **For Storytelling**
1. **Country rankings** → identify success/failure cases
2. **Outliers** → find interesting anomalies (India's economy, Nigeria's health)
3. **Distribution shapes** → understand typical vs extreme values

## 🔧 Reproducing the Analysis

```bash
# 1. Activate virtual environment
cd /home/salar/DV-Project
source myvenv/bin/activate

# 2. Run deep EDA
cd src/EDA
python3 perform_deep_eda.py

# Output: 7 category directories with 9 files each
```

### **Requirements**
- Python 3.12+
- pandas, numpy
- matplotlib, seaborn
- scipy (stats, statistical tests)
- PCA outputs from ../PCA/

### **Customization**
Edit `perform_deep_eda.py` to:
- Change outlier threshold (default: 1.5×IQR)
- Add more statistical tests (e.g., Kolmogorov-Smirnov)
- Modify visualization styles
- Add time series analysis (if temporal data available)

## 📊 Statistical Methods Used

### **Descriptive Statistics**
- Mean, Median, Std, Min, Max, Q1, Q3
- Skewness (asymmetry measure)
- Kurtosis (tail heaviness measure)

### **Outlier Detection**
- **IQR Method**: Values beyond Q1 - 1.5×IQR or Q3 + 1.5×IQR
- Robust to extreme values
- Standard in exploratory analysis

### **Correlation**
- **Pearson correlation**: Linear relationships
- Range: -1 (perfect negative) to +1 (perfect positive)
- PCA ensures near-zero correlations between components

### **Normality Testing**
- **Shapiro-Wilk Test**: Tests against normal distribution
- Null hypothesis: Data is normally distributed
- Reject if p < 0.05

### **Variance Analysis**
- **Variance**: Measure of spread
- **Coefficient of Variation**: Normalized variance (std/mean)
- Helps identify most informative components

## 🎨 Visualization Guide

### **distributions.png**
- **What**: Histograms with KDE overlays for each component
- **Use**: Identify skewness, multimodality, outliers
- **Interpretation**: 
  - Bell curve → normal distribution
  - Long right tail → right-skewed (few high values)
  - Bimodal → two distinct groups

### **correlation_heatmap.png**
- **What**: Symmetric matrix showing pairwise correlations
- **Use**: Identify redundant components
- **Interpretation**:
  - Blue → positive correlation
  - Red → negative correlation
  - White → no correlation (ideal for PCA)

### **loadings_heatmap.png**
- **What**: Top 20 indicators × all components
- **Use**: Understand what each PC represents
- **Interpretation**:
  - Bright red → strong negative loading
  - Bright blue → strong positive loading
  - Cluster patterns → related indicators

### **country_profiles_heatmap.png**
- **What**: Standardized scores (z-scores) for all countries
- **Use**: Compare countries across components
- **Interpretation**:
  - Green → above average performance
  - Red → below average performance
  - Rows = countries, Columns = components

### **variance_plot.png**
- **What**: Bar chart of variance per component
- **Use**: See which components capture most variation
- **Interpretation**:
  - PC1 highest → most important dimension
  - Declining pattern → PCA working correctly

## 📚 Example Use Cases

### **1. Identify Outlier Countries**
```
Check: EDA_REPORT.md → Section 1 → Outliers
Result: India (ECONOMIC_GROWTH_PC1), Nigeria (HEALTH_PC1)
Action: Investigate why these countries are extreme
```

### **2. Choose Statistical Tests**
```
Check: EDA_REPORT.md → Section 7 → Normality Tests
If normal: Use Pearson correlation, t-tests
If non-normal: Use Spearman rank correlation, Mann-Whitney U
```

### **3. Interpret Principal Components**
```
Check: EDA_REPORT.md → Section 4 → Component Loadings
Example: ECONOMIC_GROWTH_PC1 → Top indicators = GDP, GNI, consumption
Interpretation: PC1 represents "Overall Economic Size"
```

### **4. Compare Country Performance**
```
Check: country_profiles_heatmap.png
Identify: Bangladesh strong in PC3, weak in PC1
Interpretation: Good in specific dimension, not overall size
```

### **5. Validate PCA Quality**
```
Check: correlation_heatmap.png
Expect: Near-zero correlations (off-diagonal close to 0)
Result: Confirms components are independent
```

## 🚨 Important Notes

### **Data Characteristics**
- **20 countries only**: 16 excluded due to insufficient coverage
- **Cross-sectional**: Single time point (most recent values)
- **PCA-transformed**: Components, not raw indicators
- **Standardized**: All scaled to mean=0, std≠1 (after PCA)

### **Limitations**
1. **Sample size**: Only 20 countries → limited statistical power
2. **Temporal**: No time series → can't assess trends
3. **Missingness**: Original data had gaps (imputed before PCA)
4. **Outliers**: Keep vs remove decision affects results

### **Best Practices**
- ✅ Review ALL sections of each category's EDA_REPORT.md
- ✅ Check visualizations before statistical modeling
- ✅ Consider normality when choosing tests
- ✅ Account for outliers in interpretations
- ✅ Cross-reference with PCA loadings to understand PC meanings

## 📞 Files & Scripts

**Main Script**: `perform_deep_eda.py` (Python class `CategoryEDA`)

**Input Dependencies**:
- `../PCA/<CATEGORY>_components.csv` - PCA scores per country
- `../PCA/<CATEGORY>_loadings.csv` - Indicator contributions

**Output Location**: `/home/salar/DV-Project/src/EDA/<CATEGORY>/`

**Last Run**: December 7, 2025

---

## 🎯 Next Steps

1. **Review each category's EDA_REPORT.md** for detailed findings
2. **Compare across categories** to identify patterns
3. **Use insights for visualization strategy**:
   - Scatter plots for relationships
   - Box plots for distributions
   - Heatmaps for country comparisons
4. **Test hypothesis**: Economic growth ≠ wellness improvement
5. **Create interactive dashboards** based on key findings

---

For detailed category-specific findings, navigate to each subdirectory and review the comprehensive `EDA_REPORT.md`.
