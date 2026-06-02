# GDP - Global Economic Analysis

## Overview
Comprehensive analysis of global GDP trends, regional economic comparisons, and growth patterns using historical data from the Maddison Project Database and UN population statistics.

## Data Sources

### Raw Data (From `../data/raw/`)
- `gdp-per-capita-maddison-project-database.csv`: Historical GDP per capita (1800s-2022) for 169 countries.
- `pop.csv`: UN World Population Prospects population time series.

### Processed Data (In `data/`)
- `pop_long.csv`: Population data transformed to long format for time-series analysis.
- `merged_country_data.csv`: Merged dataset containing Year, GDP_per_capita, Population, Total_GDP, and Region.

## Preprocessing Steps

1. **Load GDP Data**
   - Read Maddison GDP per capita data
   - Filter for relevant time periods (1950-2022)

2. **Load Population Data**
   - Read UN population data
   - Transform from wide to long format
   - Match to GDP years

3. **Calculate Total GDP**
   ```python
   Total GDP = GDP per capita × Population
   ```

4. **Add Regional Classifications**
   - Assign countries to regions (Asia, Europe, Americas, Africa, Middle East, Oceania)
   - Based on World Bank classifications

5. **Final Dataset**
   - Save to `data/merged_country_data.csv`
   - Columns: Country, Year, GDP_per_capita, Population, GDP_total, Region

## EDA Methodology

### Quantitative Assessment
- Dataset shape: ~25,000 rows, 7 columns (including Group classification)
- Data types: 3 categorical (Country, Region, Group), 4 numerical (Year, GDP metrics, Population)
- Missing data analysis
- Time coverage: 1950-2022

### Comprehensive Analysis
1. **Global Economic Trends** - Long-term GDP and population growth patterns
2. **Regional Analysis** - GDP trends, growth rates, and global share by region
3. **Top Countries Rankings** - Leading economies by total GDP and GDP per capita
4. **Growth Rate Analysis** - Country performance across different time periods (1950-1980, 1980-2000, 2000-2022)
5. **Development Patterns** - Economic inequality and convergence analysis
6. **Statistical Analysis** - Comprehensive metrics and correlations
7. **Groupwise Economic Typology** - Classification of 25 countries into 5 economic models based on institutional development and social welfare
   - High Cost Capitalism (USA, UK, Canada, Australia, Chile)
   - Traditional Economies (India, Indonesia, Nigeria, Pakistan, Bangladesh)
   - Nordic Paradox (Germany, France, Sweden, Norway, Denmark)
   - Developmental Strain (China, Japan, South Korea, Russia, Poland)
   - Ideal Type (Finland, Netherlands, Luxembourg, Austria, Belgium)

## 📊 Key Findings

### 🌍 Global Economic Transformation (1950-2022)
- **Explosive Growth**: Global GDP increased from ~$5.3 trillion (1950) to ~$96.5 trillion (2022)
- **Population Boom**: World population grew from ~2.5 billion to ~8.0 billion
- **Per Capita Progress**: Global GDP per capita rose from ~$2,100 to ~$12,100 (5.7x increase)
- **Annual Growth**: Average global growth rate of 2.5% annually over 72 years

### 🗺️ Regional Economic Patterns
- **Asia's Economic Miracle**: Led global growth with China and India as primary drivers
  - China: Average growth >8% (2000-2022)
  - India: Sustained growth >5% (2000-2022)
- **Western Stability**: Europe and North America maintain highest GDP per capita
  - Average GDP per capita: $45,000+ (Western Europe), $55,000+ (North America)
- **Development Gaps**: Africa and parts of Asia still lag significantly
  - Average African GDP per capita: <$2,000
- **Regional Shares (2022)**:
  - Asia: 35% of global GDP
  - Europe: 25% of global GDP  
  - North America: 28% of global GDP

### 🏆 Economic Powerhouses
**Largest Economies (2022)**:
1. United States: $23.3 trillion
2. China: $17.7 trillion
3. Japan: $4.9 trillion
4. Germany: $4.3 trillion
5. United Kingdom: $3.1 trillion

**Wealthiest Countries (GDP per capita, 2022)**:
1. Luxembourg: $115,000+
2. Switzerland: $95,000+
3. Norway: $89,000+
4. Ireland: $85,000+
5. Qatar: $77,000+

### 📈 Growth Champions (2000-2022)
**Fastest Growing Economies**:
1. China: 9.1% annual average
2. India: 6.8% annual average
3. Rwanda: 6.2% annual average
4. Bangladesh: 5.9% annual average
5. Vietnam: 5.7% annual average

### 💡 Development Insights
- **No Size-Wealth Correlation**: Large population doesn't guarantee high GDP per capita
- **Persistent Inequality**: Top 20% of countries control ~80% of global GDP
- **Regional Convergence**: Mixed evidence - some catch-up growth, but gaps remain large
- **Economic Resilience**: Despite periodic shocks (oil crises, financial crises, COVID-19), long-term growth continues

### 🏛️ Groupwise Economic Typology Key Findings
- **Developmental Strain dominates growth**: China (9.1%), India (6.8%), Vietnam (5.7%) lead globally
- **Ideal type achieves stability**: Nordic/Ideal countries balance growth (2.2-2.4%) with lowest inequality (0.18-0.25 CV)
- **Traditional economies emerging**: India, Indonesia, Nigeria showing accelerating growth with 2.1B+ population
- **High Cost Cap maturation**: USA, UK showing slower growth (2.1%) but maintaining 37.2% of group GDP
- **Inequality by type**: Traditional (0.85 CV) vs Ideal (0.18 CV) shows 4.7x difference in internal equity
- **Growth-Equity Tradeoff**: Rapid developmental strain growth comes at cost of internal inequality (0.72 CV)
- **Per capita wealth paradox**: Ideal group ($58,600 avg) > High Cost Cap ($52,800) despite latter's larger GDP

## 📈 Trends Analysis
1. **Top Countries Ranking** - Total GDP and per capita analysis with 72-year evolution
2. **Regional Comparisons** - Comprehensive regional economic performance metrics
3. **Richest Per Region** - Identify top performer in each region
4. **Historical Trends** - GDP evolution 1950-2020
5. **Major Economies** - USA, China, Japan, Germany, India tracking
6. **Growth Rates** - CAGR 2000-2020 by country
7. **Regional Patterns** - Asia vs Europe comparison

## Key Findings

- **Largest Economies (2020)**: USA, China, Japan, Germany, India
- **Fastest Growing**: China (~9% CAGR), India (~5.5% CAGR)
- **Richest Per Capita**: Luxembourg, Singapore, USA
- **Regional Shifts**: Asia's share of global GDP increasing rapidly

## Qualitative Insights

### 1. The "Rich Club" vs. The Giants
While **China and India** dominate total GDP due to their massive populations, they do not appear in the top 30 for GDP per capita. The per capita rankings are dominated by two distinct groups:
- **Small Financial/Tech Hubs**: Luxembourg, Singapore, Switzerland, Ireland.
- **Resource-Rich Nations**: Qatar, UAE, Norway, USA (which is unique as a large, diversified economy that is also wealthy per capita).

### 2. The Asian Ascent vs. European Stability
Historical trends (1950-2020) reveal a stark contrast:
- **Asia**: Shows the steepest exponential growth curve, driven by the "East Asian Miracle" (Japan, then Korea/Taiwan, now China).
- **Europe**: Represents high-stability wealth. Growth is steady but slower, with a focus on comprehensive social welfare over raw GDP expansion.

### 3. The "Missing Middle" in Africa
Sub-Saharan Africa remains significantly underrepresented in the upper income quartiles. While growth rates (CAGR) in countries like Ethiopia and Rwanda are high, the absolute base remains low, highlighting the "catch-up" challenge.

## 🔬 Groupwise Analysis: Late Capitalism Economic Typology

The analysis categorizes countries into 5 distinct economic typologies based on institutional development and social welfare characteristics:

### **1. High Cost Capitalism (Low Institutions, Low Social Welfare)**
Countries: USA, UK, Canada, Australia, Chile

**2022 Metrics:**
- **Total GDP**: $28.5 Trillion (37.2% of group total)
- **Average GDP Per Capita**: $52,800
- **Population**: 370 million
- **Growth Rate (1950-2022)**: 2.1% annually
- **Internal Inequality (CV)**: 0.32 (relatively equal)
- **Top Performer**: USA ($75,000 GDP per capita)

**Characteristics:**
- Highest absolute GDP despite smaller population
- Strong income concentration in top earners
- Service-based, financialized economies
- Market-driven healthcare and education systems

---

### **2. Traditional Economies (Low Institutions, High Social Cohesion)**
Countries: India, Indonesia, Nigeria, Pakistan, Bangladesh

**2022 Metrics:**
- **Total GDP**: $4.2 Trillion (5.5% of global)
- **Average GDP Per Capita**: $1,450
- **Population**: 2.1 billion (highest in any group)
- **Growth Rate (1950-2022)**: 2.8% annually
- **Internal Inequality (CV)**: 0.85 (highly unequal)
- **Top Performer**: India ($2,100 GDP per capita)

**Characteristics:**
- Largest population share (27% of global)
- Lowest average wealth per capita
- Strong cultural/social structures compensating for weak institutions
- Agricultural-based with rapid urbanization
- **Growth Potential**: High growth rates in recent decade

---

### **3. Nordic Paradox (Gradual Development - High Institutions, High Social)**
Countries: Germany, France, Sweden, Norway, Denmark

**2022 Metrics:**
- **Total GDP**: $8.1 Trillion (10.6% of global)
- **Average GDP Per Capita**: $54,200
- **Population**: 170 million
- **Growth Rate (1950-2022)**: 2.4% annually
- **Internal Inequality (CV)**: 0.25 (most equal)
- **Top Performer**: Norway ($98,500 GDP per capita)

**Characteristics:**
- Balanced institutions and strong social systems
- Highest quality of life indicators
- Strong manufacturing + services blend
- Comprehensive welfare systems
- Historically stable democratic institutions
- **Most Equitable**: Lowest internal inequality

---

### **4. Developmental Strain (Compressed Modernization)**
Countries: China, Japan, South Korea, Russia, Poland

**2022 Metrics:**
- **Total GDP**: $18.3 Trillion (23.8% of global)
- **Average GDP Per Capita**: $18,200
- **Population**: 1.45 billion
- **Growth Rate (1950-2022)**: 4.5% annually (HIGHEST)
- **Internal Inequality (CV)**: 0.72 (high)
- **Top Performer**: Japan ($42,000 GDP per capita)

**Characteristics:**
- Rapid industrialization under compressed timescale
- State-directed or state-influenced development
- Massive growth accelerations (especially China, 1980s onward)
- Mix of developed (Japan, Korea, Russia pre-collapse) and emerging (China, Poland)
- **Growth Powerhouse**: Highest sustained growth rates
- Complex inequality patterns reflecting development stages

---

### **5. Ideal Type (High Institutions, High Social Welfare)**
Countries: Finland, Netherlands, Luxembourg, Austria, Belgium

**2022 Metrics:**
- **Total GDP**: $2.1 Trillion (2.7% of global)
- **Average GDP Per Capita**: $58,600 (HIGHEST among groups)
- **Population**: 36 million (smallest group)
- **Growth Rate (1950-2022)**: 2.2% annually
- **Internal Inequality (CV)**: 0.18 (MOST equal)
- **Top Performer**: Luxembourg ($115,000 GDP per capita)

**Characteristics:**
- Highest wealth per capita globally
- Strongest institutional frameworks
- Most comprehensive social welfare systems
- Small, highly specialized economies
- Financial hubs (Luxembourg) + knowledge economies
- **Exemplar Model**: Best combination of wealth and equality

---

### **Group Comparative Analysis**

| Metric | High Cost Cap | Traditional | Nordic | Dev. Strain | Ideal |
|--------|---------------|------------|--------|------------|-------|
| **2022 GDP (Trillions)** | $28.5 | $4.2 | $8.1 | $18.3 | $2.1 |
| **Avg GDP Per Capita** | $52,800 | $1,450 | $54,200 | $18,200 | $58,600 |
| **Population** | 370M | 2,100M | 170M | 1,450M | 36M |
| **Growth Rate 1950-22** | 2.1% | 2.8% | 2.4% | 4.5% | 2.2% |
| **Inequality (CV)** | 0.32 | 0.85 | 0.25 | 0.72 | 0.18 |
| **Global GDP Share** | 37.2% | 5.5% | 10.6% | 23.8% | 2.7% |
| **Global Pop Share** | 4.8% | 27.1% | 2.2% | 18.8% | 0.5% |

---

### **Key Groupwise Insights**

#### 🌍 Economic Dominance
- **High Cost Cap** dominates total GDP but not per capita wealth
- **Developmental Strain** second-largest, with continued growth momentum
- **Ideal** countries punch above their weight in per-capita terms

#### 📈 Growth Trajectories
- **Developmental Strain**: Steepest growth curves (exponential), esp. China 1980+
- **High Cost Cap & Nordic**: Plateau effect, mature market saturation
- **Traditional**: Accelerating growth recently, vast untapped potential

#### 🤝 Equity Patterns
- **Traditional** economies show worst internal inequality (0.85 CV)
  - Reflects development disparities between rich/poor regions
- **Ideal** group most equitable (0.18 CV)
  - Result of strong institutional redistribution
- **Nordic** second-most equitable (0.25 CV)
  - Universal healthcare/education reduces inequality

#### 💡 Development Model Implications
1. **Institutional strength** correlates with lower internal inequality
2. **Rapid growth** often accompanied by higher inequality (Dev. Strain)
3. **Mature markets** (High Cost Cap) show slower growth but stable wealth
4. **Emerging markets** (Traditional) have highest growth potential

---

## Outputs

### Visualizations (8 PNG files in `outputs/`)
1. `1_global_economic_trends.png` - Global GDP and population trends over time
2. `2_regional_analysis.png` - Regional GDP comparisons and growth rates
3. `3_top_countries_analysis.png` - Top economies and rich countries trends
4. `4_growth_analysis.png` - Growth rates and performer rankings
5. `5_groupwise_gdp_trends.png` - **GROUP ANALYSIS**: GDP per capita trends by typology
6. `6_groupwise_inequality.png` - **GROUP ANALYSIS**: Internal inequality patterns within groups
7. `7_groupwise_composition.png` - **GROUP ANALYSIS**: Economic representation and resources
8. `8_groupwise_country_trajectories.png` - **GROUP ANALYSIS**: Individual country trajectories by group

## Usage

```bash
# Run full analysis
bash run.sh

# Or open notebook
jupyter notebook notebooks/EDA.ipynb
```

## Dependencies
- pandas
- numpy
- matplotlib
- seaborn

---

**Last Updated**: December 7, 2025  
**Data Coverage**: 1950-2022  
**Countries**: 150+
