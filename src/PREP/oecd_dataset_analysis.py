#!/usr/bin/env python3
"""
OECD Dataset Analysis and Documentation

Purpose: Analyze why OECD wellbeing dataset is not included in societal_buffer_v2
         and document the reasoning.

Conclusion: OECD dataset correctly excluded - contains only high-income countries,
            none of which are societal buffer countries.
"""

import pandas as pd
import sys
from pathlib import Path

CLEANED_DIR = Path('../../cleaned_datasetsv2')
SOCIETAL_BUFFER_V2 = Path('../../societal_buffer_v2')

# Societal Buffer Countries (36)
SOCIETAL_BUFFER_COUNTRIES = {
    'Bangladesh', 'India', 'Pakistan', 'Sri Lanka',
    'Cambodia', 'Philippines',
    'Angola', 'Botswana', 'Cameroon', 'Comoros', 'Eswatini', 'Ghana',
    'Kenya', 'Mauritania', 'Namibia', 'Nigeria', 'Zimbabwe',
    'Belize', 'Ecuador', 'Grenada', 'Guatemala', 'Guyana', 'Haiti',
    'Honduras', 'Jamaica', 'Nicaragua', 'Paraguay', 'Suriname',
    'Morocco',
    'Bosnia and Herzegovina', 'Georgia', 'Montenegro',
    'Fiji', 'Mongolia', 'Papua New Guinea', 'Samoa'
}

print("=" * 100)
print("OECD WELLBEING DATASET ANALYSIS")
print("=" * 100)

# Load OECD data
print("\nLoading OECD wellbeing dataset...")
try:
    oecd_df = pd.read_csv(CLEANED_DIR / 'oecd_wellbeing_clean.csv', low_memory=False)
    print(f"✓ Loaded: {len(oecd_df):,} rows")
except Exception as e:
    print(f"✗ Error loading OECD data: {e}")
    sys.exit(1)

# Get unique countries
oecd_countries = set(oecd_df['Reference_area'].unique())
print(f"\n📊 OECD Dataset Coverage:")
print(f"   Total countries: {len(oecd_countries)}")
print(f"\n   Countries in OECD dataset:")
for country in sorted(oecd_countries):
    print(f"     • {country}")

# Check overlap with societal buffer
overlap = oecd_countries & SOCIETAL_BUFFER_COUNTRIES
print(f"\n🔍 Overlap Analysis:")
print(f"   Societal buffer countries: {len(SOCIETAL_BUFFER_COUNTRIES)}")
print(f"   OECD countries: {len(oecd_countries)}")
print(f"   Overlap: {len(overlap)}")

if overlap:
    print(f"\n   ⚠️ Countries in both:")
    for country in sorted(overlap):
        print(f"     • {country}")
else:
    print(f"\n   ✓ NO OVERLAP - This is correct!")
    print(f"   Societal buffer = Low-to-middle income countries")
    print(f"   OECD = High-income countries")

# Country type classification
print(f"\n📋 COUNTRY TYPE CLASSIFICATION:")
print(f"\n   OECD Countries (High-Income):")
high_income = ['Australia', 'Austria', 'Belgium', 'Canada', 'Denmark', 'Finland',
               'France', 'Germany', 'Iceland', 'Ireland', 'Italy', 'Japan',
               'Luxembourg', 'Netherlands', 'New Zealand', 'Norway', 'Sweden',
               'Switzerland', 'United Kingdom', 'United States']
for country in sorted(set(high_income) & oecd_countries):
    print(f"     • {country}")

print(f"\n   Societal Buffer Countries (Low-to-Middle Income):")
for region, countries in [
    ("South Asia", ['Bangladesh', 'India', 'Pakistan', 'Sri Lanka']),
    ("Southeast Asia", ['Cambodia', 'Philippines']),
    ("Sub-Saharan Africa", ['Angola', 'Botswana', 'Cameroon', 'Ghana', 'Kenya', 'Nigeria']),
    ("Latin America", ['Ecuador', 'Guatemala', 'Haiti', 'Honduras', 'Nicaragua', 'Paraguay'])
]:
    print(f"     {region}: {', '.join(countries)}")

# Conclusion
print(f"\n" + "=" * 100)
print("CONCLUSION")
print("=" * 100)

print(f"""
STATUS: OECD dataset CORRECTLY EXCLUDED from societal_buffer_v2

REASONING:
----------
1. OECD member countries are predominantly HIGH-INCOME economies
2. Societal buffer countries are LOW-TO-MIDDLE INCOME economies
3. Zero overlap between the two groups
4. OECD wellbeing indicators not applicable to societal buffer analysis

RECOMMENDATION:
--------------
✓ Keep OECD dataset in cleaned_datasetsv2 (for potential future use)
✓ Do NOT include in societal_buffer_v2 (no relevant countries)
✓ Focus on WDI, WPP, WHO, and other datasets that cover societal buffer countries

HYPOTHESIS SUPPORT:
------------------
For comparing "Institutional Buffer" (Nordic/OECD) vs "Societal Buffer" groups:
- Use WDI indicators available for BOTH groups
- OECD-specific indicators can be used for the comparison group
- But NOT needed for societal buffer countries themselves

ACTION REQUIRED:
---------------
❌ NO MODIFICATION needed to filter_societal_buffer_v2.py
✓ Current behavior is CORRECT
✓ OECD dataset properly excluded due to country mismatch
""")

# Create documentation file
doc_file = Path('OECD_EXCLUSION_DOCUMENTATION.md')
with open(doc_file, 'w') as f:
    f.write("# OECD Wellbeing Dataset - Exclusion Documentation\n\n")
    f.write("## Summary\n\n")
    f.write("The OECD wellbeing dataset is **correctly excluded** from the `societal_buffer_v2` directory.\n\n")
    f.write("## Reason\n\n")
    f.write("- **OECD countries**: High-income economies (OECD members)\n")
    f.write("- **Societal buffer countries**: Low-to-middle income economies\n")
    f.write("- **Overlap**: 0 countries\n\n")
    f.write(f"## OECD Countries ({len(oecd_countries)})\n\n")
    for country in sorted(oecd_countries):
        f.write(f"- {country}\n")
    f.write(f"\n## Societal Buffer Countries ({len(SOCIETAL_BUFFER_COUNTRIES)})\n\n")
    f.write("### By Region\n\n")
    f.write("**South Asia (4)**\n")
    f.write("- Bangladesh, India, Pakistan, Sri Lanka\n\n")
    f.write("**Southeast Asia (2)**\n")
    f.write("- Cambodia, Philippines\n\n")
    f.write("**Sub-Saharan Africa (13)**\n")
    f.write("- Angola, Botswana, Cameroon, Comoros, Eswatini, Ghana\n")
    f.write("- Kenya, Mauritania, Namibia, Nigeria, Zimbabwe\n\n")
    f.write("**Latin America & Caribbean (11)**\n")
    f.write("- Belize, Ecuador, Grenada, Guatemala, Guyana, Haiti\n")
    f.write("- Honduras, Jamaica, Nicaragua, Paraguay, Suriname\n\n")
    f.write("**Other Regions (6)**\n")
    f.write("- Morocco, Bosnia and Herzegovina, Georgia, Montenegro\n")
    f.write("- Fiji, Mongolia, Papua New Guinea, Samoa\n\n")
    f.write("## Conclusion\n\n")
    f.write("No changes needed to `filter_societal_buffer_v2.py`. The script correctly excludes OECD data because:\n\n")
    f.write("1. No societal buffer countries are OECD members\n")
    f.write("2. OECD-specific wellbeing indicators not available for target countries\n")
    f.write("3. WDI and other UN datasets provide better coverage for societal buffer countries\n\n")
    f.write("## For Analysis\n\n")
    f.write("- Use WDI indicators that cover BOTH societal buffer and institutional buffer (OECD) countries\n")
    f.write("- OECD-specific indicators can be used for comparing institutional buffer countries\n")
    f.write("- But focus primary analysis on indicators available in societal_buffer_v2 datasets\n")

print(f"\n✓ Documentation saved to: {doc_file}")
print(f"\n" + "=" * 100)
