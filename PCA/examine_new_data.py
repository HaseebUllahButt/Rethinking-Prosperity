import pandas as pd
import numpy as np

# Check each file format
print("=" * 80)
print("1. House Affordability")
print("=" * 80)
df_house = pd.read_csv('PCA/no/house_affordability.csv')
print(f"Shape: {df_house.shape}")
print(f"Columns: {list(df_house.columns)}")
print(f"\nFirst few rows:")
print(df_house.head())

# Look for price-to-income indicator
if 'INDICATOR' in df_house.columns:
    print(f"\nUnique indicators: {df_house['INDICATOR'].unique()}")

print("\n" + "=" * 80)
print("2. Household Debt")
print("=" * 80)
df_debt = pd.read_csv('PCA/no/Debt_Household.csv')
print(f"Shape: {df_debt.shape}")
print(f"Columns: {list(df_debt.columns[:15])}")  # First 15 columns
print(f"\nFirst few rows:")
print(df_debt.head())

print("\n" + "=" * 80)
print("3. Wealth Inequality (Top 10%)")
print("=" * 80)
df_wealth = pd.read_csv('PCA/no/Data_WID_top_10_wealth.csv', sep=';')
print(f"Shape: {df_wealth.shape}")
print(f"Columns: {list(df_wealth.columns[:10])}")  # First 10 columns
print(f"\nFirst few rows:")
print(df_wealth.head())
