import pandas as pd
import sys
sys.path.append('Analysis/Global/scripts')
from data_utils import save_with_info

# Load the full WDI data
wdi = pd.read_csv('data/processed/WDI/WDI_cleaned_interpolated.csv')
series = pd.read_csv('data/raw/WDI/WDISeries.csv')
countries = pd.read_csv('Analysis/Global/data/country_list.csv')['ISO3'].tolist()

print("Creating Institutional & Societal Support Categories")
print("="*70)

# Define keywords for Institutional Support
institutional_keywords = [
    'Government', 'Public', 'State', 'Official',
    'Hospital', 'Health expenditure', 'Health system', 'UHC',
    'Public education', 'School', 'Education expenditure',
    'Social protection', 'Welfare', 'Pension', 'Unemployment benefit',
    'Infrastructure', 'Sanitation', 'Water supply',
    'Corruption control', 'Rule of law', 'Government effectiveness',
    'Labor regulation', 'Employment protection', 'Minimum wage'
]

# Define keywords for Societal Support  
societal_keywords = [
    'Family', 'Household', 'Marriage', 'Divorce',
    'Fertility', 'Birth', 'Children',
    'Community', 'Social capital', 'Trust', 'Cohesion',
    'Religion', 'Traditional', 'Cultural',
    'Informal', 'Extended family', 'Kinship',
    'Social network', 'Neighbor', 'Association'
]

# Get all indicators
all_indicators = wdi['Indicator_Code'].unique().tolist()

# Categorize indicators
institutional_indicators = []
societal_indicators = []

for indicator_code in all_indicators:
    ind_name = indicator_code
    if indicator_code in series['Series Code'].values:
        ind_name = series[series['Series Code'] == indicator_code]['Indicator Name'].iloc[0]
    
    if any(kw.lower() in ind_name.lower() for kw in institutional_keywords):
        institutional_indicators.append(indicator_code)
    
    if any(kw.lower() in ind_name.lower() for kw in societal_keywords):
        societal_indicators.append(indicator_code)

print(f"\nInstitutional Support: {len(institutional_indicators)} indicators")
print(f"Societal Support: {len(societal_indicators)} indicators")

# Create datasets
for category_name, indicators in [
    ('institutional', institutional_indicators),
    ('societal', societal_indicators)
]:
    category_data = wdi[wdi['Indicator_Code'].isin(indicators)].copy()
    category_data = category_data[category_data['Country_Code'].isin(countries)]
    
    year_cols = [str(y) for y in range(1960, 2025) if str(y) in category_data.columns]
    category_data['mean_value'] = category_data[year_cols].mean(axis=1, skipna=True)
    
    category_snapshot = category_data.pivot_table(
        index='Country_Code',
        columns='Indicator_Code',
        values='mean_value',
        aggfunc='first'
    ).reset_index()
    
    category_snapshot = category_snapshot.rename(columns={'Country_Code': 'ISO3'})
    
    save_with_info(
        category_snapshot,
        f'Analysis/Global/data/processed/category_{category_name}.csv',
        f'{category_name.title()} Support: {len(indicators)} indicators'
    )
    print(f"✓ {category_name.title()}: {category_snapshot.shape[0]} countries × {len(indicators)} indicators")

print("\n✓ Created Institutional & Societal Support categories")
