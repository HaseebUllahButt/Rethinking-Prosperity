# Comprehensive GDP Exploratory Data Analysis
## Maddison Project Database Analysis

### Overview
Complete exploratory data analysis of global GDP per capita using the Maddison Project Database (1-2022), focusing on regional comparisons, historical trends, growth rates, and major economy analysis.

### Data Source
- **Dataset**: Maddison Project GDP per capita database
- **Coverage**: 94 countries with complete data
- **Time Period**: 1-2022 (analyses focused on 1950-2020)
- **Regions**: Africa, Asia, Europe, Middle East, North America, Oceania, South America

### Generated Visualizations

#### 1. Top Countries by GDP Per Capita (2020)
**File**: `1_top_countries_gdp_percap.png`

**Top 5 Countries:**
1. **Qatar** (Middle East): $143,119
2. **Norway** (Europe): $83,543
3. **Singapore** (Asia): $71,965
4. **UAE** (Middle East): $70,188
5. **Kuwait** (Middle East): $66,366

**Key Insights:**
- Middle East dominates top spots due to oil wealth
- European countries (Norway, Switzerland, Ireland) show strong performance
- Asian representation: Singapore, South Korea, Japan in top 25
- Major developed economies: USA (#8), Germany (#15), Canada (#17)

#### 2. Regional GDP Per Capita Analysis (2020)
**File**: `2_regional_gdp_percap.png`

**Average GDP Per Capita by Region:**
- Oceania: $42,061
- Middle East: $39,692
- North America: $37,376
- Europe: $33,405
- Asia: $16,132
- South America: $12,111
- Africa: $5,976

**Key Insights:**
- Oceania leads (driven by Australia/NZ)
- Massive gap between developed regions (Oceania/ME/NA/Europe) and developing (Asia/SA/Africa)
- Africa significantly behind at $5,976 average
- Asia shows huge internal variation (Singapore $71k vs others much lower)

#### 3. Richest Country in Each Region (2020)
**File**: `3_richest_per_region.png`

| Region | Richest Country | GDP Per Capita |
|--------|----------------|----------------|
| Middle East | Qatar | $143,119 |
| Europe | Norway | $83,543 |
| Asia | Singapore | $71,965 |
| North America | United States | $54,379 |
| Oceania | Australia | $48,269 |
| South America | Chile | $20,206 |
| Africa | Algeria | $13,086 |

**Key Insights:**
- Qatar dominates globally (oil wealth)
- Resource-rich economies lead their regions (Norway oil, Algeria oil/gas)
- Singapore shows Asian development success despite no natural resources
- Massive gap: richest (Qatar $143k) vs poorest regional leader (Algeria $13k) = 11x difference

#### 4. Major Economies Historical Trends (1950-2020)
**File**: `4_major_economies_trends.png`

**Countries Analyzed**: USA, China, Japan, Germany, UK, India, France, Italy, Brazil, Canada, South Korea, Russia

**Key Insights:**
- **USA**: Consistent leader, steady growth from ~$17k (1950) to $54k (2020)
- **China**: Explosive growth post-1990, "hockey stick" pattern
- **Japan**: Rapid rise 1950-1990, plateau since
- **South Korea**: Similar pattern to Japan but later (1960-2000 boom)
- **European economies** (DEU, GBR, FRA, ITA): Parallel steady growth
- **India, Brazil**: Slower growth, still catching up
- **Russia**: Volatile due to Soviet collapse (1991)

#### 5. Growth Rates (2000-2020)
**File**: `5_growth_rates_2000_2020.png`

**Top 5 Fastest Growing (CAGR):**
1. **Mongolia**: 7.7% annual growth (+342% total)
2. **Turkmenistan**: 7.1% (+297%)
3. **Azerbaijan**: 7.0% (+284%)
4. **Afghanistan**: 7.0% (+284%)
5. **China**: 6.7% (+264%)

**Key Insights:**
- Developing/emerging economies dominate growth rankings
- Resource-rich countries (oil/gas in Central Asia) show high growth
- China maintains remarkable 6.7% annual growth despite large existing economy
- Established developed economies not in top 20 (slower, stable growth)

#### 6. Regional Trends Over Time (1950-2020)
**File**: `6_regional_trends.png`

**Trajectory Patterns:**
- **Oceania & North America**: Consistently highest, parallel growth
- **Europe**: Strong growth 1950-2000, gradual rise
- **Middle East**: Volatile due to oil price fluctuations
- **Asia**: Accelerating growth since 1980 (China effect)
- **South America**: Slow, steady growth, stagnant since 2000
- **Africa**: Minimal growth, persistent poverty trap

**Key Insights:**
- Convergence NOT happening - rich regions pulling further ahead
- Asian miracle visible post-1980
- African stagnation despite global growth
- Middle East volatility = oil curse

#### 7. Asia vs Europe Major Economies (1980-2020)
**File**: `7_asia_vs_europe.png`

**Asia (CHN, JPN, IND, KOR, IDN):**
- Japan started highest in 1980 (~$25k), now ~$37k
- South Korea: dramatic rise from ~$7k to $38k
- China: explosive growth from ~$1k to $10k
- India & Indonesia: slow growth, still under $10k

**Europe (DEU, GBR, FRA, ITA, ESP):**
- All converged to $30-45k range
- Germany leads consistently
- Parallel growth patterns (EU integration)
- 2008 financial crisis visible dip

**Key Insights:**
- Asian divergence: Japan/Korea converged to EU levels, China catching up, India/Indonesia still far behind
- European convergence: similar welfare systems, single market
- Asian growth RATES higher but from lower base
- Japan shows stagnation post-1990 ("Lost Decades")

### Summary Statistics

**Global Landscape (2020):**
- **Highest GDP per capita**: Qatar ($143k)
- **Lowest** (of analyzed countries): Various African nations (<$2k)
- **Global inequality**: Top country 70x+ richer than poorest
- **Regional inequality**: Middle East $40k avg, Africa $6k avg (7x gap)

**Growth Champions (2000-2020):**
- China maintained 6.7% growth despite size
- Central Asian economies (oil boom)
- African countries despite growth still far behind

**Stagnation Cases:**
- Japan (post-1990)
- Some European economies (Italy, Spain slow since 2008)
- Venezuela (political crisis)

### Methodology

**Data Processing:**
- Used Maddison Project GDP per capita (constant 2011 international $)
- Filtered to countries with ISO3 codes
- Regional classification based on geographic/economic groupings
- Excluded aggregate entities (continents, income groups)

**Time Periods:**
- Long-term trends: 1950-2020 (70 years)
- Growth analysis: 2000-2020 (20 years)
- Latest snapshot: 2020 data

**Calculations:**
- Growth rates: CAGR formula for annualized growth
- Regional averages: Mean and median GDP per capita
- Trends: Time series analysis

### Files Generated

All visualizations saved in: `Completed/GdpPop/eda_outputs/`

1.  `1_top_countries_gdp_percap.png` - Top 30 ranking
2. `2_regional_gdp_percap.png` - Regional comparison (avg/median)
3. `3_richest_per_region.png` - Regional leaders
4. `4_major_economies_trends.png` - Major economies 1950-2020
5. `5_growth_rates_2000_2020.png` - Top 20 growth rates
6. `6_regional_trends.png` - Regional trajectories 1950-2020
7. `7_asia_vs_europe.png` - Asia vs Europe comparison

### Scripts

- **Part 1**: `gdp_eda.py` - Rankings and regional analysis
- **Part 2**: `gdp_eda_part2.py` - Trends, growth, comparisons

### Key Takeaways

1. **Persistent Inequality**: Rich regions/countries pulling further ahead
2. **Asian Miracle**: China/Korea dramatic catch-up, but India/Indonesia lagging
3. **Resource Curse**: Oil-rich countries (Qatar, Kuwait) wealthiest but volatile
4. **African Trap**: Minimal growth despite global prosperity
5. **European Convergence**: EU integration led to similar outcomes
6. **Japanese Stagnation**: Warning sign for mature economies
7. **Growth vs Level**: High growth doesn't mean high level (starting point matters)

---

**Generated**: December 2025  
**Tool**: Python (pandas, matplotlib, seaborn)  
**Data**: Maddison Project Database
