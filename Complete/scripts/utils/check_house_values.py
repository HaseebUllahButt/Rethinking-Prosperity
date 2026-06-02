import pandas as pd

# Load the additional indicators
df_add = pd.read_csv('PCA/output/additional_indicators.csv')

print("House Price to Income Ratio (Index, 100 = baseline):")
print("Higher = More unaffordable housing")
print("=" * 60)

# Show key countries sorted
key = ['USA', 'GBR', 'CAN', 'AUS', 'DEU', 'SWE', 'IND', 'CHN', 'JPN', 'ITA', 'ESP', 'NOR']
sample = df_add[df_add['ISO3'].isin(key)][['ISO3', 'House_Price_to_Income']].dropna()
print(sample.sort_values('House_Price_to_Income', ascending=False).to_string(index=False))

print("\n" + "=" * 60)
print("Analysis:")
print("=" * 60)
print("CAN (113), DEU (108), GBR (105), USA (106) - High housing costs")
print("SWE (98.5) - Most affordable among developed")
print("\nThis will penalize Canada heavily, others moderately")
