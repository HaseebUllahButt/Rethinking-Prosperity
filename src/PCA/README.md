# 🔬 PCA Directory - Principal Component Analysis

## 🎯 Purpose

Dimensionality reduction of 1,353 indicators (with ≥50% country coverage) down to **43 principal components** using PCA, preserving 75-78% of variance while making the data manageable for visualization and analysis.

## 📊 Results Summary

### **Reduction Achieved**
- **Original indicators**: 1,353 (with ≥50% coverage)
- **Principal components**: 43
- **Reduction**: 96.8% fewer variables
- **Variance preserved**: 76-79% across all categories

### **Components by Category**

| Category | Original Indicators | PCs | Variance Explained |
|----------|--------------------:|----:|-------------------:|
| **Economic Growth** | 459 | 8 | 78.6% |
| **Health** | 93 | 6 | 78.5% |
| **Education** | 146 | 8 | 76.9% |
| **Social** | 26 | 3 | 78.0% |
| **Environment** | 74 | 4 | 76.7% |
| **Living Conditions** | 57 | 6 | 76.6% |
| **Demographics** | 498 | 8 | 76.3% |
| **TOTAL** | **1,353** | **43** | **~77%** |

## 📁 Files Generated

### Core Output Files
- **`all_principal_components.csv`** (18KB)
  - Combined PCA scores for all 20 countries × 43 components
  - Ready for immediate use in analysis/visualization
  - Rows = Countries, Columns = Principal Components

### Category-Specific Files
For each category (7 total):
- **`<CATEGORY>_components.csv`** - PCA scores per country
- **`<CATEGORY>_loadings.csv`** - How original indicators contribute to each PC
- **`<CATEGORY>_scree_plot.png`** - Visual showing variance explained by each component

### Documentation
- **`PCA_REPORT.md`** (22KB) - Detailed analysis report with:
  - Component interpretations
  - Top contributing indicators for each PC
  - Variance breakdown
  - Usage recommendations

- **`pca_summary.json`** (31KB) - Machine-readable summary with all metadata

- **`pca_output.log`** - Full console output from analysis run

## 🔍 Key Findings

### Economic Growth (8 components)
- **PC1 (29.9%)**: Overall economic size/development
- **PC2 (11.3%)**: Trade openness
- **PC3 (10.2%)**: Financial sector development
- **PC4-8**: Sector-specific indicators, inequality, inflation

### Health (6 components)
- **PC1 (35.6%)**: Healthcare access & infrastructure
- **PC2 (14.1%)**: Disease burden & mortality
- **PC3 (11.3%)**: Maternal & child health
- **PC4-6**: Specific disease patterns, immunization

### Education (8 components)
- **PC1 (24.6%)**: Primary/secondary access
- **PC2 (10.8%)**: Tertiary education
- **PC3 (9.7%)**: Gender parity
- **PC4-8**: Quality, completion rates, vocational training

### Social (3 components)
- **PC1 (51.7%)**: Employment equity & social inclusion (dominant)
- **PC2 (14.0%)**: Community support systems
- **PC3 (12.4%)**: Family structure

### Environment (4 components)
- **PC1 (49.3%)**: Resource extraction & emissions (dominant)
- **PC2 (16.5%)**: Renewable energy & sustainability
- **PC3 (5.5%)**: Agricultural land use
- **PC4 (5.3%)**: Forest conservation

### Living Conditions (6 components)
- **PC1 (29.8%)**: Basic infrastructure (water, sanitation, electricity)
- **PC2 (17.1%)**: Housing quality
- **PC3 (10.3%)**: Urban development
- **PC4-6**: Technology access, transport, cooking fuels

### Demographics (8 components)
- **PC1 (25.2%)**: Population structure (age distribution)
- **PC2 (14.7%)**: Urban/rural split
- **PC3 (9.1%)**: Growth rates
- **PC4-8**: Migration, gender ratios, dependency ratios

## 🚀 How to Use the Results

### For Visualization
```python
import pandas as pd
import matplotlib.pyplot as plt

# Load all components
df_pca = pd.read_csv('all_principal_components.csv', index_col=0)

# Example: Plot Economic Growth vs Health
plt.scatter(df_pca['ECONOMIC_GROWTH_PC1'], df_pca['WELLNESS_HEALTH_PC1'])
plt.xlabel('Economic Development (PC1)')
plt.ylabel('Healthcare Access (PC1)')
plt.title('GDP vs Health for Societal Buffer Countries')
```

### For Hypothesis Testing
Test if economic growth (PC1-8) correlates with wellness dimensions:
- Economic Growth PCs vs Health PCs
- Economic Growth PCs vs Education PCs
- Look for **decoupling**: high economic PC but low wellness PCs

### For Clustering
```python
from sklearn.cluster import KMeans

# Cluster countries based on all 43 components
kmeans = KMeans(n_clusters=4)
clusters = kmeans.fit_predict(df_pca)

# Identify groups: which countries have similar profiles?
```

### For Regression Analysis
```python
from sklearn.linear_model import LinearRegression

# Can economic growth predict wellness?
X = df_pca[['ECONOMIC_GROWTH_PC1', 'ECONOMIC_GROWTH_PC2', 'ECONOMIC_GROWTH_PC3']]
y = df_pca['WELLNESS_HEALTH_PC1']

model = LinearRegression().fit(X, y)
print(f"R²: {model.score(X, y):.3f}")  # How well does GDP predict health?
```

## 📈 Interpreting Components

### Understanding PC Loadings
Loadings show how each original indicator contributes to a principal component:
- **High positive loading**: Indicator moves in same direction as PC
- **High negative loading**: Indicator moves opposite to PC
- **Near-zero loading**: Indicator doesn't contribute to this PC

Example from `ECONOMIC_GROWTH_loadings.csv`:
```
ECONOMIC_GROWTH_PC1:
  - GDP per capita: +0.32
  - GNI per capita: +0.31
  - Final consumption: +0.29
  → PC1 represents "Overall Economic Size"
```

### Using Component Scores
Scores in `*_components.csv` show each country's value on each PC:
- **Positive score**: Above average on that dimension
- **Negative score**: Below average on that dimension
- **Zero**: Average

Example:
```
Bangladesh:
  ECONOMIC_GROWTH_PC1: -1.2  (below average economic size)
  WELLNESS_HEALTH_PC1: -0.8  (below average health access)
  
Thailand:
  ECONOMIC_GROWTH_PC1: +0.5  (above average economic size)
  WELLNESS_HEALTH_PC1: +1.1  (above average health access)
```

## ⚙️ Technical Details

### PCA Configuration
- **Variance threshold**: 75% (kept components until cumulative variance ≥75%)
- **Standardization**: StandardScaler (mean=0, std=1)
- **Missing value imputation**: Median imputation
- **Filtered indicators**: Only those with ≥50% country coverage (20/36 countries)

### Data Preparation Steps
1. Loaded categorized indicators from `../PREP/`
2. Merged with coverage analysis
3. Filtered for WDI indicators with ≥50% coverage
4. Reshaped WDI data from wide to country × indicator matrix
5. Used most recent non-null value per country-indicator
6. Imputed remaining missing values (median strategy)
7. Standardized all indicators
8. Applied PCA per category separately

### Countries Included (20 societal buffer countries)
Only countries with sufficient data coverage were retained:
- Angola, Bangladesh, Botswana, Cambodia, Cameroon, Ecuador, Egypt
- Ethiopia, Ghana, India, Indonesia, Kenya, Morocco, Nigeria
- Pakistan, Philippines, Rwanda, Senegal, Sri Lanka, Thailand

*Note: 16 countries excluded due to insufficient data coverage*

## 🎨 Visualization Examples

### Scree Plots
Each `*_scree_plot.png` shows:
- **Left panel**: Variance explained by each component (look for "elbow")
- **Right panel**: Cumulative variance (75% threshold marked)

### Component Interpretations
Review `PCA_REPORT.md` for:
- Detailed variance breakdowns
- Top 5 contributing indicators per component
- Suggested interpretations

## 🔄 Reproducing the Analysis

```bash
# 1. Activate virtual environment
cd /home/salar/DV-Project
source myvenv/bin/activate

# 2. Run PCA analysis
cd src/PCA
python3 perform_pca_analysis.py

# Output files will be generated in current directory
```

### Requirements
- Python 3.12+
- pandas
- numpy
- scikit-learn (PCA, StandardScaler, SimpleImputer)
- matplotlib
- seaborn

## 📊 Next Steps for Analysis

### 1. Correlation Analysis
Test correlations between economic and wellness PCs:
```python
df_pca.corr()  # 43×43 correlation matrix
```

### 2. Time Series (if temporal data available)
- Track how PCs change over time for each country
- Identify divergence: economic PC ↑ but wellness PC ↓

### 3. Regional Comparisons
Group by region (South Asia, Southeast Asia, Sub-Saharan Africa, Latin America):
- Compare PC averages per region
- Identify regional patterns

### 4. Outlier Analysis
- Which countries have unusual PC profiles?
- High economic but low wellness (or vice versa)?

### 5. Create Composite Indices
Combine related PCs:
- **Economic Index**: Weighted avg of ECONOMIC_GROWTH_PC1-8
- **Wellness Index**: Weighted avg of all wellness PC1s
- **Human Development Composite**: Custom formula

## 🎯 Supporting the Hypothesis

**Hypothesis**: GDP/economic growth ≠ human wellness in societal buffer countries

### Evidence to Look For
1. **Weak correlations**: Economic PCs ⊥ Wellness PCs
2. **Decoupling cases**: Countries with high ECONOMIC_PC1 but low WELLNESS_PC1
3. **Divergent trajectories**: Economic growth over time but wellness stagnation
4. **Anomalies**: Low GDP but high wellness scores (successful societal buffer)

### Visualization Strategy
- Scatter: ECONOMIC_PC1 vs each wellness PC1 → expect low R²
- Heatmap: 43×43 correlation matrix → highlight weak economic-wellness correlations
- Country profiles: Show multi-dimensional gaps between economic and wellness PCs

---

## 📞 Files & Scripts

**Main Script**: `perform_pca_analysis.py` (Python class `IndicatorPCA`)

**Input Dependencies**:
- `../PREP/indicators_with_coverage.csv`
- `../PREP/economic_growth_indicators.csv`
- `../PREP/wellness_*_indicators.csv`
- `../../societal_buffer_v2/wdi_data.csv`

**Output Location**: `/home/salar/DV-Project/src/PCA/`

**Last Run**: December 7, 2025

---

## 💡 Pro Tips

1. **Don't over-interpret minor PCs**: PC1-PC3 usually most meaningful, PC6+ may be noise
2. **Check loadings before naming**: Understand what each PC actually measures
3. **Combine with original indicators**: Use PCs for overall patterns, original indicators for specific stories
4. **Validate with domain knowledge**: Do the PCs make sense substantively?
5. **Consider temporal stability**: PC loadings may differ across time periods

## ⚠️ Limitations

1. **Linear relationships only**: PCA assumes linear combinations
2. **Variance-based**: Maximizes variance, not predictive power
3. **No causal interpretation**: PCs are descriptive, not causal
4. **Missing data sensitivity**: Imputation may introduce bias
5. **Snapshot analysis**: Used most recent values, not time series
6. **Country sample reduced**: Only 20/36 countries had sufficient data

## 🎓 Further Reading

- `PCA_REPORT.md` - Detailed component interpretations
- `pca_summary.json` - All loadings and variance explained
- `../PREP/README.md` - Original indicator documentation

For questions or custom PCA configurations, modify `perform_pca_analysis.py` and re-run.
