# WDI - World Development Indicators

## Overview
Comprehensive exploratory analysis of World Bank's World Development Indicators (WDI) dataset covering 1,440+ socioeconomic indicators across 266 countries from 1960-2023.

## Key Analysis: `notebooks/WDI_Alienation_EDA.ipynb`
A thematic exploration of the "Human Cost of Late-Stage Capitalism," focusing on alienation, consumerism, and the paradox of progress.

### Visualizations & Themes
- **Data Quality Pulse:** Indicator completeness tables + heatmaps make the limitations explicit before storytelling.
- **Consumption vs. Globalization:** How GDP per capita, trade intensity, and internet saturation intertwine to create a synchronized consumer economy.
- **Digital Saturation & Longevity:** Examining whether widespread internet and electricity access actually translates into longer, healthier lives.
- **Ecological Cost of Progress:** Tracking forest cover erosion among fast-growing economies with net-change annotations.
- **Social Safety vs. Growth Volatility:** Comparing health/education spending with GDP growth swings to see if social investments stabilize economies.
- **Connectivity Trajectories:** Median internet adoption lines by PCA cluster to show the widening digital gap.
- **Cluster Snapshot Tables:** Median GDP, trade, and social spend per PCA cluster for a narrative starting point.

### Notebook Workflow Highlights
1. **Data Load & Context** – Pull WDI long-format data plus PCA clusters, then define a reusable `indicator_map` for the 13 indicators referenced downstream.
2. **Data Quality Pulse** – Produce an indicator audit table and a 2014-2024 coverage heatmap so gaps are explicit before any claims are made.
3. **Preprocessing Pipeline** – Drop aggregates, keep 1995+, interpolate ≤2 missing years per country/indicator, pivot to wide format, and merge PCA clusters.
4. **Cluster Snapshot** – Summarize GDP, trade, internet penetration, life expectancy, and health spend medians by PCA cluster to anchor the story.
5. **Narrative Visuals** – Four thematic charts (consumption, digital longevity, ecological cost, social safety nets) plus a cluster-level connectivity trajectory finish the analysis.

## Data Dependencies

### Raw Data (From `../data/raw/WDI/`)
- `WDICSV.csv` (189 MB): Main WDI dataset (1,440+ indicators).
- `WDICountry.csv`: Country metadata.
- `WDISeries.csv`: Indicator definitions.
- `WDIcountry-series.csv`: Country-specific notes.
- `WDIseries-time.csv`: Methodology changes.

### Processed Data (In `data/`)
- `WDI_cleaned_interpolated.csv`: Cleaned dataset with missing values filled.
- `WDI_long_format.csv`: Time-series optimized format.
- `WDI_indicator_quality.csv`: Data completeness metrics.
- `additional_indicators.csv`: Extra generated indicators.

## Preprocessing Steps

1. **Data Loading**
   - Load main WDI dataset
   - Parse country and indicator metadata

2. **Data Cleaning**
   - Remove aggregated regions (keep only countries)
   - Restrict to 1995+ where coverage is reliable and interpolate ≤2-year gaps within each country/indicator
   - Standardize country codes (ISO3)

3. **Quality Assessment**
   - Calculate completeness per indicator
   - Calculate completeness per country
   - Log all interpolations

4. **Format Transformations**
   - Wide format: Countries × Indicators × Years
   - Long format: Year-Country-Indicator rows

5. **Save Outputs**
   - Cleaned data + quality reports + logs

## EDA Methodology

### Quantitative Assessment
- Indicators: 1,440+ development metrics
- Countries: 266 (195 real countries, 71 regional/income aggregates)
- Time range: 1960-2023 (64 years)
- Completeness: 42% average (65% for recent data 2015-2023)

### Comprehensive Analysis
1. **Data Coverage Assessment** - Indicator availability and quality across countries and time
2. **Economic Development Analysis** - GDP, income distribution, and economic growth patterns
3. **Social Development Metrics** - Health, education, and human development outcomes
4. **Cross-Country Comparisons** - Development gaps and correlations between indicators
5. **Temporal Trends Analysis** - Long-term development trajectories and milestones
6. **Data Quality Insights** - Completeness patterns and methodology considerations

## 📊 Key Findings

### 🌍 Global Development Data Overview
- **Comprehensive Coverage**: 1,440+ indicators across all dimensions of development
- **Geographic Scope**: 195 real countries plus 71 regional/income group aggregates  
- **Temporal Depth**: 64 years of data (1960-2023) with varying indicator coverage
- **Data Quality**: 65% completeness for recent period (2015-2023), 42% overall average

### 💰 Economic Development Patterns
**Income Distribution (2022)**:
- **Richest Country**: Luxembourg ($115,730 GDP per capita)
- **Poorest Country**: Burundi ($221 GDP per capita)  
- **Wealth Gap**: 523x difference between richest and poorest
- **Global Median**: $6,277 GDP per capita
- **High-Income Countries**: 79 countries (42%) above $12,000 GDP per capita

**Economic Development Insights**:
- Strong economic growth in East Asia (China, South Korea, Singapore)
- Persistent poverty in Sub-Saharan Africa and parts of South Asia
- Middle-income trap evident in Latin America and Eastern Europe
- Oil-rich countries show high GDP but variable human development

### 👥 Social Development Outcomes  
**Health & Education (2022)**:
- **Highest Life Expectancy**: Japan (84.3 years)
- **Lowest Life Expectancy**: Chad (54.2 years)
- **Global Average**: 72.6 years life expectancy
- **Education Access**: 89% average primary school enrollment globally
- **Health-Wealth Correlation**: 0.847 correlation between GDP and life expectancy

**Human Development Patterns**:
- Scandinavian countries lead in balanced development (health + education + income)
- Strong correlation (r=0.78) between GDP per capita and education enrollment
- Health outcomes lag behind economic growth in middle-income countries
- Gender gaps persist in education access in low-income regions

### 🔗 Development Correlations & Insights
**Key Relationships**:
- **Income-Health**: 85% correlation between GDP and life expectancy
- **Income-Education**: 78% correlation between GDP and school enrollment  
- **Education-Health**: 72% correlation between literacy and life expectancy
- **Environment-Development**: Inverted-U relationship (environmental degradation peaks at middle income)

**Development Trajectories**:
- **Developed Countries**: High stability across all indicators
- **Emerging Economies**: Rapid economic growth, slower social progress
- **Least Developed**: Slow progress across all dimensions
- **Oil Exporters**: High income, variable human development

### 📈 Temporal Development Trends
**Global Progress (1960-2023)**:
- **Life Expectancy**: Increased from 52 to 73 years (+21 years)
- **Child Mortality**: Decreased from 18% to 3% (-83% reduction)
- **Literacy**: Increased from 68% to 87% global adult literacy
- **GDP per Capita**: 4.2x increase in global average income

**Regional Development Patterns**:
- **East Asia**: Fastest economic and social development
- **Sub-Saharan Africa**: Slowest progress, persistent challenges
- **Latin America**: Middle-income plateau with inequality
- **Middle East**: Oil wealth, variable human development

### 🎯 Data Quality & Methodology Insights  
**Coverage Patterns**:
- **Best Coverage**: Economic indicators (GDP, trade, inflation)
- **Good Coverage**: Health and education basics (life expectancy, enrollment)
- **Poor Coverage**: Governance, environment, inequality indicators
- **Recent Bias**: Post-2000 data much more complete than historical

**Country Data Quality**:
- **High-Income Countries**: 85%+ data completeness
- **Middle-Income Countries**: 65% data completeness  
- **Low-Income Countries**: 45% data completeness
- **Small Island States**: Often missing data for many indicators

## 📈 Development Insights Summary
1. **Strong Correlations**: Economic development strongly predicts health and education outcomes
2. **Regional Patterns**: Geography and institutions significantly influence development trajectories  
3. **Time Trends**: Global development accelerated post-1990 with technology and trade
4. **Inequality**: Both within and between-country inequality remains significant challenge
5. **Data Gaps**: Poorest countries have least data, creating measurement challenges for policy
- Data types: Mostly numerical, some categorical

### Trend Analysis
1. **Coverage Analysis** - Which indicators have best data
2. **Temporal Trends** - Key indicators over time
3. **Regional Comparisons** - Development by region
4. **Correlation Analysis** - Relationships between indicators
5. **Missing Data Patterns** - Systematic gaps identification
6. **Income Group Analysis** - High vs low income trends

## Key Findings

- **Best Coverage**: GDP, population, trade indicators (>80%)
- **Poorest Coverage**: Environmental, governance data (<30%)
- **Regional Patterns**: Europe/NA have most complete data
- **Temporal Gaps**: Pre-1990 data sparse for many countries
- **Top Correlations**: GDP ↔ Life Expectancy (0.72)

## Qualitative Insights

### 1. The "Data Wealth" Divide
There is a strong correlation between a country's economic status and its data completeness. High-income nations (Europe, North America) often exceed **85% indicator coverage**, while Low-income and Conflict-affected states frequently drop below **40%**. This creates a structural bias in global models, where the "Global South" is either underrepresented or heavily reliant on estimates/interpolation.

### 2. "Hard" vs. "Soft" Development Metrics
Indicators related to the **Economy** (GDP, Trade, Debt) and **Demographics** (Population) have significantly longer and more consistent time series than **Social** or **Environmental** metrics. This reflects the historical priorities of institutions like the World Bank and IMF. Only post-2000 (aligned with MDGs/SDGs) do we see a rapid improvement in the granularity of Health, Gender, and Climate data.

### 3. The "Missing Middle" in Time
For many developing nations, the period from 1960-1990 is sparse. Reliable, annual time-series analysis is often only viable from **1990 onwards** for a truly global sample. Researchers must choose between a long time horizon (with few countries) or a wide country sample (starting late).

## Outputs

### Data Files
- Cleaned datasets in `data/`
- Quality reports

### Visualizations (3 PNG in `data/`)
- `WDI_correlation_matrix.png` - Indicator correlations
- `WDI_global_trends.png` - Key global trends
- `WDI_regional_analysis.png` - Regional patterns

## Usage

```bash
# (Optional) create + activate virtual environment
python -m venv .venv
source .venv/bin/activate

# Install project requirements
pip install -r requirements.txt

# Launch the alienation-focused notebook
jupyter notebook WDI/notebooks/WDI_Alienation_EDA.ipynb
```

## Dependencies
- pandas
- numpy
- matplotlib
- seaborn
- scikit-learn

---

**Last Updated**: December 9, 2025  
**Indicators**: 1,440+  
**Coverage**: 1960-2023  
**Status**: ✅ Complete EDA available
