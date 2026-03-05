import pandas as pd
import requests

# FETCH
url = "https://raw.githubusercontent.com/codyogden/killedbygoogle/main/graveyard.json"
response = requests.get(url)
data = response.json()
df = pd.DataFrame(data)

# ----------------------------------
# CLEAN DATES
# Convert text dates into real dates
# so we can do math on them
# ----------------------------------
df['dateOpen'] = pd.to_datetime(df['dateOpen'], errors='coerce')
df['dateClose'] = pd.to_datetime(df['dateClose'], errors='coerce')

# Drop rows where dates are missing
df = df.dropna(subset=['dateOpen', 'dateClose'])

# ----------------------------------
# ENRICH — ADD NEW COLUMNS
# This is called "feature engineering"
# We're creating insights from raw data
# ----------------------------------

# How long did the product live?
df['lifespan_years'] = ((df['dateClose'] - df['dateOpen']).dt.days / 365).round(1)

# What year was it launched / killed?
df['year_launched'] = df['dateOpen'].dt.year
df['year_killed'] = df['dateClose'].dt.year

# Clean up the category column
df['category'] = df['type'].str.capitalize()

# ----------------------------------
# SELECT ONLY COLUMNS WE NEED
# ----------------------------------
df = df[['name', 'category', 'year_launched', 'year_killed', 
         'lifespan_years', 'dateOpen', 'dateClose', 'description']]

# ----------------------------------
# QUICK SUMMARY
# ----------------------------------
print(f" Total products: {len(df)}")
print(f"\n Categories:")
print(df['category'].value_counts())
print(f"\n Average lifespan: {df['lifespan_years'].mean():.1f} years")
print(f"\n Most kills in a single year:")
print(df['year_killed'].value_counts().head(5))

# ----------------------------------
# SAVE TO CSV
# ----------------------------------
df.to_csv('digital_graveyard_clean.csv', index=False)
print("\n Saved: digital_graveyard_clean.csv")