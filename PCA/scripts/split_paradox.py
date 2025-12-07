from pathlib import Path

import pandas as pd
import numpy as np

SCRIPT_DIR = Path(__file__).resolve().parent
PCA_DIR = SCRIPT_DIR.parent
DATA_DIR = PCA_DIR / 'data'
OUTPUT_DIR = PCA_DIR / 'outputs'
CLASSIFICATIONS_DIR = OUTPUT_DIR / 'classifications'

CLASSIFICATIONS_DIR.mkdir(parents=True, exist_ok=True)
DATA_DIR.mkdir(parents=True, exist_ok=True)

CLASSIFICATION_INPUT = CLASSIFICATIONS_DIR / 'global_classification.csv'
STRAIN_PATH = DATA_DIR / 'developmental_strain.csv'
REFINED_PATH = CLASSIFICATIONS_DIR / 'global_classification_refined.csv'
REFINED_COUNTRY_PATH = CLASSIFICATIONS_DIR / 'country_classification_refined.csv'
DATA_REFINED_PATH = DATA_DIR / 'global_classification_refined.csv'
DATA_COUNTRY_PATH = DATA_DIR / 'country_classification_refined.csv'


def _assert_file(path: Path, label: str) -> None:
    if not path.exists():
        raise FileNotFoundError(
            f"Expected {label} at {path} – run the upstream PCA steps first"
        )

print("Splitting Paradox category using Developmental Strain Index...")

# Load current classifications
_assert_file(CLASSIFICATION_INPUT, 'PCA classification output')
df = pd.read_csv(CLASSIFICATION_INPUT)

# Load strain indicators
_assert_file(STRAIN_PATH, 'developmental strain dataset')
strain = pd.read_csv(STRAIN_PATH)

# Merge
df = df.merge(strain, on='ISO3', how='left')

# Calculate Developmental Strain Index
print("\nCalculating Strain Index for Paradox countries...")

# Only for Paradox countries
paradox_mask = df['Group'] == 'Paradox (High Inst, Low Soc)'
paradox_df = df[paradox_mask].copy()

# Standardize within Paradox group
has_fert = paradox_df['Fertility_Rate'].notna()
has_hours = paradox_df['Work_Hours_Annual'].notna()
has_suicide = paradox_df['Suicide_Rate'].notna()

# Calculate z-scores
if has_fert.sum() > 1:
    fert_mean = paradox_df.loc[has_fert, 'Fertility_Rate'].mean()
    fert_std = paradox_df.loc[has_fert, 'Fertility_Rate'].std()
    paradox_df.loc[has_fert, 'Fert_Z'] = -(paradox_df.loc[has_fert, 'Fertility_Rate'] - fert_mean) / fert_std  # Inverted
else:
    paradox_df['Fert_Z'] = 0

if has_hours.sum() > 1:
    hours_mean = paradox_df.loc[has_hours, 'Work_Hours_Annual'].mean()
    hours_std = paradox_df.loc[has_hours, 'Work_Hours_Annual'].std()
    paradox_df.loc[has_hours, 'Hours_Z'] = (paradox_df.loc[has_hours, 'Work_Hours_Annual'] - hours_mean) / hours_std
else:
    paradox_df['Hours_Z'] = 0

if has_suicide.sum() > 1:
    suicide_mean = paradox_df.loc[has_suicide, 'Suicide_Rate'].mean()
    suicide_std = paradox_df.loc[has_suicide, 'Suicide_Rate'].std()
    paradox_df.loc[has_suicide, 'Suicide_Z'] = (paradox_df.loc[has_suicide, 'Suicide_Rate'] - suicide_mean) / suicide_std
else:
    paradox_df['Suicide_Z'] = 0

# Composite: 50% fertility, 30% suicide, 20% hours
paradox_df['Strain_Index'] = (
    0.50 * paradox_df['Fert_Z'].fillna(0) + 
    0.30 * paradox_df['Suicide_Z'].fillna(0) +
    0.20 * paradox_df['Hours_Z'].fillna(0)
)

# Split at median strain
median_strain = paradox_df['Strain_Index'].median()
print(f"\nMedian Strain Index: {median_strain:.2f}")

# Classify
paradox_df['New_Group'] = 'Nordic Paradox (Gradual Development)'
paradox_df.loc[paradox_df['Strain_Index'] > median_strain, 'New_Group'] = 'Developmental Strain (Compressed Modernization)'

# Show results
print("\n" + "=" * 90)
print("PARADOX CATEGORY SPLIT:")
print("=" * 90)

result = paradox_df[['ISO3', 'Fertility_Rate', 'Suicide_Rate', 'Work_Hours_Annual', 'Strain_Index', 'New_Group']].sort_values('Strain_Index', ascending=False)
print(result.to_string(index=False))

# Update main dataframe
df.loc[paradox_mask, 'Group'] = paradox_df['New_Group'].values

# Save updated classifications
df.to_csv(REFINED_PATH, index=False)
df[['ISO3', 'Group']].to_csv(REFINED_COUNTRY_PATH, index=False)

# Maintain copies inside the PCA data directory for downstream notebooks
df.to_csv(DATA_REFINED_PATH, index=False)
df[['ISO3', 'Group']].to_csv(DATA_COUNTRY_PATH, index=False)

print("\n" + "=" * 90)
print("FINAL CLASSIFICATION SUMMARY:")
print("=" * 90)
print(df['Group'].value_counts())

print("\n✅ Saved to:")
print(f"- {REFINED_PATH.relative_to(PCA_DIR.parent)}")
print(f"- {REFINED_COUNTRY_PATH.relative_to(PCA_DIR.parent)}")
