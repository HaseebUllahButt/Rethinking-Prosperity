import pandas as pd
import numpy as np

# Manual data entry from user's paste
data = """
Australia	0.337	..	0.330	..	0.325	..	0.319	..	..	..
Austria	0.274	0.275	0.284	0.275	0.280	0.274	0.272	0.281	0.285	..
Belgium	..	..	..	..	0.258	0.262	0.248	0.256	0.250	..
Canada	0.312	0.318	0.307	0.310	0.304	0.300	0.280	0.292	0.300	0.306
Chile	..	0.454	..	0.460	..	..	0.496	..	0.448	..
Costa Rica	0.485	0.479	0.484	0.480	0.479	0.478	0.497	0.487	0.472	0.470
Czechia	0.257	0.258	0.253	0.249	0.249	0.248	0.255	0.255	0.249	..
Denmark	0.256	0.263	0.261	0.264	0.263	0.268	0.269	0.273	0.276	..
Estonia	0.346	0.330	0.314	0.309	0.305	0.305	0.305	0.321	0.321	..
Finland	0.257	0.260	0.259	0.266	0.269	0.273	0.265	0.273	0.274	0.269
France	..	..	..	..	..	..	0.278	0.298	0.297	..
Germany	0.289	0.293	0.294	0.289	0.289	0.296	0.303	0.313	..	..
Greece	0.339	0.340	0.333	0.319	0.306	0.312	0.320	0.312	0.316	..
Hungary	0.281	0.284	0.280	0.289	0.280	0.286	0.280	0.278	0.294	..
Iceland	0.246	0.257	0.264	0.250	..	..	..	..	..	..
Ireland	0.298	0.298	0.309	0.295	0.292	0.293	0.282	0.291	0.285	..
Israel	0.365	0.360	0.346	0.344	0.348	0.342	0.340	0.348	0.345	..
Italy	0.326	0.333	0.327	0.334	0.330	0.325	0.331	0.330	0.319	..
Japan	..	..	..	..	0.334	..	..	0.338	..	..
Korea	0.363	0.352	0.355	0.354	0.345	0.339	0.328	0.329	0.324	..
Latvia	0.349	0.346	0.346	0.355	0.351	0.344	0.355	0.343	0.340	0.340
Lithuania	0.380	0.372	0.378	0.374	0.361	0.357	0.357	0.366	0.360	..
Luxembourg	..	0.306	0.305	0.327	0.318	0.305	0.290	0.284	0.296	..
Mexico	0.459	..	0.459	..	0.418	..	0.420	..	0.400	..
Netherlands	0.305	0.305	0.292	0.298	0.295	0.312	0.295	0.295	0.292	0.291
New Zealand	0.341	0.325	0.333	0.335	0.330	0.326	0.318	0.303	0.326	..
Norway	0.257	0.272	0.262	0.262	0.262	0.261	0.263	0.285	0.262	..
Poland	0.297	0.291	0.285	0.275	0.281	0.268	0.265	0.261	0.270	..
Portugal	0.338	0.336	0.331	0.320	0.317	0.310	0.327	0.313	0.332	..
Slovak Republic	0.247	0.250	0.241	0.220	0.236	0.222	0.229	0.217	0.226	..
Slovenia	0.251	0.250	0.244	0.243	0.249	0.246	0.238	0.242	0.244	..
Spain	0.343	0.344	0.341	0.333	0.330	0.320	0.329	0.320	0.316	..
Sweden	0.272	0.276	0.280	0.282	0.273	0.277	0.276	0.286	0.290	0.289
Switzerland	0.297	0.296	0.302	0.299	0.311	0.316	0.320	0.313	0.317	..
Türkiye	0.398	0.404	..	0.409	0.397	0.415	0.403	0.433	0.427	..
United Kingdom	0.356	0.360	0.351	0.357	0.366	0.366	0.355	0.354	0.365	0.367
United States	0.394	0.390	0.391	0.390	0.393	0.395	0.377	0.375	0.396	0.394
Brazil	..	..	0.462	0.475	0.474	0.476	0.448	0.469	0.451	..
Bulgaria	0.369	0.377	0.402	0.395	0.408	0.402	0.396	0.383	0.374	..
Croatia	0.299	0.294	0.298	0.297	0.293	0.284	0.291	0.288	0.298	..
Romania	0.371	0.346	0.332	0.351	0.350	0.339	0.342	0.317	0.310	..
Russia	..	..	0.331	0.317	..	..	..	..	..	..
South Africa	..	0.626	..	0.618	..	..	..	..	..	..
"""

# Parse the data
lines = [l.strip() for l in data.strip().split('\n')]
years = [2014, 2015, 2016, 2017, 2018, 2019, 2020, 2021, 2022, 2023]

records = []
for line in lines:
    parts = line.split('\t')
    country = parts[0].strip()
    values = parts[1:]
    
    # Map country names to ISO3
    country_map = {
        'Australia': 'AUS', 'Austria': 'AUT', 'Belgium': 'BEL', 'Canada': 'CAN',
        'Chile': 'CHL', 'Costa Rica': 'CRI', 'Czechia': 'CZE', 'Denmark': 'DNK',
        'Estonia': 'EST', 'Finland': 'FIN', 'France': 'FRA', 'Germany': 'DEU',
        'Greece': 'GRC', 'Hungary': 'HUN', 'Iceland': 'ISL', 'Ireland': 'IRL',
        'Israel': 'ISR', 'Italy': 'ITA', 'Japan': 'JPN', 'Korea': 'KOR',
        'Latvia': 'LVA', 'Lithuania': 'LTU', 'Luxembourg': 'LUX', 'Mexico': 'MEX',
        'Netherlands': 'NLD', 'New Zealand': 'NZL', 'Norway': 'NOR', 'Poland': 'POL',
        'Portugal': 'PRT', 'Slovak Republic': 'SVK', 'Slovenia': 'SVN', 'Spain': 'ESP',
        'Sweden': 'SWE', 'Switzerland': 'CHE', 'Türkiye': 'TUR', 'Turkey': 'TUR',
        'United Kingdom': 'GBR', 'United States': 'USA', 'Brazil': 'BRA',
        'Bulgaria': 'BGR', 'Croatia': 'HRV', 'Romania': 'ROU', 'Russia': 'RUS',
        'South Africa': 'ZAF', 'India': 'IND', 'China': 'CHN'
    }
    
    iso3 = country_map.get(country, country[:3].upper())
    
    for i, val in enumerate(values):
        if val and val not in ['..', 'P0.340', 'P0.291', 'P0.394']:  # Skip missing
            clean_val = val.replace('P', '')  # Remove P prefix
            try:
                year = years[i]
                value = float(clean_val)
                records.append({'ISO3': iso3, 'Year': year, 'Working_Age_Gini': value})
            except:
                pass

df = pd.DataFrame(records)

# Apply exponential recency weighting: 2023=4x, 2022=2x, 2021/2020=1x
year_weights = {2023: 4, 2022: 2, 2021: 1, 2020: 1, 2019: 0.5, 2018: 0.5, 2017: 0.25, 2016: 0.25, 2015: 0.25, 2014: 0.25}
df['Weight'] = df['Year'].map(year_weights).fillna(0.25)

# Calculate weighted mean for each country
def weighted_mean(group):
    return np.average(group['Working_Age_Gini'], weights=group['Weight'])

result = df.groupby('ISO3').apply(
    lambda g: weighted_mean(g) if len(g) > 0 else np.nan
).reset_index(name='Working_Age_Gini')

print("Working-Age Gini (18-65 population, higher = more inequality):")
print("=" * 60)
key = ['USA', 'GBR', 'CAN', 'AUS', 'DEU', 'SWE', 'JPN', 'ITA', 'ESP']
sample = result[result['ISO3'].isin(key)].sort_values('Working_Age_Gini', ascending=False)
print(sample.to_string(index=False))

# Save
result.to_csv('PCA/output/working_age_gini.csv', index=False)
print(f"\nSaved to PCA/output/working_age_gini.csv ({len(result)} countries)")
