import pandas as pd

HH_PATH = 'data/raw/undesa_pd_2022_hh-size-composition.xlsx'

def check_hh():
    print("Checking Household Data...")
    try:
        # Load excel file, just to see sheets and columns
        xls = pd.ExcelFile(HH_PATH)
        print(f"Sheets: {xls.sheet_names}")
        
        df = pd.read_excel(HH_PATH, sheet_name='HH size and composition 2022', header=4, nrows=5)
        print("Columns:", list(df.columns))
        print(df.head())
        
    except Exception as e:
        print(f"Error checking HH data: {e}")

if __name__ == "__main__":
    check_hh()
