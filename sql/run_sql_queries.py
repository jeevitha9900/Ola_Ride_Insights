import pandas as pd
import sqlite3

# Load cleaned dataset
df = pd.read_csv("data/ola_cleaned.csv")

# Create SQLite in-memory database
conn = sqlite3.connect(":memory:")
df.to_sql("ola_rides", conn, index=False, if_exists="replace")

cur = conn.cursor()

print("\n1. Successful Bookings")
print(cur.execute("""
SELECT COUNT(*) 
FROM ola_rides 
WHERE Booking_Status = 'Success';
""").fetchall())

print("\n2. Average Ride Distance per Vehicle Type")
print(cur.execute("""
SELECT Vehicle_Type, AVG(Ride_Distance)
FROM ola_rides
GROUP BY Vehicle_Type;
""").fetchall())

print("\n3. Cancelled Rides by Customers")
print(cur.execute("""
SELECT COUNT(*) 
FROM ola_rides 
WHERE Booking_Status = 'Canceled by Customer';
""").fetchall())

print("\n4. Top 5 Customers by Number of Rides")
print(cur.execute("""
SELECT Customer_ID, COUNT(*) AS Total_Rides
FROM ola_rides
GROUP BY Customer_ID
ORDER BY Total_Rides DESC
LIMIT 5;
""").fetchall())

print("\n5. Driver Cancelled Rides")
print(cur.execute("""
SELECT COUNT(*) 
FROM ola_rides 
WHERE Booking_Status = 'Canceled by Driver';
""").fetchall())

print("\n6. Max & Min Driver Ratings for Prime Sedan")
print(cur.execute("""
SELECT MAX(Driver_Ratings), MIN(Driver_Ratings)
FROM ola_rides
WHERE Vehicle_Type = 'Prime Sedan';
""").fetchall())

print("\n7. UPI Payments")
print(cur.execute("""
SELECT COUNT(*) 
FROM ola_rides
WHERE Payment_Method = 'UPI';
""").fetchall())

print("\n8. Average Customer Rating per Vehicle Type")
print(cur.execute("""
SELECT Vehicle_Type, AVG(Customer_Rating)
FROM ola_rides
GROUP BY Vehicle_Type;
""").fetchall())

print("\n9. Total Revenue from Successful Rides")
print(cur.execute("""
SELECT SUM(Booking_Value)
FROM ola_rides
WHERE Booking_Status = 'Success';
""").fetchall())

print("\n10. Incomplete Rides with Reason (sample)")
print(cur.execute("""
SELECT Booking_ID, Incomplete_Rides_Reason
FROM ola_rides
WHERE Incomplete_Rides = 'Yes'
LIMIT 5;
""").fetchall())

conn.close()
