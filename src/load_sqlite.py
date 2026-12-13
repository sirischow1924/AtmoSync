
import pandas as pd
import sqlite3

print("Starting AtmoSync SQL Integration...")

# 1. Load processed data
df = pd.read_csv("data/processed/spoilage_risk_data.csv")

# 2. Connect to SQLite database
connection = sqlite3.connect("data/atmosync.db")

# 3. Store data in SQL table
df.to_sql(
    "sensor_readings",
    connection,
    if_exists="replace",
    index=False
)

print("\nData successfully loaded into SQLite!")

# 4. Total sensor readings
query1 = """
SELECT COUNT(*) AS total_readings
FROM sensor_readings;
"""

result1 = pd.read_sql_query(query1, connection)
print("\nTotal Sensor Readings:")
print(result1)

# 5. Average temperature by container
query2 = """
SELECT
    container_id,
    ROUND(AVG(temperature_c), 2) AS average_temperature
FROM sensor_readings
GROUP BY container_id;
"""

result2 = pd.read_sql_query(query2, connection)
print("\nAverage Temperature by Container:")
print(result2)

# 6. Spoilage risk summary
query3 = """
SELECT
    spoilage_risk,
    COUNT(*) AS total
FROM sensor_readings
GROUP BY spoilage_risk;
"""

result3 = pd.read_sql_query(query3, connection)
print("\nSpoilage Risk Summary:")
print(result3)

# 7. Close database
connection.close()

print("\nSQL Integration Completed!")
