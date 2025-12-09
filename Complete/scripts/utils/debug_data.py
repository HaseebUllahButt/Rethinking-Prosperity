import pandas as pd

WVS_PATH = 'data/raw/WVS.csv'
HH_PATH = 'data/raw/undesa_pd_2022_hh-size-composition.xlsx'
MERGED_PATH = 'PCA/output/merged_data.csv'

def debug():
    print("--- Debugging WVS ---")
    try:
        # Check D001 availability globally
        df_wvs = pd.read_csv(WVS_PATH, usecols=['D001'], low_memory=False)
        df_wvs['D001'] = pd.to_numeric(df_wvs['D001'], errors='coerce')
        valid_d001 = df_wvs[df_wvs['D001'] > 0]
        print(f"Total rows: {len(df_wvs)}")
        print(f"Valid D001 rows: {len(valid_d001)}")
    except Exception as e:
        print(f"Error WVS: {e}")

    print("\n--- Debugging HH ---")
    try:
        # Read with header=4
        df_hh = pd.read_excel(HH_PATH, sheet_name='HH size and composition 2022', header=4, nrows=10)
        print("HH ISO Codes:", df_hh['ISO Code'].head())
        print("HH ISO Code Type:", df_hh['ISO Code'].dtype)
    except Exception as e:
        print(f"Error HH: {e}")

if __name__ == "__main__":
    debug()
