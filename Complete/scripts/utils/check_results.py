import pandas as pd

OUTPUT_CSV = 'PCA/output/global_classification.csv'
KEY_COUNTRIES = ['USA', 'GBR', 'DEU', 'SWE', 'ITA', 'ESP', 'IND', 'PAK', 'CHN', 'KOR', 'JPN', 'BGD', 'NGA', 'BRA', 'RUS', 'TUR', 'CAN', 'AUS']

def check_results():
    df = pd.read_csv(OUTPUT_CSV)
    print(f"Total Countries: {len(df)}")
    
    print("\n--- Key Country Classification ---")
    for iso in KEY_COUNTRIES:
        row = df[df['ISO3'] == iso]
        if not row.empty:
            print(f"{iso}: {row['Group'].values[0]} (Inst: {row['Institutional_Support_Index'].values[0]:.2f}, Soc: {row['Societal_Buffer_Index'].values[0]:.2f})")
        else:
            print(f"{iso}: Not found")

if __name__ == "__main__":
    check_results()
