
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns

print("Starting AtmoSync Data Analysis...")

# Load cleaned data
df = pd.read_csv("data/processed/clean_sensor_data.csv")

# Basic statistics
print("\nTemperature Statistics:")
print(df["temperature_c"].describe())

print("\nHumidity Statistics:")
print(df["humidity_pct"].describe())

print("\nVibration Statistics:")
print(df["vibration_g"].describe())

# Average readings by container
print("\nAverage Temperature by Container:")
print(df.groupby("container_id")["temperature_c"].mean())

# Temperature graph
plt.figure(figsize=(10, 5))
sns.lineplot(
    data=df,
    x="timestamp",
    y="temperature_c",
    hue="container_id"
)
plt.title("AtmoSync - Container Temperature Analysis")
plt.xlabel("Timestamp")
plt.ylabel("Temperature (Celsius)")
plt.xticks(rotation=45)
plt.tight_layout()
plt.savefig("visualizations/temperature_analysis.png")
plt.show()

# Humidity graph
plt.figure(figsize=(10, 5))
sns.barplot(
    data=df,
    x="container_id",
    y="humidity_pct"
)
plt.title("AtmoSync - Container Humidity Analysis")
plt.xlabel("Container")
plt.ylabel("Humidity (%)")
plt.tight_layout()
plt.savefig("visualizations/humidity_analysis.png")
plt.show()

print("\nData Analysis Completed!")
print("Graphs saved in visualizations folder.")
