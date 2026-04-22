"""
PROJECT: European Airbnb Property Pattern Analysis
GOAL: Exploratory Data Analysis (EDA) of pricing, room types, and distance metrics across 10 major cities.
"""

import pandas as pd
import seaborn as sns
import matplotlib.pyplot as plt

# =================================================================
# 1. DATA IMPORT & INITIALIZATION
# =================================================================

paris_weekdays = pd.read_csv('data/paris_weekdays.csv')
paris_weekends = pd.read_csv('data/paris_weekends.csv')
rome_weekdays = pd.read_csv('data/rome_weekdays.csv')
rome_weekends = pd.read_csv('data/rome_weekends.csv')
vienna_weekdays = pd.read_csv('data/vienna_weekdays.csv')
vienna_weekends = pd.read_csv('data/vienna_weekends.csv')
amsterdam_weekdays = pd.read_csv('data/amsterdam_weekdays.csv')
amsterdam_weekends = pd.read_csv('data/amsterdam_weekends.csv')
athens_weekdays = pd.read_csv('data/athens_weekdays.csv')
athens_weekends = pd.read_csv('data/athens_weekends.csv')
barcelona_weekdays = pd.read_csv('data/barcelona_weekdays.csv')
barcelona_weekends = pd.read_csv('data/barcelona_weekends.csv')
berlin_weekdays = pd.read_csv('data/berlin_weekdays.csv')
berlin_weekends = pd.read_csv('data/berlin_weekends.csv')
budapest_weekdays = pd.read_csv('data/budapest_weekdays.csv')
budapest_weekends = pd.read_csv('data/budapest_weekends.csv')
lisbon_weekdays = pd.read_csv('data/lisbon_weekdays.csv')
lisbon_weekends = pd.read_csv('data/lisbon_weekends.csv')
london_weekdays = pd.read_csv('data/london_weekdays.csv')
london_weekends = pd.read_csv('data/london_weekends.csv')

# Adding new columns 'weekday' and 'city' to each dataframe
paris_weekdays['weekday'], paris_weekdays['city'] = True, 'Paris'
paris_weekends['weekday'], paris_weekends['city'] = False, 'Paris'

rome_weekdays['weekday'], rome_weekdays['city'] = True, 'Rome'
rome_weekends['weekday'], rome_weekends['city'] = False, 'Rome'

vienna_weekdays['weekday'], vienna_weekdays['city'] = True, 'Vienna'
vienna_weekends['weekday'], vienna_weekends['city'] = False, 'Vienna'

amsterdam_weekdays['weekday'], amsterdam_weekdays['city'] = True, 'Amsterdam'
amsterdam_weekends['weekday'], amsterdam_weekends['city'] = False, 'Amsterdam'

athens_weekdays['weekday'], athens_weekdays['city'] = True, 'Athens'
athens_weekends['weekday'], athens_weekends['city'] = False, 'Athens'

barcelona_weekdays['weekday'], barcelona_weekdays['city'] = True, 'Barcelona'
barcelona_weekends['weekday'], barcelona_weekends['city'] = False, 'Barcelona'

berlin_weekdays['weekday'], berlin_weekdays['city'] = True, 'Berlin'
berlin_weekends['weekday'], berlin_weekends['city'] = False, 'Berlin'

budapest_weekdays['weekday'], budapest_weekdays['city'] = True, 'Budapest'
budapest_weekends['weekday'], budapest_weekends['city'] = False, 'Budapest'

lisbon_weekdays['weekday'], lisbon_weekdays['city'] = True, 'Lisbon'
lisbon_weekends['weekday'], lisbon_weekends['city'] = False, 'Lisbon'

london_weekdays['weekday'], london_weekdays['city'] = True, 'London'
london_weekends['weekday'], london_weekends['city'] = False, 'London'

# =================================================================
# 2. DATA MANIPULATION & CLEANING
# =================================================================

datalist = [paris_weekdays,paris_weekends,
            rome_weekdays,rome_weekends,
            vienna_weekdays,vienna_weekends,
            amsterdam_weekdays,amsterdam_weekends,
            athens_weekdays,athens_weekends,
            barcelona_weekdays,barcelona_weekends,
            berlin_weekdays,berlin_weekends,
            budapest_weekdays,budapest_weekends,
            lisbon_weekdays,lisbon_weekends,
            london_weekdays,london_weekends]

# Merge all datasets
airbnb = pd.concat(datalist)

# Remove irrelevant columns and duplicates
airbnb = airbnb.drop(['Unnamed: 0'], axis=1).drop_duplicates(ignore_index=True)

# Dataset integrity check
print("--- Dataframe Info ---")
print(airbnb.info())
print("\n--- Missing Values Check ---")
print(airbnb.isnull().sum())

# =================================================================
# 3. ANALYSIS: WEEKDAYS VS. WEEKENDS
# =================================================================

print("\n--- Listing Count by City and Weekday ---")
print(airbnb.groupby(['city','weekday']).count()['realSum'].unstack(level=0))

custom_params = {"axes.spines.left": False, "axes.spines.right": False, "grid.color": ".6", "grid.linestyle": ":"}
sns.set_theme(style="whitegrid", palette="Accent", rc=custom_params)

plt.figure(figsize=(10,4))
city_by_weekday = sns.countplot(data=airbnb, x="city", hue="weekday")
city_by_weekday.set(ylabel="Number of Listings", xlabel="City")
plt.title("Distribution of Listings: Weekday vs. Weekend")
plt.show()

custom_params = {"axes.spines.left": False, "axes.spines.right": False, "grid.color": ".6", "grid.linestyle": ":"}
sns.set_theme(style="whitegrid", palette="Accent", rc=custom_params)
plt.figure(figsize=(10,4))
city_by_weekday = sns.boxplot(data=airbnb, x="city", y="realSum", hue="weekday", showfliers = False)
city_by_weekday.set(ylabel="Total Price of the listing", xlabel="City")

plt.show()

# =================================================================
# 4. ANALYSIS: ROOM TYPE DISTRIBUTION
# =================================================================

# Prepare normalized data for stacked chart
city_roomtype = airbnb.groupby("city")["room_type"].value_counts(normalize=True).unstack("room_type")

# Generate Horizontal Stacked Bar Chart
crplot = city_roomtype.plot.barh(stacked=True, figsize=(10, 7), color=['#77cc77', '#b19cd9', '#ffb347'])

plt.legend(
    bbox_to_anchor=(0.5, -0.1),
    loc="upper center",
    borderaxespad=0,
    frameon=False,
    ncol=3
)

# Annotate bars with percentage values
for i, (index, row) in enumerate(city_roomtype.iterrows()):
    cumulative = 0
    for element in row:
        if element > 0.05:
            plt.text(
                cumulative + element / 2,
                i,
                f"{int(element * 100)}%",
                va="center",
                ha="center",
                fontsize=10
            )
        cumulative += element

plt.tight_layout()
crplot.set(ylabel="City", xlim=(0, 1.0))
plt.title("Airbnb Room Type Distribution by City")
plt.show()

# =================================================================
# 5. ANALYSIS: PRICING BY CITY & ROOM TYPE
# =================================================================

plt.figure(figsize=(10,4))
city_by_weekday = sns.boxplot(data=airbnb, x="city", y="realSum", hue="room_type", showfliers=False)
city_by_weekday.set(ylabel="Total Price (Euro) - 2 People / 2 Days", xlabel="City")
plt.title("Price Distribution Across Cities (Excluding Outliers)")
plt.show()

# =================================================================
# 6. ANALYSIS: GEOSPATIAL & ATTRACTION CORRELATIONS
# =================================================================

# 6.1 Distance Density
sns.set(style="white")
plt.figure(figsize=(10,4))
g = sns.kdeplot(data=airbnb, x="dist", hue="city", palette="Paired")
g.set(xlabel = "Distance from City Center")
plt.title("Listing Density by Distance from Center")
plt.tight_layout()
plt.show()

# 6.2 Attraction Index vs. Price
attr_realSum = sns.lmplot(data=airbnb, x="attr_index", y="realSum", hue="city", scatter=False, palette="Accent")
attr_realSum.set(ylabel="Total Price", xlabel="Attraction Index")
plt.title("Correlation: Price vs. Attraction Index")
plt.show()

# 6.3 Restaurant Index vs. Price
rest_realSum = sns.lmplot(data=airbnb, x="rest_index", y="realSum", hue="city", scatter=False, palette="Accent")
rest_realSum.set(ylabel="Total Price", xlabel="Restaurant Index")
plt.title("Correlation: Price vs. Restaurant Index")
plt.show()

# 6.4 Distance vs. Price
dist_realSum = sns.lmplot(data=airbnb, x="dist", y="realSum", hue="city", scatter=False, palette="Accent")
plt.title("Correlation: Price vs. Distance from Center")
plt.show()