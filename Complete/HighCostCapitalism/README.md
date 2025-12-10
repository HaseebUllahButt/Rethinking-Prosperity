# High Cost Capitalism Group Analysis

## Overview
Deep analysis of the **Low Institutional Support, Low Societal Buffer** countries that epitomize modern consumerism and market-driven economies.

**Countries in this group (~50):**  
USA, UK, Canada, Australia, Argentina, Spain, Chile, Ireland, Israel, Greece, Portugal, etc.

---

## 📊 Research Questions

### 1. What defines "High Cost Capitalism"?
Countries with:
- **Weak institutional support** (Low welfare spending, weak safety nets)
- **Weak societal buffer** (Family breakdown, low social trust)
- **High economic precarity** (Debt, housing unaffordability)
- **Atomization** (Individual vs collective responsibility)

### 2. Do these countries show distinct mental health crises?
- Are suicide rates elevated compared to other groups?
- How does within-group variation reveal different outcomes?
- Which structural factors (inequality, unemployment) correlate with suicide?

### 3. What is the cost of high consumerism?
- GDP growth vs mental health outcomes
- Housing affordability vs family formation
- Work hours vs life satisfaction
- Inequality trends within the group

---

## 📁 Folder Structure

```
HighCostCapitalism/
├── scripts/
│   └── HIGH_COST_analysis.py          [Main group analysis]
├── data/
│   ├── hcc_crisis_indicators.csv      [Summary metrics]
│   └── [group-specific processed data]
├── outputs/
│   ├── 01_hcc_group_trends.png        [Material progress trends]
│   ├── 02_hcc_gdp_ranking.png         [Inter-country GDP variation]
│   ├── 03_hcc_within_group_suicide.png [Country variation in suicide]
│   └── 04_hcc_correlation_matrix.png  [Within-group correlations]
└── README.md                          [This file]
```

---

## 🚀 How to Run

```bash
cd /home/haseeb/Downloads/WDI_CSV/Complete/HighCostCapitalism

# Run the full analysis
python scripts/HIGH_COST_analysis.py

# Results will be in outputs/
```

---

## 📈 Analysis Modules

### **ANALYSIS 1: Group Trends (1990-2023)**
- Life expectancy, literacy, infant mortality, hospital access
- Shows material progress within the group
- **Question:** If material progress is strong, why mental health problems?

### **ANALYSIS 2: Inter-Country Variation**
- GDP per capita ranking within the group
- Suicide rate vs GDP scatter plot with country labels
- **Question:** Are the poorest countries in this group (Argentina, Greece) suffering more?

### **ANALYSIS 3: Within-Group Correlations**
- Spearman correlation matrix of key indicators
- Which factors predict suicide within the HCC group?
- Does GDP per capita correlate with suicide? (Easterlin Paradox)

### **ANALYSIS 4: Crisis Indicators Summary**
- Average suicide rate, inequality, unemployment, life expectancy
- **Question:** How does HCC group compare to global average?

---

## 🔍 Key Insights to Look For

1. **Suicide Paradox**: High GDP countries with elevated suicide rates
2. **Inequality Curse**: Even within wealthy group, inequality varies greatly
3. **Work-Life Imbalance**: Long work hours despite high productivity
4. **Housing Crisis**: Unaffordable housing across all HCC countries
5. **Family Atomization**: Breakdown of family as safety net

---

## Data Sources

All data sourced from centralized `/data/processed/` directory:
- `global_classification_refined.csv` - Country group assignments
- `merged_country_data.csv` - GDP and economic data
- `merged_data.csv` - Cross-sectional indicators
- `wdi_extra_timeseries.csv` - Development indicators

---

## Dependencies

```
pandas, numpy, matplotlib, seaborn, scipy
```

Install via:
```bash
pip install -r ../../requirements.txt
```

---

**Last Updated:** December 10, 2025  
**Status:** Analysis Framework Ready
