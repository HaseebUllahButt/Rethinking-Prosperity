import pandas as pd

INPUT_PATH = 'PCA/output/merged_data.csv'
KEY_COUNTRIES = ['USA', 'GBR', 'DEU', 'SWE', 'ITA', 'ESP', 'IND', 'PAK', 'CHN', 'KOR', 'JPN']
VARS = ['Health_OOP_Perc', 'Unemployment_Rate', 'Gini_Index', 'Hospital_Beds_Per_1000', 'Suicide_Rate']

def check_raw():
    df = pd.read_csv(INPUT_PATH)
    print(f"{'ISO3':<5} {'OOP':<10} {'Unemp':<10} {'Gini':<10} {'Beds':<10} {'Suicide':<10}")
    for iso in KEY_COUNTRIES:
        row = df[df['ISO3'] == iso]
        if not row.empty:
            print(f"{iso:<5} {row['Health_OOP_Perc'].values[0]:<10.2f} {row['Unemployment_Rate'].values[0]:<10.2f} {row['Gini_Index'].values[0]:<10.2f} {row['Hospital_Beds_Per_1000'].values[0]:<10.2f} {row['Suicide_Rate'].values[0]:<10.2f}")

if __name__ == "__main__":
    check_raw()
