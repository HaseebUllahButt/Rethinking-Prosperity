"""
Script to identify countries with "No Institutional Support & Societal Support"

This script analyzes cleaned datasets to find countries that fit the profile:
- Weak institutional support (low government effectiveness, weak welfare systems)
- High societal support (strong family/community structures)

Based on the regions.md framework and data-driven analysis.
"""

import pandas as pd
import numpy as np
from pathlib import Path

# Define cleaned datasets directory
CLEANED_DIR = Path("cleaned_datasets")

def load_datasets():
    """Load all cleaned datasets."""
    datasets = {}
    
    print("Loading cleaned datasets...\n")
    
    # Load each dataset
    dataset_files = {
        'maddison_gdp': 'maddison_gdp_clean.csv',
        'maddison_population': 'maddison_population_clean.csv',
        'oecd_wellbeing': 'oecd_wellbeing_clean.csv',
        'wdi_indicators': 'wdi_indicators_wide_clean.csv',
        'who_suicide': 'who_suicide_clean.csv',
        'wpp_demographics': 'wpp_demographics_clean.csv',
        'wup_urbanization': 'wup_urbanization_clean.csv'
    }
    
    for name, filename in dataset_files.items():
        filepath = CLEANED_DIR / filename
        if filepath.exists():
            datasets[name] = pd.read_csv(filepath)
            print(f"✓ Loaded {name}: {len(datasets[name])} rows")
        else:
            print(f"✗ Missing {name}")
    
    return datasets

def get_all_countries(datasets):
    """Get all unique countries across all datasets."""
    all_countries = set()
    
    for name, df in datasets.items():
        if 'Country' in df.columns:
            countries = df['Country'].unique()
            all_countries.update(countries)
            print(f"{name}: {len(countries)} unique countries")
    
    return sorted(all_countries)

def identify_candidate_countries(datasets):
    """
    Identify candidate countries based on available indicators.
    
    Revised Criteria for "No Institutional Support & Societal Support":
    1. Not in OECD well-being dataset (excludes high-income developed countries)
    2. Low-to-middle income (GDP per capita < $15,000) - developing/emerging economies
    3. NOT in the bottom 20% globally - excludes extreme poverty cases
    4. Lower urbanization (< 70%) - maintains traditional community structures
    5. Optional: High inequality OR low clean fuel access - weak state support indicators
    
    This identifies countries that have escaped extreme poverty but lack strong 
    institutional welfare systems, likely relying on family/community support.
    """
    print("\n" + "="*80)
    print("IDENTIFYING CANDIDATE COUNTRIES FROM DATA")
    print("="*80 + "\n")
    
    # Use the wide format WDI dataset
    wdi_file = 'wdi_indicators_wide_clean.csv'
    if wdi_file.replace('.csv', '').replace('wdi_indicators_wide_clean', 'wdi_indicators') not in datasets:
        print("Error: WDI indicators dataset required for analysis")
        return []
    
    # Load from file directly for simplicity
    wdi = pd.read_csv(CLEANED_DIR / 'wdi_indicators_wide_clean.csv')
    
    # Get countries NOT in OECD (excludes developed countries)
    oecd_countries = set()
    if 'oecd_wellbeing' in datasets:
        oecd_countries = set(datasets['oecd_wellbeing']['Country'].unique())
        print(f"Step 1: Excluding {len(oecd_countries)} OECD countries (developed nations)")
    
    # Get all countries with WDI data
    wdi_countries = set(wdi['Country'].unique())
    non_oecd_countries = wdi_countries - oecd_countries
    
    print(f"Step 2: {len(non_oecd_countries)} non-OECD countries with WDI data\n")
    
    print("Available indicators in WDI dataset:")
    for col in wdi.columns[4:]:  # Skip Country, Country_Code, Country_Group, Year
        print(f"  - {col}")
    print()
    
    # Filter out regional aggregates (they contain keywords like "income", "region", etc.)
    aggregate_keywords = ['income', 'dividend', 'IDA', 'IBRD', 'HIPC', 'classification', 
                         'situations', 'Africa', 'Asia', 'America', 'Europe', 'World', 
                         'Arab', 'Caribbean', 'Pacific island', 'Sub-Saharan', 'Latin',
                         'East Asia', 'South Asia', 'Middle East', 'North Africa',
                         'OECD members', 'Euro area', 'European Union', 'Small states',
                         'Fragile']
    
    individual_countries = []
    for country in non_oecd_countries:
        is_aggregate = any(keyword in country for keyword in aggregate_keywords)
        if not is_aggregate:
            individual_countries.append(country)
    
    print(f"Step 3: Filtered to {len(individual_countries)} individual countries (removed aggregates)\n")
    
    # Calculate global percentiles for thresholds
    all_country_data = wdi[wdi['Country'].isin(individual_countries)]
    recent_all = all_country_data.groupby('Country').tail(5)  # Last 5 years per country
    
    gdp_threshold_low = recent_all['GDP_per_capita'].quantile(0.20)  # Bottom 20%
    gdp_threshold_high = 15000  # Upper limit for developing/emerging
    
    print(f"GDP thresholds: ${gdp_threshold_low:.0f} (bottom 20%) to ${gdp_threshold_high:.0f} (upper limit)\n")
    
    # Analyze each individual non-OECD country
    country_analysis = []
    
    for country in sorted(individual_countries):
        country_data = wdi[wdi['Country'] == country]
        
        if len(country_data) == 0:
            continue
        
        # Get recent data (last 10 years with data)
        recent = country_data.nlargest(10, 'Year')
        
        analysis = {
            'country': country,
            'years_data': len(country_data),
            'recent_year': country_data['Year'].max()
        }
        
        # Calculate scores based on revised criteria
        score = 0
        criteria_met = []
        
        # REQUIRED CRITERION 1: Middle/low-middle income (not extreme poverty, not wealthy)
        gdp_pc = recent['GDP_per_capita'].mean()
        if pd.notna(gdp_pc):
            analysis['gdp_pc'] = gdp_pc
            if gdp_threshold_low < gdp_pc < gdp_threshold_high:
                score += 1
                criteria_met.append('income_range')
            else:
                # Skip countries outside income range
                continue
        else:
            # Skip countries without GDP data
            continue
        
        # REQUIRED CRITERION 2: Lower urbanization (maintains traditional structures)
        urban = recent['Urban_population_pct'].mean()
        if pd.notna(urban):
            analysis['urban'] = urban
            if urban < 70:
                score += 1
                criteria_met.append('low_urban')
            else:
                # Skip highly urbanized countries
                continue
        else:
            # Skip countries without urbanization data
            continue
        
        # OPTIONAL INDICATORS (any of these suggest weak institutional support)
        # High inequality
        gini = recent['GINI_index'].mean()
        if pd.notna(gini) and gini > 35:
            score += 0.5
            criteria_met.append('high_gini')
            analysis['gini'] = gini
        
        # Low clean fuel access (weak infrastructure/welfare)
        fuel = recent['Clean_fuel_access'].mean()
        if pd.notna(fuel) and fuel < 70:
            score += 0.5
            criteria_met.append('low_fuel')
            analysis['fuel'] = fuel
        
        # Low electricity access
        elec = recent['Electricity_access'].mean()
        if pd.notna(elec) and elec < 95:
            score += 0.5
            criteria_met.append('low_elec')
            analysis['elec'] = elec
        
        analysis['score'] = score
        analysis['criteria_met'] = criteria_met
        analysis['criteria_count'] = len(criteria_met)
        country_analysis.append(analysis)
    
    # Sort by score and years of data
    country_analysis.sort(key=lambda x: (x['score'], x['years_data']), reverse=True)
    
    print(f"Step 4: {len(country_analysis)} countries meet core criteria (income range + low urbanization)\n")
    print("="*80)
    print("TOP CANDIDATES (Ranked by fit to 'No Institutional Support & Societal Support')")
    print("="*80 + "\n")
    print(f"{'Rank':<6}{'Country':<25}{'Score':<10}{'Criteria':<15}{'GDP/capita':<12}{'Urban%':<10}{'Years'}")
    print("-" * 95)
    
    candidates = []
    for i, item in enumerate(country_analysis[:50], 1):  # Top 50
        gdp_str = f"${item['gdp_pc']:.0f}"
        urban_str = f"{item['urban']:.1f}%"
        criteria_str = ','.join(item['criteria_met'][:2])  # Show first 2
        print(f"{i:<6}{item['country']:<25}{item['score']:<10.1f}{criteria_str:<15}{gdp_str:<12}{urban_str:<10}{item['years_data']}")
        candidates.append(item['country'])
    
    print(f"\nSelected top 50 candidates for detailed analysis")
    print("\nCriteria codes: income_range (middle-income), low_urban (<70% urban),")
    print("                high_gini (inequality >35), low_fuel (<70% clean fuel),")
    print("                low_elec (<95% electricity)\n")
    
    return candidates

def check_candidate_availability(datasets, candidates):
    """Check which candidate countries are available in each dataset."""
    print("\n" + "="*80)
    print("CANDIDATE COUNTRY AVAILABILITY")
    print("="*80 + "\n")
    
    availability = {}
    
    for country in candidates:
        availability[country] = {}
        print(f"\n{country}:")
        print("-" * 40)
        
        for name, df in datasets.items():
            if 'Country' in df.columns:
                is_present = country in df['Country'].values
                availability[country][name] = is_present
                
                if is_present:
                    # Count data points and year range
                    country_data = df[df['Country'] == country]
                    if 'Year' in df.columns:
                        years = country_data['Year'].dropna()
                        if len(years) > 0:
                            year_range = f"{int(years.min())}-{int(years.max())}"
                            print(f"  ✓ {name}: {len(country_data)} rows, {year_range}")
                        else:
                            print(f"  ✓ {name}: {len(country_data)} rows, no year data")
                    else:
                        print(f"  ✓ {name}: {len(country_data)} rows")
                else:
                    print(f"  ✗ {name}: NOT FOUND")
    
    return availability

def analyze_institutional_indicators(datasets, candidates):
    """Analyze indicators that suggest weak institutional support."""
    print("\n" + "="*80)
    print("INSTITUTIONAL SUPPORT ANALYSIS (WDI Indicators)")
    print("="*80 + "\n")
    
    if 'wdi_indicators' not in datasets:
        print("WDI indicators dataset not available")
        return
    
    wdi = datasets['wdi_indicators']
    
    # Key indicators for institutional support
    institutional_indicators = [
        'Government_Expenditure_Education_GDP',
        'Government_Expenditure_Health_GDP',
        'Social_Protection_Coverage',
        'GINI_Index'
    ]
    
    print("Analyzing countries with available WDI data:\n")
    
    for country in candidates:
        if country not in wdi['Country'].values:
            continue
            
        country_data = wdi[wdi['Country'] == country]
        
        # Get most recent year with data
        if 'Year' in country_data.columns:
            recent_year = country_data['Year'].max()
            recent_data = country_data[country_data['Year'] == recent_year]
            
            print(f"{country} (Year: {int(recent_year)}):")
            
            for indicator in institutional_indicators:
                if indicator in recent_data.columns:
                    value = recent_data[indicator].values[0] if len(recent_data[indicator].values) > 0 else None
                    if pd.notna(value):
                        print(f"  - {indicator}: {value:.2f}")
                    else:
                        print(f"  - {indicator}: No data")
            print()

def generate_summary_report(availability, candidates):
    """Generate summary report of findings."""
    print("\n" + "="*80)
    print("SUMMARY REPORT")
    print("="*80 + "\n")
    
    # Count availability across datasets
    dataset_names = list(next(iter(availability.values())).keys())
    
    print("Countries ranked by data availability:\n")
    
    availability_scores = []
    for country in candidates:
        if country in availability:
            available_count = sum(1 for v in availability[country].values() if v)
            total_count = len(availability[country])
            percentage = (available_count / total_count * 100) if total_count > 0 else 0
            availability_scores.append((country, available_count, total_count, percentage))
    
    # Sort by availability
    availability_scores.sort(key=lambda x: x[1], reverse=True)
    
    for country, available, total, percentage in availability_scores:
        status = "✓ EXCELLENT" if percentage >= 85 else "~ GOOD" if percentage >= 60 else "✗ LIMITED"
        print(f"{status:12} {country:20} {available}/{total} datasets ({percentage:.0f}%)")
    
    # Recommend countries for filtering
    print("\n" + "="*80)
    print("RECOMMENDATIONS")
    print("="*80 + "\n")
    
    high_availability = [c for c, a, t, p in availability_scores if p >= 60]
    
    print("Countries recommended for 'Societal Buffer' filtering:")
    print("(Based on data availability ≥60% and conceptual fit)\n")
    
    for country in high_availability:
        print(f"  ✓ {country}")
    
    print(f"\nTotal recommended countries: {len(high_availability)}")

def main():
    """Main execution function."""
    print("="*80)
    print("SOCIETAL BUFFER COUNTRIES IDENTIFICATION")
    print("No Institutional Support & Societal Support")
    print("="*80 + "\n")
    
    # Load datasets
    datasets = load_datasets()
    
    if not datasets:
        print("\nError: No datasets loaded. Check cleaned_datasets directory.")
        return
    
    # Get all available countries
    print("\n" + "="*80)
    print("ALL AVAILABLE COUNTRIES")
    print("="*80 + "\n")
    all_countries = get_all_countries(datasets)
    print(f"\nTotal unique countries across all datasets: {len(all_countries)}")
    
    # Identify candidate countries from data
    candidate_countries = identify_candidate_countries(datasets)
    
    if not candidate_countries:
        print("\nError: No candidate countries identified. Check WDI data.")
        return
    
    # Check candidate availability across all datasets
    availability = check_candidate_availability(datasets, candidate_countries)
    
    # Analyze institutional indicators in detail
    analyze_institutional_indicators(datasets, candidate_countries)
    
    # Generate summary report
    generate_summary_report(availability, candidate_countries)
    
    print("\n" + "="*80)
    print("Analysis complete!")
    print("="*80)

if __name__ == "__main__":
    main()
