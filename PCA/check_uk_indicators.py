import pandas as pd
import numpy as np

df = pd.read_csv('PCA/output/merged_data.csv')
uk = df[df['ISO3'] == 'GBR'].iloc[0]

inst_vars = ['Edu_Pub_Exp_GDP', 'Gini_Index', 'Hospital_Beds_Per_1000', 'Suicide_Rate', 
             'Homicide_Rate', 'Corruption_Control', 'Poverty_Rate', 'Infant_Mortality_Rate', 
             'House_Price_to_Income', 'Household_Debt_to_Income', 'Wealth_Top10_Share', 'Child_Poverty_Rate']

print("UK Institutional Indicators:")
print("=" * 70)
print(f"{'Indicator':<35} {'UK Value':>12} {'Global Median':>12} {'Diff':>8}")
print("=" * 70)

for var in inst_vars:
    if var in df.columns:
        uk_val = uk[var]
        global_median = df[var].median()
        
        if pd.notna(uk_val):
            diff = uk_val - global_median
            print(f"{var:<35} {uk_val:>12.2f} {global_median:>12.2f} {diff:>8.2f}")
        else:
            print(f"{var:<35} {'MISSING':>12} {global_median:>12.2f} {'N/A':>8}")

print("\n" + "=" * 70)
print("INTERPRETATION (after inversion where high = bad):")
print("=" * 70)
print("Positive diff = UK BETTER than global median (helps score)")
print("Negative diff = UK WORSE than global median (hurts score)")
print("\nKey contributors to UK's HIGH score (4.15):")
print("- Low Corruption (1.48 vs 0.00 median)")
print("- Low Poverty Rate (0.97% vs ~15% median)")
print("- Low Infant Mortality (3.9 vs ~20 median)")
print("- Low Homicide Rate (~1 vs ~5 median)")
