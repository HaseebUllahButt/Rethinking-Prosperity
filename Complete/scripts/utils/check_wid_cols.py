import pandas as pd

df = pd.read_csv('PCA/no/Data_WID_top_10_wealth.csv', sep=';', skiprows=1)

print("Checking column names:")
for i, col in enumerate(list(df.columns)[2:10]):
    print(f"{i}: {col[:100]}")
