import pandas as pd

matches = pd.read_csv("matches.csv")
deliveries = pd.read_csv("deliveries.csv")

print("Matches Data:")
print(matches.head())

print("\nDeliveries Data:")
print(deliveries.head())
import pandas as pd

matches = pd.read_csv("matches.csv")

print(sorted(matches['team1'].dropna().unique()))