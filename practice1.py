# Import libraries
import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns
import statsmodels.api as sm
import geopandas as gpd

# Import data
df = sm.datasets.get_rdataset('EuroEnergy', 'AER', cache=True).data
df.reset_index(inplace=True)
print(df)

"https://www.naturalearthdata.com/downloads/110m-cultural-vectors/"

world = gpd.read_file("Natural Earth 110m Countries/ne_110m_admin_0_countries.shp")
world = world[world["CONTINENT"] == "Europe"]
world.columns = world.columns.str.lower()


# Data Cleaning
columns = world.columns
# print(columns)

df.rename(columns={"rownames": "country"}, inplace=True)
df["country"].replace({"WGermany":"Germany", "UK":"United Kingdom"})

bins = [0, 5000, 30000, df["energy"].max()]
labels = ["Low", "Medium", "High"]

result = df["energy_category"] = pd.cut(df["energy"], bins=bins, labels=labels)


# Combine data source
df = world.merge(df, left_on="name", right_on="country", how="left")
df = df[["name", "energy", "economy", "geometry", "energy_category"]]

df["energy"] = df["energy"].fillna(0)
print(df)

# Data Visualization
fig, ax = plt.subplots(figsize=(10, 10), dpi=100)
df.plot(ax=ax, column="energy", legend=True)

ax.set_xlim(-15, 35)
ax.set_ylim(32, 72)

plt.title("Energy Consumption in Europe")
plt.show()