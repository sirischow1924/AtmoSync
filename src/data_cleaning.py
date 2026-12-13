
import pandas as pd

print("Starting AtmoSync Data Cleaning...")

# 1. Load raw sensor data
df = pd.read_csv("data/raw/sensor_data.csv")

print("\nOriginal Data Shape:", df.shape)

# 2. Check missing values
print("\nMissing Values:")
print(df.isnull().sum())

# 3. Check duplicate records
duplicates = df.duplicated().sum()
print("\nDuplicate Records:", duplicates)

# 4. Remove duplicates
df = df.drop_duplicates()

# 5. Remove records with missing values
df = df.dropna()

# 6. Validate sensor readings
df = df[
    (df["temperature_c"] >= -10) &
    (df["temperature_c"] <= 50) &
    (df["humidity_pct"] >= 0) &
    (df["humidity_pct"] <= 100) &
    (df["vibration_g"] >= 0)
]

# 7. Save cleaned data
df.to_csv("data/processed/clean_sensor_data.csv", index=False)

print("\nCleaned Data Shape:", df.shape)

print("\nData Cleaning Completed!")
print("Clean file saved successfully!")
