#!/usr/bin/env python3
"""
Comprehensive Indicator Identification for Societal Buffer Analysis

This script identifies ALL indicators related to:
1. Economic Growth (GDP, income, wealth, economic activity)
2. Human Wellness (health, education, social, environmental, quality of life)

Purpose: Support hypothesis that GDP/economic growth is not a good indicator
         of human wellness in societal buffer countries.

Output: Categorized list of all indicators from all datasets
"""

import pandas as pd
import numpy as np
from pathlib import Path
import json
import warnings
warnings.filterwarnings('ignore')

DATA_DIR = Path('../../societal_buffer_v2')
CLEANED_DIR = Path('../../cleaned_datasetsv2')
OUTPUT_DIR = Path('.')
OUTPUT_DIR.mkdir(exist_ok=True)

print("=" * 100)
print("COMPREHENSIVE INDICATOR IDENTIFICATION")
print("Purpose: Supporting hypothesis - GDP/Economic Growth ≠ Human Wellness")
print("=" * 100)

# ============================================================================
# INDICATOR CATEGORIES
# ============================================================================

CATEGORIES = {
    'ECONOMIC_GROWTH': {
        'description': 'Indicators measuring economic output, growth, and activity',
        'keywords': [
            'gdp', 'gnp', 'gni', 'income', 'wealth', 'economic growth',
            'gross domestic', 'gross national', 'productivity', 'output',
            'economic activity', 'value added', 'economy', 'financial',
            'trade', 'export', 'import', 'investment', 'capital',
            'employment rate', 'labor force', 'wages', 'earnings',
            'consumption expenditure', 'savings', 'credit', 'debt',
            'inflation', 'deflator', 'price index', 'cpi',
            'industry', 'agriculture', 'services', 'manufacturing'
        ]
    },
    'HUMAN_WELLNESS': {
        'description': 'Indicators measuring human wellbeing, quality of life, and development',
        'subcategories': {
            'HEALTH': {
                'description': 'Health outcomes and healthcare access',
                'keywords': [
                    'life expectancy', 'mortality', 'death rate', 'infant mortality',
                    'maternal mortality', 'child mortality', 'health',
                    'disease', 'morbidity', 'disability', 'malnutrition',
                    'stunting', 'wasting', 'underweight', 'nutrition',
                    'immunization', 'vaccination', 'healthcare', 'hospital',
                    'physician', 'doctor', 'nurse', 'medical', 'clinic',
                    'epidemic', 'pandemic', 'hiv', 'aids', 'tuberculosis',
                    'malaria', 'cancer', 'diabetes', 'mental health',
                    'depression', 'anxiety', 'suicide', 'wellbeing', 'wellness'
                ]
            },
            'EDUCATION': {
                'description': 'Education access, quality, and outcomes',
                'keywords': [
                    'education', 'literacy', 'school', 'enrollment', 'attendance',
                    'primary education', 'secondary education', 'tertiary education',
                    'university', 'college', 'graduation', 'dropout',
                    'student', 'teacher', 'pupil', 'learning', 'knowledge',
                    'skills', 'training', 'vocational', 'quality of education'
                ]
            },
            'SOCIAL': {
                'description': 'Social connections, support, and cohesion',
                'keywords': [
                    'social support', 'social network', 'community', 'family',
                    'friends', 'relationships', 'social cohesion', 'trust',
                    'social capital', 'civic participation', 'volunteering',
                    'social inclusion', 'discrimination', 'inequality',
                    'poverty', 'vulnerable', 'marginalized', 'exclusion',
                    'homelessness', 'housing', 'shelter', 'slum'
                ]
            },
            'SAFETY': {
                'description': 'Safety, security, and violence',
                'keywords': [
                    'crime', 'violence', 'homicide', 'assault', 'robbery',
                    'theft', 'safety', 'security', 'conflict', 'war',
                    'peace', 'terrorism', 'victim', 'injury', 'accident'
                ]
            },
            'ENVIRONMENT': {
                'description': 'Environmental quality and sustainability',
                'keywords': [
                    'environment', 'pollution', 'air quality', 'water quality',
                    'sanitation', 'clean water', 'clean energy', 'renewable',
                    'emissions', 'co2', 'carbon', 'climate', 'temperature',
                    'forest', 'deforestation', 'biodiversity', 'ecosystem',
                    'waste', 'recycling', 'sustainable', 'green'
                ]
            },
            'LIVING_CONDITIONS': {
                'description': 'Housing, infrastructure, and living standards',
                'keywords': [
                    'housing', 'dwelling', 'rooms per person', 'overcrowding',
                    'electricity', 'cooking fuel', 'toilet', 'latrine',
                    'water supply', 'infrastructure', 'roads', 'transport',
                    'urban', 'rural', 'urbanization', 'migration',
                    'access to', 'availability', 'facilities'
                ]
            },
            'DEMOGRAPHICS': {
                'description': 'Population structure and characteristics',
                'keywords': [
                    'population', 'age', 'sex', 'gender', 'birth rate',
                    'fertility', 'dependency ratio', 'aging', 'elderly',
                    'youth', 'children', 'women', 'men', 'demographic',
                    'median age', 'population density', 'household size'
                ]
            },
            'SUBJECTIVE_WELLBEING': {
                'description': 'Life satisfaction and happiness',
                'keywords': [
                    'life satisfaction', 'happiness', 'wellbeing', 'quality of life',
                    'subjective', 'satisfaction', 'positive affect', 'negative affect',
                    'life evaluation', 'cantril', 'ladder', 'purpose', 'meaning'
                ]
            }
        }
    }
}

# ============================================================================
# HELPER FUNCTIONS
# ============================================================================

def matches_keywords(text, keywords):
    """Check if text matches any keyword"""
    if pd.isna(text):
        return False
    text_lower = str(text).lower()
    return any(keyword.lower() in text_lower for keyword in keywords)

def categorize_indicator(indicator_name, indicator_code=''):
    """Categorize an indicator based on keywords"""
    categories = []
    text = f"{indicator_name} {indicator_code}"
    
    # Check Economic Growth
    if matches_keywords(text, CATEGORIES['ECONOMIC_GROWTH']['keywords']):
        categories.append('ECONOMIC_GROWTH')
    
    # Check Human Wellness subcategories
    for subcat_name, subcat_info in CATEGORIES['HUMAN_WELLNESS']['subcategories'].items():
        if matches_keywords(text, subcat_info['keywords']):
            categories.append(f"WELLNESS_{subcat_name}")
    
    return categories if categories else ['UNCATEGORIZED']

# ============================================================================
# ANALYZE EACH DATASET
# ============================================================================

all_indicators = []

print("\n" + "=" * 100)
print("ANALYZING DATASETS")
print("=" * 100)

# ----------------------------------------------------------------------------
# 1. MADDISON GDP
# ----------------------------------------------------------------------------
print("\n" + "-" * 100)
print("📊 1. MADDISON GDP")
print("-" * 100)

try:
    df = pd.read_csv(DATA_DIR / 'maddison_gdp.csv')
    indicators = [
        {
            'dataset': 'Maddison GDP',
            'indicator_name': 'GDP per capita',
            'indicator_code': 'GDP_per_capita',
            'description': 'GDP per capita in 2011 PPP dollars',
            'unit': '2011 PPP dollars',
            'temporal_coverage': f"{df['Year'].min()}-{df['Year'].max()}",
            'countries_available': df['Entity'].nunique(),
            'data_points': len(df.dropna(subset=['GDP_per_capita']))
        }
    ]
    
    for ind in indicators:
        ind['categories'] = categorize_indicator(ind['indicator_name'], ind['indicator_code'])
        all_indicators.append(ind)
        print(f"  ✓ {ind['indicator_name']}")
        print(f"    Categories: {', '.join(ind['categories'])}")
        print(f"    Coverage: {ind['temporal_coverage']} | Countries: {ind['countries_available']} | Data points: {ind['data_points']:,}")
    
except Exception as e:
    print(f"  ✗ Error: {e}")

# ----------------------------------------------------------------------------
# 2. MADDISON POPULATION
# ----------------------------------------------------------------------------
print("\n" + "-" * 100)
print("📊 2. MADDISON POPULATION")
print("-" * 100)

try:
    df = pd.read_csv(DATA_DIR / 'maddison_population.csv')
    year_cols = [col for col in df.columns if col.isdigit()]
    
    indicators = [
        {
            'dataset': 'Maddison Population',
            'indicator_name': 'Total Population',
            'indicator_code': 'population',
            'description': 'Total population in thousands',
            'unit': 'thousands',
            'temporal_coverage': f"{min(year_cols)}-{max(year_cols)}" if year_cols else 'N/A',
            'countries_available': df['name'].nunique() if 'name' in df.columns else 0,
            'data_points': df[year_cols].notna().sum().sum() if year_cols else 0
        }
    ]
    
    for ind in indicators:
        ind['categories'] = categorize_indicator(ind['indicator_name'], ind['indicator_code'])
        all_indicators.append(ind)
        print(f"  ✓ {ind['indicator_name']}")
        print(f"    Categories: {', '.join(ind['categories'])}")
        print(f"    Coverage: {ind['temporal_coverage']} | Countries: {ind['countries_available']} | Data points: {ind['data_points']:,}")
    
except Exception as e:
    print(f"  ✗ Error: {e}")

# ----------------------------------------------------------------------------
# 3. WDI DATA (Main dataset with many indicators)
# ----------------------------------------------------------------------------
print("\n" + "-" * 100)
print("📊 3. WORLD DEVELOPMENT INDICATORS (WDI)")
print("-" * 100)

try:
    df = pd.read_csv(DATA_DIR / 'wdi_data.csv', low_memory=False)
    unique_indicators = df[['Indicator_Code', 'Indicator_Name']].drop_duplicates()
    
    print(f"  Total indicators: {len(unique_indicators)}")
    print(f"  Analyzing each indicator...")
    
    year_cols = [col for col in df.columns if col.isdigit()]
    
    for idx, row in unique_indicators.iterrows():
        ind_data = df[df['Indicator_Code'] == row['Indicator_Code']]
        
        indicator = {
            'dataset': 'WDI',
            'indicator_name': row['Indicator_Name'],
            'indicator_code': row['Indicator_Code'],
            'description': row['Indicator_Name'],
            'unit': 'varies',
            'temporal_coverage': f"{min(year_cols)}-{max(year_cols)}" if year_cols else 'N/A',
            'countries_available': ind_data['Country_Name'].nunique(),
            'data_points': ind_data[year_cols].notna().sum().sum() if year_cols else 0
        }
        
        indicator['categories'] = categorize_indicator(indicator['indicator_name'], indicator['indicator_code'])
        all_indicators.append(indicator)
    
    print(f"  ✓ Processed {len(unique_indicators)} indicators")
    
except Exception as e:
    print(f"  ✗ Error: {e}")

# ----------------------------------------------------------------------------
# 4. WHO SUICIDE RATE
# ----------------------------------------------------------------------------
print("\n" + "-" * 100)
print("📊 4. WHO SUICIDE RATE")
print("-" * 100)

try:
    df = pd.read_csv(DATA_DIR / 'who_suicide_rate.csv')
    
    indicators = [
        {
            'dataset': 'WHO Suicide',
            'indicator_name': 'Suicide mortality rate',
            'indicator_code': 'suicide_rate',
            'description': 'Age-standardized suicide rates per 100,000 population',
            'unit': 'per 100,000 population',
            'temporal_coverage': f"{df['Year'].min()}-{df['Year'].max()}",
            'countries_available': df['Entity'].nunique(),
            'data_points': len(df.dropna(subset=['Crude_suicide_rates_per_100_000_population']))
        }
    ]
    
    for ind in indicators:
        ind['categories'] = categorize_indicator(ind['indicator_name'], ind['indicator_code'])
        all_indicators.append(ind)
        print(f"  ✓ {ind['indicator_name']}")
        print(f"    Categories: {', '.join(ind['categories'])}")
        print(f"    Coverage: {ind['temporal_coverage']} | Countries: {ind['countries_available']} | Data points: {ind['data_points']:,}")
    
except Exception as e:
    print(f"  ✗ Error: {e}")

# ----------------------------------------------------------------------------
# 5. WPP DEMOGRAPHICS
# ----------------------------------------------------------------------------
print("\n" + "-" * 100)
print("📊 5. UN WORLD POPULATION PROSPECTS (WPP)")
print("-" * 100)

try:
    df = pd.read_csv(DATA_DIR / 'wpp_demographics.csv', low_memory=False)
    
    # Get all numeric columns (indicators)
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    indicator_cols = [col for col in numeric_cols if col not in ['ISO3_code', 'Year', 'Time']]
    
    print(f"  Found {len(indicator_cols)} demographic indicators")
    
    for col in indicator_cols:
        indicator = {
            'dataset': 'WPP Demographics',
            'indicator_name': col.replace('_', ' ').title(),
            'indicator_code': col,
            'description': f"Demographic indicator: {col}",
            'unit': 'varies',
            'temporal_coverage': f"{df['Time'].min()}-{df['Time'].max()}" if 'Time' in df.columns else 'N/A',
            'countries_available': df['Location'].nunique() if 'Location' in df.columns else 0,
            'data_points': df[col].notna().sum()
        }
        
        indicator['categories'] = categorize_indicator(indicator['indicator_name'], indicator['indicator_code'])
        all_indicators.append(indicator)
    
    print(f"  ✓ Processed {len(indicator_cols)} indicators")
    
except Exception as e:
    print(f"  ✗ Error: {e}")

# ----------------------------------------------------------------------------
# 6. WUP URBANIZATION
# ----------------------------------------------------------------------------
print("\n" + "-" * 100)
print("📊 6. UN WORLD URBANIZATION PROSPECTS (WUP)")
print("-" * 100)

try:
    df = pd.read_csv(DATA_DIR / 'wup_urbanization.csv', low_memory=False)
    
    # Get all numeric columns
    numeric_cols = df.select_dtypes(include=[np.number]).columns.tolist()
    indicator_cols = [col for col in numeric_cols if col not in ['ISO3_Code', 'Time', 'Year']]
    
    print(f"  Found {len(indicator_cols)} urbanization indicators")
    
    for col in indicator_cols:
        indicator = {
            'dataset': 'WUP Urbanization',
            'indicator_name': col.replace('_', ' ').title(),
            'indicator_code': col,
            'description': f"Urbanization indicator: {col}",
            'unit': 'varies',
            'temporal_coverage': f"{df['Time'].min()}-{df['Time'].max()}" if 'Time' in df.columns else 'N/A',
            'countries_available': df['Location'].nunique() if 'Location' in df.columns else 0,
            'data_points': df[col].notna().sum()
        }
        
        indicator['categories'] = categorize_indicator(indicator['indicator_name'], indicator['indicator_code'])
        all_indicators.append(indicator)
    
    print(f"  ✓ Processed {len(indicator_cols)} indicators")
    
except Exception as e:
    print(f"  ✗ Error: {e}")

# ----------------------------------------------------------------------------
# 7. OECD WELLBEING (from cleaned_datasetsv2)
# ----------------------------------------------------------------------------
print("\n" + "-" * 100)
print("📊 7. OECD WELLBEING")
print("-" * 100)
print("  ⚠️ NOTE: OECD data contains only high-income countries")
print("  ⚠️ NO societal buffer countries present in OECD dataset")
print("  ⚠️ Dataset NOT included in societal_buffer_v2 (correctly excluded)")

try:
    df = pd.read_csv(CLEANED_DIR / 'oecd_wellbeing_clean.csv', low_memory=False)
    
    # Get unique measures
    if 'Measure' in df.columns:
        unique_measures = df[['MEASURE', 'Measure']].drop_duplicates()
        
        print(f"  Found {len(unique_measures)} wellbeing measures")
        print(f"  Countries available: {df['Reference_area'].nunique()}")
        print(f"  Societal buffer countries: 0 (OECD = high-income only)")
        
        for idx, row in unique_measures.iterrows():
            indicator = {
                'dataset': 'OECD Wellbeing',
                'indicator_name': row['Measure'],
                'indicator_code': row['MEASURE'],
                'description': f"OECD Wellbeing: {row['Measure']}",
                'unit': 'varies',
                'temporal_coverage': 'varies',
                'countries_available': 0,  # 0 for societal buffer
                'data_points': 0,  # 0 for societal buffer
                'note': 'NOT AVAILABLE for societal buffer countries (OECD = high-income only)'
            }
            
            indicator['categories'] = categorize_indicator(indicator['indicator_name'], indicator['indicator_code'])
            all_indicators.append(indicator)
        
        print(f"  ✓ Catalogued {len(unique_measures)} indicators (for reference only)")
    
except Exception as e:
    print(f"  ✗ Error: {e}")

# ============================================================================
# SUMMARY AND CATEGORIZATION
# ============================================================================

print("\n" + "=" * 100)
print("SUMMARY: INDICATOR CATEGORIZATION")
print("=" * 100)

# Convert to DataFrame
indicators_df = pd.DataFrame(all_indicators)

# Count by category
category_counts = {}
for ind in all_indicators:
    for cat in ind['categories']:
        category_counts[cat] = category_counts.get(cat, 0) + 1

print(f"\nTotal indicators identified: {len(all_indicators)}")
print(f"Total datasets analyzed: 7")
print(f"\nIndicators by category:")
print("-" * 100)

# Economic Growth
econ_count = category_counts.get('ECONOMIC_GROWTH', 0)
print(f"\n📈 ECONOMIC GROWTH: {econ_count} indicators")
econ_indicators = [ind for ind in all_indicators if 'ECONOMIC_GROWTH' in ind['categories']]
for ind in econ_indicators[:10]:  # Show first 10
    print(f"  • {ind['indicator_name'][:80]} ({ind['dataset']})")
if len(econ_indicators) > 10:
    print(f"  ... and {len(econ_indicators) - 10} more")

# Wellness categories
print(f"\n🌟 HUMAN WELLNESS: {sum(v for k, v in category_counts.items() if 'WELLNESS' in k)} indicators")

for subcat_name, subcat_info in CATEGORIES['HUMAN_WELLNESS']['subcategories'].items():
    cat_key = f"WELLNESS_{subcat_name}"
    count = category_counts.get(cat_key, 0)
    print(f"\n  └─ {subcat_name}: {count} indicators")
    print(f"     {subcat_info['description']}")
    
    subcat_indicators = [ind for ind in all_indicators if cat_key in ind['categories']]
    for ind in subcat_indicators[:5]:  # Show first 5
        print(f"       • {ind['indicator_name'][:75]}")
    if len(subcat_indicators) > 5:
        print(f"       ... and {len(subcat_indicators) - 5} more")

# Uncategorized
uncat_count = category_counts.get('UNCATEGORIZED', 0)
if uncat_count > 0:
    print(f"\n❓ UNCATEGORIZED: {uncat_count} indicators")
    print("   (May need manual review for proper categorization)")

# ============================================================================
# EXPORT RESULTS
# ============================================================================

print("\n" + "=" * 100)
print("EXPORTING RESULTS")
print("=" * 100)

# Export to CSV
csv_file = OUTPUT_DIR / 'all_indicators_categorized.csv'
indicators_df.to_csv(csv_file, index=False)
print(f"\n✓ Full indicator list: {csv_file}")

# Export economic indicators only
econ_df = indicators_df[indicators_df['categories'].apply(lambda x: 'ECONOMIC_GROWTH' in x)]
econ_csv = OUTPUT_DIR / 'economic_growth_indicators.csv'
econ_df.to_csv(econ_csv, index=False)
print(f"✓ Economic growth indicators: {econ_csv}")
print(f"  Count: {len(econ_df)}")

# Export wellness indicators only
wellness_df = indicators_df[indicators_df['categories'].apply(lambda x: any('WELLNESS' in cat for cat in x))]
wellness_csv = OUTPUT_DIR / 'human_wellness_indicators.csv'
wellness_df.to_csv(wellness_csv, index=False)
print(f"✓ Human wellness indicators: {wellness_csv}")
print(f"  Count: {len(wellness_df)}")

# Export by wellness subcategory
for subcat_name in CATEGORIES['HUMAN_WELLNESS']['subcategories'].keys():
    cat_key = f"WELLNESS_{subcat_name}"
    subcat_df = indicators_df[indicators_df['categories'].apply(lambda x: cat_key in x)]
    if len(subcat_df) > 0:
        subcat_csv = OUTPUT_DIR / f'wellness_{subcat_name.lower()}_indicators.csv'
        subcat_df.to_csv(subcat_csv, index=False)
        print(f"✓ {subcat_name} indicators: {subcat_csv}")
        print(f"  Count: {len(subcat_df)}")

# Export summary statistics
summary = {
    'total_indicators': len(all_indicators),
    'datasets_analyzed': 7,
    'economic_growth_indicators': len(econ_df),
    'human_wellness_indicators': len(wellness_df),
    'category_breakdown': category_counts,
    'datasets': {
        'Maddison GDP': len([i for i in all_indicators if i['dataset'] == 'Maddison GDP']),
        'Maddison Population': len([i for i in all_indicators if i['dataset'] == 'Maddison Population']),
        'WDI': len([i for i in all_indicators if i['dataset'] == 'WDI']),
        'WHO Suicide': len([i for i in all_indicators if i['dataset'] == 'WHO Suicide']),
        'WPP Demographics': len([i for i in all_indicators if i['dataset'] == 'WPP Demographics']),
        'WUP Urbanization': len([i for i in all_indicators if i['dataset'] == 'WUP Urbanization']),
        'OECD Wellbeing': len([i for i in all_indicators if i['dataset'] == 'OECD Wellbeing'])
    }
}

summary_json = OUTPUT_DIR / 'indicators_summary.json'
with open(summary_json, 'w') as f:
    json.dump(summary, f, indent=2)
print(f"\n✓ Summary statistics: {summary_json}")

# ============================================================================
# FINAL REPORT
# ============================================================================

print("\n" + "=" * 100)
print("KEY FINDINGS FOR HYPOTHESIS SUPPORT")
print("=" * 100)

print(f"""
HYPOTHESIS: GDP per capita / Economic growth is NOT a good indicator of human wellness

EVIDENCE STRUCTURE:
------------------

1. ECONOMIC INDICATORS ({len(econ_df)} available):
   - We can measure economic growth comprehensively
   - Includes GDP, GNI, income, trade, investment, etc.
   
2. WELLNESS INDICATORS ({len(wellness_df)} available):
   - We can measure human wellness through multiple dimensions:
     • Health: {category_counts.get('WELLNESS_HEALTH', 0)} indicators
     • Education: {category_counts.get('WELLNESS_EDUCATION', 0)} indicators
     • Social: {category_counts.get('WELLNESS_SOCIAL', 0)} indicators
     • Safety: {category_counts.get('WELLNESS_SAFETY', 0)} indicators
     • Environment: {category_counts.get('WELLNESS_ENVIRONMENT', 0)} indicators
     • Living Conditions: {category_counts.get('WELLNESS_LIVING_CONDITIONS', 0)} indicators
     • Demographics: {category_counts.get('WELLNESS_DEMOGRAPHICS', 0)} indicators

3. ANALYSIS APPROACH:
   a) Compare economic growth trends vs wellness indicators
   b) Look for DECOUPLING: cases where economic growth ↑ but wellness ↓ (or stagnant)
   c) Look for ANOMALIES: countries with low GDP but high wellness scores
   d) Regional comparison within societal buffer group
   
4. VISUALIZATION STRATEGY:
   - Time series: Economic vs Wellness trends
   - Scatter plots: GDP vs various wellness indicators
   - Heatmaps: Correlation matrices
   - Divergence plots: Show where GDP and wellness diverge
   - Country profiles: Deep dives into specific cases

NOTE: OECD dataset excluded correctly - it only contains high-income countries.
      Societal buffer analysis focuses on low-to-middle income countries.
""")

print("\n" + "=" * 100)
print("✅ ANALYSIS COMPLETE")
print("=" * 100)
print(f"\nAll results saved to: {OUTPUT_DIR}")
print("\nNext steps:")
print("1. Review categorized indicators in CSV files")
print("2. Select key indicators for visualization")
print("3. Create comparison visualizations (GDP vs Wellness)")
print("4. Perform correlation analysis")
print("5. Identify decoupling cases to support hypothesis")
