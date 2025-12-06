import pandas as pd

df = pd.read_csv('PCA/output/global_classification.csv')

print('Current Institutional Scores:')
print('=' * 50)
key = ['USA', 'GBR', 'CAN', 'AUS', 'DEU', 'SWE', 'JPN']
for iso in key:
    row = df[df['ISO3'] == iso]
    if not row.empty:
        score = row['Institutional_Support_Index'].values[0]
        print(f'{iso}: {score:.2f}')

print('\n' + '=' * 50)
print('Threshold Options:')
print('=' * 50)
print(f'Median (50th):      {df["Institutional_Support_Index"].median():.2f}')
print(f'60th percentile:    {df["Institutional_Support_Index"].quantile(0.60):.2f}')
print(f'65th percentile:    {df["Institutional_Support_Index"].quantile(0.65):.2f}')
print(f'70th percentile:    {df["Institutional_Support_Index"].quantile(0.70):.2f}')
print(f'75th percentile:    {df["Institutional_Support_Index"].quantile(0.75):.2f}')

print('\n' + '=' * 50)
print('Who would be below each threshold:')
print('=' * 50)
for percentile, name in [(0.60, '60th'), (0.65, '65th'), (0.70, '70th'), (0.75, '75th')]:
    threshold = df["Institutional_Support_Index"].quantile(percentile)
    below = []
    for iso in key:
        row = df[df['ISO3'] == iso]
        if not row.empty:
            score = row['Institutional_Support_Index'].values[0]
            if score < threshold:
                below.append(iso)
    print(f'{name} ({threshold:.2f}): {", ".join(below) if below else "None"}')
