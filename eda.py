import pandas as pd

# Load cleaned data
df = pd.read_csv("data/ola_cleaned.csv")

# 1. Dataset basic information
print("----- DATASET INFO -----")
print(df.info())

# 2. Shape of dataset
print("\n----- DATASET SHAPE -----")
print("Rows:", df.shape[0])
print("Columns:", df.shape[1])

# 3. Booking status distribution
print("\n----- BOOKING STATUS COUNT -----")
print(df['Booking_Status'].value_counts())

# 4. Vehicle type distribution
print("\n----- VEHICLE TYPE COUNT -----")
print(df['Vehicle_Type'].value_counts())

# 5. Payment method distribution
print("\n----- PAYMENT METHOD COUNT -----")
print(df['Payment_Method'].value_counts())

# 6. Average ratings
print("\n----- AVERAGE RATINGS -----")
print("Average Customer Rating:", df['Customer_Rating'].mean())
print("Average Driver Rating:", df['Driver_Ratings'].mean())

# 7. Revenue summary
print("\n----- REVENUE SUMMARY -----")
print("Total Revenue:", df['Booking_Value'].sum())
print("Average Booking Value:", df['Booking_Value'].mean())
