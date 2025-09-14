import pandas as pd


# Example: read a local CSV file
df = pd.read_csv("Deep_Sheet.csv")

# Save it back to CSV
#df.to_csv("updated_data.csv", index=False)

print(df.head(50))