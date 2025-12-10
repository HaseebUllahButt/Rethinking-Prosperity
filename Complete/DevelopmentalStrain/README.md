# Developmental Strain Group Analysis

## Overview
Deep analysis of countries experiencing **rapid modernization with demographic transition stress** - where economic growth outpaces institutional and social adaptation.

**Countries in this group (~22):**  
China, South Korea, Japan, Vietnam, Poland, Chile, Czech Republic, Slovenia, Taiwan, Thailand, etc.

---

## 📊 Research Questions

### 1. What is "Developmental Strain"?
Countries with:
- **Rapid GDP growth** (CAGR >5% vs global ~2.5%)
- **Collapsed fertility rates** (0.7-1.2 children/woman, below replacement 2.1)
- **Traditional family breakdown before welfare maturity**
- **High work hours** (2000+ annual hours vs OECD 1600)
- **Demographic crisis** (aging population, declining birth rates)

### 2. Can rapid growth compensate for social collapse?
- Material progress (life expectancy ↑, infant mortality ↓)
- But psychological/social collapse (suicide ↑, family dissolution ↑)
- **The Paradox:** Growth without cohesion

### 3. Why did family collapse before institutions matured?
- Traditional extended family → single-child households
- Rising housing costs → delayed marriage/children
- Work intensification → time poverty
- Education costs → children become "luxury good"

---

## 📁 Folder Structure

```
DevelopmentalStrain/
├── scripts/
│   └── DEVELOPMENTAL_STRAIN_analysis.py  [Main group analysis]
├── data/
│   ├── ds_crisis_indicators.csv          [Summary metrics]
│   └── [group-specific processed data]
├── outputs/
│   ├── 01_ds_rapid_growth.png            [Dramatic GDP growth]
│   ├── 02_ds_development_trends.png      [Life exp, literacy, fertility, mortality]
│   ├── 03_ds_gdp_ranking.png             [Within-group GDP variation]
│   ├── 04_ds_suicide_lifeexp.png         [Life expectancy vs suicide scatter]
│   └── 05_ds_correlation_matrix.png      [Within-group correlations]
└── README.md                             [This file]
```

---

## 🚀 How to Run

```bash
cd /home/haseeb/Downloads/WDI_CSV/Complete/DevelopmentalStrain

# Run the full analysis
python scripts/DEVELOPMENTAL_STRAIN_analysis.py

# Results will be in outputs/
```

---

## 📈 Analysis Modules

### **ANALYSIS 1: Rapid Growth Patterns (1990-2023)**
- GDP per capita growth trajectory (with CAGR calculation)
- Life expectancy, literacy, infant mortality, fertility trends
- **Key insight:** Material progress ✓, Fertility collapse ✓ (substitution effect)
- **Question:** Is rapid growth sustainable when no children want to be born?

### **ANALYSIS 2: Within-Group Country Variation**
- GDP ranking from lowest to highest within DS group
- Suicide vs Life Expectancy scatter (labeled by country)
- **Question:** Are the lower-income DS countries (Vietnam, Poland) more resilient?

### **ANALYSIS 3: Within-Group Correlations**
- Spearman correlation matrix
- Which development indicators predict suicide within DS group?
- Does GDP growth predict mental health? (Should be stronger here due to recent changes)

### **ANALYSIS 4: Demographic Crisis Summary**
- Average suicide rate, life expectancy, GDP per capita, inequality
- **Question:** How does DS group's demographic outlook differ from others?

---

## 🔍 Key Insights to Look For

1. **The Demographic Cliff**: Fertility rates below 1.0 in several countries
2. **Growth Without Cohesion**: High GDP growth, low family formation
3. **Suicide in Wealthy DS Countries**: South Korea, Japan have high suicide despite/because of wealth
4. **Work Trap**: Extremely long work hours across the group
5. **Late Capitalism Adapted**: Consumerism + rapid growth = total atomization

---

## 📊 Theoretical Framework

### Why Developmental Strain differs from High Cost Capitalism:

| Dimension | Developmental Strain | High Cost Capitalism |
|-----------|------------------|------------------|
| **Growth Rate** | Very high (5-9% CAGR) | Moderate (2-3% CAGR) |
| **Family Structure** | Collapsed recently | Long-term breakdown |
| **Institutions** | Growing but inadequate | Mature but weak |
| **Work Hours** | Extreme (2000+ hrs/yr) | High (1700-1900 hrs/yr) |
| **Suicide Trajectory** | Rising with growth | Persistent/stable |
| **Housing Costs** | Skyrocketing | Unaffordable |
| **Demographic Future** | Population decline | Aging population |

---

## Data Sources

All data sourced from centralized `/data/processed/` directory:
- `global_classification_refined.csv` - Country group assignments
- `merged_country_data.csv` - GDP and economic data
- `merged_data.csv` - Cross-sectional indicators
- `wdi_extra_timeseries.csv` - Development indicators
- `developmental_strain.csv` - Fertility and work hours data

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

## 🎓 Research Value

This group is critical for testing:
1. **Easterlin Paradox**: Does growth beyond subsistence reduce happiness?
2. **Piketty's r > g**: Does rapid growth worsen inequality?
3. **Social Capital Erosion**: Does growth without institutions erode cohesion?
4. **Demographic Transition**: When does fertility become "too low"?

---

**Last Updated:** December 10, 2025  
**Status:** Analysis Framework Ready
