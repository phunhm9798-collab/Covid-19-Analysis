import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

data = pd.read_csv("Covid.csv")

# Basic information on the dataset
print(data.head())
print(data.info())
print(data.count())
print(data.isnull().sum())

# Visualizing the null values in the dataset (Pretty cool)
plt.figure(figsize=(10, 6))
sns.heatmap(data.isnull())
plt.show()

# 1. Show the number of Confirmed cases, Deaths and Recovered cases in each region.
region_summary = data.groupby(
    'Region')[['Confirmed', 'Deaths', 'Recovered']].sum().reset_index()
region_sorted = data.groupby('Region')[['Confirmed']].sum(
).sort_values(by='Confirmed', ascending=False).reset_index()
print(region_summary)
print(region_sorted)

# 2.Remove all the records where Confirmed cases is less than 10.
cases = data[~(data.Confirmed < 10)]

# 3. In which region maximum number of Confirmed cases were reported?
max_confirmed_region = data.groupby(
    "Region").Confirmed.sum().sort_values(ascending=False).head(20)
print(max_confirmed_region)

# 4. In which region the minimum number of Deaths were recorded?
min_death_region = data.groupby(
    'Region').Deaths.sum().sort_values(ascending=True).head(50)
print(min_death_region)

# 5. How many Confirmed, Deaths and Recovered cases were reported from the US?
us_cases = data[data['Region'] == 'US']
print(us_cases)

# 6. Sort the entire data number of Confirmed cases in Ascending order.
sorted_data = data.sort_values(by='Confirmed', ascending=True).reset_index()
print(sorted_data)

# 7. Sort the entire data number of Deaths cases in Descending order.
sorted_death = data.sort_values(by='Deaths', ascending=False).reset_index()
print(sorted_death)
