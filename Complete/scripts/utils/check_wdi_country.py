import pandas as pd

WDI_COUNTRY_PATH = 'data/raw/WDI/WDICountry.csv'

def check_country():
    try:
        df = pd.read_csv(WDI_COUNTRY_PATH)
        print("Columns:", df.columns)
        print(df.head())
    except Exception as e:
        print(f"Error: {e}")

if __name__ == "__main__":
    check_country()
