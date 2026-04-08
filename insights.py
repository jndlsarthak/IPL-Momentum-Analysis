from momentum import load_and_process
import pandas as pd

df = load_and_process()

# -------------------------------
# INSIGHT 1: Top overs decide match
# -------------------------------
top3 = df.groupby('matchid').apply(
    lambda x: x.nlargest(3, 'momentum')['momentum'].sum()
)

total = df.groupby('matchid')['momentum'].sum()

impact_ratio = (top3 / total).mean()

print("Insight 1:")
print(f"Top 3 overs contribute ~{impact_ratio:.2%} of total momentum\n")


# -------------------------------
# INSIGHT 2: Which overs matter most
# -------------------------------
over_impact = df.groupby('over')['swing'].mean().sort_values(ascending=False)

print("Insight 2:")
print("Most impactful overs:")
print(over_impact.head(5), "\n")


# -------------------------------
# INSIGHT 3: Momentum consistency vs spikes
# -------------------------------
variance = df.groupby('matchid')['momentum'].std().mean()

print("Insight 3:")
print(f"Average momentum volatility: {variance:.2f}")