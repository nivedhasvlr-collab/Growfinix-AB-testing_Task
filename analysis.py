import pandas as pd

# Sample A/B Testing Data
data = {
    "Group": ["A", "B"],
    "Visitors": [100, 100],
    "Conversions": [20, 30]
}

df = pd.DataFrame(data)

# Calculate Conversion Rate
df["Conversion Rate (%)"] = (df["Conversions"] / df["Visitors"]) * 100

print("=== A/B Testing Results ===")
print(df)

if df.loc[1, "Conversion Rate (%)"] > df.loc[0, "Conversion Rate (%)"]:
    print("\nGroup B performed better.")
else:
    print("\nGroup A performed better.")