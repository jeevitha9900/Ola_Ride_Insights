import pandas as pd

# Load original Excel file
df = pd.read_excel("data/ola_data.xlsx")

# Replace text 'null' with actual NaN
df.replace("null", pd.NA, inplace=True)

# Remove duplicate rows only (SAFE)
df.drop_duplicates(inplace=True)

# Save cleaned data
df.to_csv("data/ola_cleaned.csv", index=False)

print("Data cleaning completed successfully")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])
