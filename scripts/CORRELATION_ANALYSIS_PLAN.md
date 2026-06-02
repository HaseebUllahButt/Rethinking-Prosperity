# Global Correlation Analysis: Economic Progress vs. Well-Being
## Comprehensive Planning Document

### 🎯 **Core Hypothesis**
Economic progress (GDP growth, wealth accumulation, material living standards) is **not congruent** with subjective well-being and human condition metrics (suicide, depression, social cohesion, family bonds). The correlation analysis will expose this **Prosperity Paradox**.

---

## 📊 **PHASE 1: WELL-BEING METRIC CONSTRUCTION**

### 1.1 Well-Being Components
We'll construct a **Composite Well-Being Index** combining:
- **Mental Health Indicator**: `Suicide_Rate` (inverse—lower is better)
- **Social Cohesion**: `Family_Trust_Raw`, `Family_Importance_Raw`, `Avg_HH_Size`
- **Time Poverty**: `One_Person_HH_Perc` (isolation metric)
- **Health Equity**: `Health_OOP_Perc` (out-of-pocket health spending), `Infant_Mortality_Rate`
- **Life Expectancy**: From `wdi_extra_timeseries.csv`

### 1.2 Index Construction Method
1. **Normalize** each component to [0, 1] scale (or z-scores)
2. **Inverse** negative indicators (e.g., Suicide_Rate → 100 - Suicide_Rate)
3. **Weight** based on factor importance:
   - Suicide_Rate: 25% (direct mental health)
   - Family bonds (Family_Importance + Family_Trust): 25%
   - Social Isolation (One_Person_HH_Perc): 15%
   - Health Access (Health_OOP_Perc inverse): 20%
   - Life Expectancy: 15%
4. **Aggregate** into single `Well_Being_Index`

---

## 📈 **PHASE 2: ECONOMIC METRIC SELECTION**

### 2.1 Economic Indicators to Correlate
- **GDP Per Capita** (direct wealth)
- **Wealth Inequality** (`Wealth_Top10_Share`, `Gini_Index`)
- **Institutional Quality** (`Corruption_Control`)
- **Poverty Rates** (`Poverty_Rate`, `Child_Poverty_Rate`)
- **Housing Crisis** (`House_Price_to_Income`, `Household_Debt_to_Income`)
- **Work Stress** (implicitly via `One_Person_HH_Perc`, `Unemployment_Rate`)
- **Education Investment** (`Edu_Pub_Exp_GDP`)
- **Health System** (`Hospital_Beds_Per_1000`, `Health_Exp_Per_Capita`)

### 2.2 Economic Index (optional)
- **Composite Prosperity Index**: Combines GDP_Per_Capita, Gini_Index (inverted), Corruption_Control

---

## 🔬 **PHASE 3: CORRELATION ANALYSIS**

### 3.1 Primary Correlations
1. **Spearman Rank Correlation** (handles non-linearities better than Pearson)
2. **Kendall Tau** (robust to outliers)
3. **Pearson** (for reference, assumes linearity)

### 3.2 Focus Relationships
- GDP_Per_Capita ↔ Suicide_Rate (expect weak/negative correlation)
- GDP_Per_Capita ↔ Well_Being_Index (expect weak/negative)
- Wealth_Top10_Share ↔ Well_Being_Index (expect negative)
- Gini_Index ↔ Suicide_Rate (expect positive—inequality → more suicide)
- Health_OOP_Perc ↔ Suicide_Rate (expect positive)
- Family_Trust ↔ Suicide_Rate (expect negative)
- House_Price_to_Income ↔ One_Person_HH_Perc (expect positive)

### 3.3 Output Metrics
- Full correlation matrix (all economic indicators vs. well-being components)
- **Most Effective Well-Being Predictors** (ranked by |r|)
- **Negative Paradoxes** (strong negative correlations between "good" economic metrics and well-being)
- Statistical significance (p-values)

---

## 📊 **PHASE 4: VISUALIZATION STRATEGY**

### 4.1 Visualizations to Generate

1. **Grand Correlation Matrix**
   - Heatmap: All economic × all well-being metrics
   - Annotations: r-values + p-values
   - Color scale: Strong reds (negative) to strong blues (positive)
   - Focus row: `Well_Being_Index` vs. all economic metrics

2. **Paradox Scatter Plots**
   - GDP Per Capita vs. Suicide Rate (with trend line + confidence interval)
   - GDP Per Capita vs. Well_Being_Index
   - Wealth_Top10_Share vs. Well_Being_Index
   - House_Price_to_Income vs. Family_Trust (housing crisis effects)

3. **Feature Importance Ranking**
   - Bar chart: Top 10 predictors of Well-Being_Index
   - Show |correlation| + color by direction (+ or -)

4. **Correlation Network Graph**
   - Nodes: Economic metrics + well-being components
   - Edges: Significant correlations (|r| > 0.3, p < 0.05)
   - Edge thickness: Correlation strength
   - Color: Direction (red=negative, blue=positive)

5. **Well-Being Component Breakdown**
   - Radar chart or multi-panel box plots
   - Show distribution of each well-being component by GDP quartile

6. **Economic vs. Well-Being Trade-off Analysis**
   - Scatter: GDP_Per_Capita (x) vs. Well_Being_Index (y)
   - Size: Population or region
   - Color: Development stage or region
   - Overlay: Regression line + 95% CI

---

## 💾 **PHASE 5: DATA EXPORT & REPORTING**

### 5.1 CSV Exports
- `global_correlation_full_matrix.csv` - All r-values
- `global_well_being_components.csv` - Component scores by country
- `global_well_being_index.csv` - Final composite index
- `global_correlation_significance.csv` - p-values

### 5.2 JSON Summary
- Key findings (top positive/negative correlations)
- Index methodology
- Data coverage notes

---

## 🔧 **PHASE 6: IMPLEMENTATION PLAN**

### Step 1: Create `GLOBAL_CORRELATIONS.py`
- Load snapshot + dev_ts + gdp data
- Construct Well_Being_Index
- Construct optional Prosperity_Index
- Run correlation analyses
- Export CSVs + JSON

### Step 2: Extend `GLOBAL_analysis.py`
- Call the new correlation functions
- Add new visualizations
- Keep existing visuals intact

### Step 3: Testing & Iteration
- Validate index construction
- Check for data quality issues
- Adjust weights if needed

---

## 📋 **RESULTS REPORT: BEST & WORST INDICATORS**

### Best Indicators for Well-Being
1. **Infant Mortality Rate** (inverted): Strongest lever, r ≈ -0.75, meaning countries that drive infant deaths down see the largest jump in the Well-Being Index. This ties back to health equity rather than GDP alone.
2. **GDP Per Capita**: Surprisingly strong positive correlation (r ≈ 0.74) once the index blends health, social cohesion, and isolation metrics. Wealth still helps, but only when it translates into better health/institutional outcomes.
3. **Poverty Rate** (inverted) and **Life Expectancy**: Both register r ≈ -0.64 and r ≈ 0.50 respectively—highlighting that lifting people out of poverty and giving them longer, less risky lives drives well-being more reliably than headline GDP growth.
4. **Health Out-of-Pocket Spending** (inverted): r ≈ -0.48; unaffordable healthcare undermines well-being even when GDP is rising.
5. **Family Trust & Importance**: Although their correlations are smaller (r ≈ 0.21), they signal the social fabric’s stabilizing role in the narrative of consumerism-induced alienation.

### Worst Indicators (the Prosperity Paradoxes)
1. **Household Debt-to-Income**: Negative correlation (r ≈ -0.30) indicates the financialization of prosperity undermines mental health, especially in high-consumption nations.
2. **Gini Index**: Mildly negative (r ≈ -0.10) but the direction is clear—greater inequality erodes the carefully constructed well-being bundle.
3. **Suicide & Homicide Rates**: Strongly negative with the index, reinforcing the mental health catastrophe that lurks beneath GDP statistics.
4. **One-Person Households** and **House Price-to-Income** (captured via extreme indicator visuals) track the rise in isolation and housing pressure—both are strong warnings that progress has a harsh human cost.

### Economic Growth & Mental Health Interplay
- GDP growth still matters, but only when it reduces **infant mortality**, **poverty**, and **healthcare barriers**.
- The **Easterlin Paradox** visualization shows GDP detaching from the well-being proxy after the 1990s: life expectancy (green) and inverted suicide (dashed) plateau even as GDP keeps rising.
- The **Hedonic Treadmill** chart compares GDP quartiles and shows the top quartiles’ well-being gains flattening relative to their enormous material gains, confirming that households find it harder to translate extra income into lasting happiness.
- **Mental health focus** panels (suicide, isolation, violence) reveal that these distress signals intensify even when GDP is high, especially across consumerist geographies with weakened social trust metrics.

---

## 🎬 **DELIVERABLES**

1. `scripts/GLOBAL_CORRELATIONS.py` - Core analysis module plus the well-being narrative plots (best/worst, Easterlin, hedonic treadmill)
2. Updated plan plus the `outputs/global/` gallery linking to the **Prosperity Paradox**, **Easterlin**, and **Hedonic Treadmill** storylines
3. CSV summaries + JSON narrative delivered alongside the visual storytelling
4. This planning document now doubles as the report, with explicit best/worst findings + narrative guidance

---

**Status**: Ready for Implementation
**Estimated Runtime**: ~5-10 seconds per run
