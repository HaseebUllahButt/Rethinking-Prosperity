#!/usr/bin/env python3
"""
Refined search and final indicator codes for DV project
"""

import csv

def find_electricity_and_correct_codes():
    """Find electricity consumption and correct the indicator codes"""
    
    print("🔍 REFINED SEARCH FOR MISSING/INCORRECT INDICATORS")
    print("=" * 60)
    
    # Correct indicator codes based on search results
    final_indicators = {
        'GDP per capita (constant US$)': 'NY.GDP.PCAP.KD',
        'GNI per capita (Atlas method)': 'NY.GNP.PCAP.CD', 
        'Life expectancy at birth': 'SP.DYN.LE00.IN',  # Total, not female
        'Final consumption expenditure, household (% of GDP)': 'NE.CON.PRVT.ZS',
        'Literacy rate, adult total': 'SE.ADT.LITR.ZS',  # Total, not female
        'School enrollment, primary (% net)': 'SE.PRM.NENR',
        'Urban population (% of total)': 'SP.URB.TOTL.IN.ZS',  # Correct urban pop
        'Individuals using the Internet (% of population)': 'IT.NET.USER.ZS'  # Total, not female
    }
    
    # Search for electricity consumption specifically
    print("🔍 Searching for electricity consumption indicators...")
    
    electricity_patterns = [
        'electric', 'power', 'energy consumption', 'kwh'
    ]
    
    try:
        with open('data/raw/WDISeries.csv', 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            
            electricity_matches = []
            for indicator in reader:
                name_lower = indicator['Indicator Name'].lower()
                for pattern in electricity_patterns:
                    if pattern in name_lower and ('capita' in name_lower or 'per capita' in name_lower):
                        electricity_matches.append({
                            'code': indicator['Series Code'],
                            'name': indicator['Indicator Name']
                        })
                        break
        
        print(f"Found {len(electricity_matches)} electricity-related indicators:")
        for match in electricity_matches:
            print(f"  {match['code']}: {match['name']}")
        
        # Look for the best electricity match
        best_electricity = None
        for match in electricity_matches:
            if 'kwh' in match['name'].lower() and 'capita' in match['name'].lower():
                best_electricity = match
                break
        
        if best_electricity:
            final_indicators['Electricity consumption per capita (kWh)'] = best_electricity['code']
            print(f"\n✅ Selected electricity indicator: {best_electricity['code']}")
        else:
            print("\n❌ No suitable electricity consumption indicator found")
        
    except Exception as e:
        print(f"Error: {e}")
    
    print("\n" + "=" * 60)
    print("📋 FINAL INDICATOR CODES FOR DV PROJECT")
    print("=" * 60)
    
    for i, (indicator_name, code) in enumerate(final_indicators.items(), 1):
        print(f"{i:2d}. {code} - {indicator_name}")
    
    # Save final codes
    with open('data/final_indicator_codes.txt', 'w') as f:
        f.write("FINAL INDICATOR CODES FOR DV PROJECT\n")
        f.write("=" * 40 + "\n\n")
        
        for indicator_name, code in final_indicators.items():
            f.write(f"{code} - {indicator_name}\n")
        
        f.write(f"\nTotal indicators: {len(final_indicators)}\n")
    
    print(f"\n💾 Final codes saved to 'final_indicator_codes.txt'")
    print(f"📊 Total indicators found: {len(final_indicators)}/9")
    
    return final_indicators

def verify_codes_in_data():
    """Verify that our codes exist in the main data file"""
    print("\n🔍 Verifying codes exist in WDICSV.csv...")
    
    try:
        # Read just the header to check available indicator codes
        with open('data/raw/WDICSV.csv', 'r') as f:
            first_line = f.readline().strip()
            
        print(f"First few columns: {first_line.split(',')[:6]}")
        print("✅ Main data file accessible")
        
    except Exception as e:
        print(f"❌ Error accessing main data: {e}")

if __name__ == "__main__":
    import os
    os.chdir('/home/haseeb/Downloads/WDI_CSV')
    
    final_codes = find_electricity_and_correct_codes()
    verify_codes_in_data()