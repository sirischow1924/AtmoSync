
import pandas as pd
import random
import json
from datetime import datetime, timedelta

print("Starting AtmoSync IoT Sensor Simulator...")

containers = ["CONT001", "CONT002", "CONT003"]

sensor_data = []
start_time = datetime.now()

for container in containers:
    for i in range(10):
        reading = {
            "timestamp": (start_time + timedelta(minutes=i)).isoformat(),
            "container_id": container,
            "product": "Avocado",
            "temperature_c": round(random.uniform(4, 15), 2),
            "humidity_pct": round(random.uniform(60, 95), 2),
            "vibration_g": round(random.uniform(0.1, 2.0), 2)
        }
        sensor_data.append(reading)

df = pd.DataFrame(sensor_data)

df.to_csv("data/raw/sensor_data.csv", index=False)

with open("data/raw/sensor_data.json", "w") as file:
    json.dump(sensor_data, file, indent=4)

print("\nSensor Data Generated Successfully!")
print(df.head())
print("\nTotal Readings:", len(df))
print("Container Count:", df["container_id"].nunique())
print("CSV and JSON files saved successfully!")
