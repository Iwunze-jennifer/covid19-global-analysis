import pandas as pd
import numpy as np
import matplotlib.pyplot as plt

# load the dataset
df = pd.read_csv('covid.csv')

# check if the above was sucessful(get the first three rows)
print(df.head(3))
print()

# get the last three rows
print(df.tail(3))

# to get the total rows and columns
print(df.shape)

# check for inconsistencies
print(df.isnull().values.any())

# cleaning/processing of dataset
# dropping nan valuesfrom our selected columns
df.dropna(subset=['dateRep', 'year', 'cases', 'deaths', 'countriesAndTerritories', 'popData2019', 'continentExp'], inplace=True
)

# rename the used columns
df.rename(columns={
    'dateRep': 'Date',
    'year': 'Year',
    'cases': 'Cases',
    'deaths': 'Deaths',
    'countriesAndTerritories': 'Countries',
    'popData2019': 'Population',
    'continentExp': 'Continent',

}, inplace=True)

# convert the date field to pandas date format
df['Date'] = pd.to_datetime(df['Date'], dayfirst=True)

# create a list of our columns
columns = ['Date','Year','Cases','Deaths','Countries','Population','Continent',]

# validate the above cleaning and processing
# display the first 3 rows of cleaned data
print(df[columns].head(3))
print()

# display the shape
print(df[columns].shape)
print()

# answering questions
# group/see cumulative confirmed cases and deaths by countries
df2 =  df[columns].groupby('Countries')[['Cases', 'Deaths']].sum().reset_index()
print(df2)
print()

# get specific country cases and deaths
country_data = df2[df2['Countries'] == 'Nigeria'][['Countries', 'Cases', 'Deaths']]
print(country_data)
print()

# group / see the cummulative cases and deaths by countries and date
df3 = df[columns].groupby(['Countries', 'Date'])[['Cases', 'Deaths']].sum().reset_index()
print(df3)
print()

# filter the above for a specific country and date
country_data_date = df3[(df3['Countries'] == 'Angola') & (df3['Date'] == '2020-12-13')][['Countries','Date', 'Cases', 'Deaths']]
print(country_data_date)
print()

# display cases that are larger than 100
df4 = df3[df3['Cases'] > 100]
print(df4)
print()

# get the continent and total cases and deaths
df5 = df[columns].groupby('Continent')[['Cases', 'Deaths']].sum().reset_index()
print(df5)
print()

# get how many countries are in the file
countries = df3['Countries'].unique()
print(len(countries))
print()


# data visualization using matplotlib

# see trend of the virus for each country with respect to date
for i in range(0, len(countries)):
    c = df3[df3['Countries'] == countries[i]].reset_index()
    plt.scatter(np.arange(0, len(c)), c['Cases'], color='blue', label='Confirmed')
    plt.scatter(np.arange(0, len(c)), c['Deaths'], color='red', label='Deaths')
    plt.title(countries[i])
    plt.xlabel('Days Since First Suspect')
    plt.ylabel('Number of Cases')
    plt.legend()
    plt.show()
