from momentum import process_data
import pandas as pd

df = process_data()


# INSIGHT 1: Top overs impact

top3 = df.groupby('matchid').apply(
    lambda x: x.nlargest(3, 'momentum')['momentum'].sum()
)

total = df.groupby('matchid')['momentum'].sum()

impact_ratio = (top3 / total).mean()

print("🔥 Insight 1:")
print(f"On average, top 3 overs contribute {impact_ratio:.2%} of total momentum\n")



# INSIGHT 2: Which overs matter most

over_impact = df.groupby('over')['swing'].mean().sort_values(ascending=False)

print("🔥 Insight 2:")
print("Most impactful overs:")
print(over_impact.head(5), "\n")



# INSIGHT 3: Volatility

volatility = df.groupby('matchid')['momentum'].std().mean()

print("🔥 Insight 3:")
print(f"Average match volatility: {volatility:.2f}\n")