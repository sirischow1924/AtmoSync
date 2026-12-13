
import pandas as pd

print("Starting AtmoSync Spoilage Risk Analysis...")

# Load cleaned sensor data
df = pd.read_csv("data/processed/clean_sensor_data.csv")

# Define temperature risk categories
def calculate_risk(temperature):

    if temperature <= 8:
        return "Low Risk"

    elif temperature <= 12:
        return "Medium Risk"

    else:
        return "High Risk"

# Apply risk calculation
df["spoilage_risk"] = df["temperature_c"].apply(calculate_risk)

# Display results
print("\nSpoilage Risk Results:")
print(df[["container_id", "temperature_c", "spoilage_risk"]].head(10))

# Risk summary
print("\nRisk Category Count:")
print(df["spoilage_risk"].value_counts())

# Container-wise risk summary
print("\nContainer-wise Risk:")
print(
    df.groupby("container_id")["spoilage_risk"]
    .value_counts()
)

# Save results
df.to_csv(
    "data/processed/spoilage_risk_data.csv",
    index=False
)

print("\nSpoilage Risk Analysis Completed!")
print("Results saved successfully!")
