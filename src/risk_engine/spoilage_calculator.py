
import pandas as pd
import json
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# File paths
sensor_file = BASE_DIR / "data" / "processed" / "clean_sensor_readings.csv"
fruit_file = BASE_DIR / "config" / "fruit_config.json"
output_file = BASE_DIR / "data" / "processed" / "spoilage_risk.csv"

# Load datasets
sensors = pd.read_csv(sensor_file)
with open(fruit_file, "r") as file:
    fruit_config = json.load(file)

risk_results = []

# Calculate risk for every truck and fruit
for _, sensor in sensors.iterrows():

    for fruit in fruit_config["fruits"]:

        # Temperature deviation
        temp = sensor["temperature"]

        if temp < fruit["ideal_temp_min"]:
            temp_deviation = fruit["ideal_temp_min"] - temp
        elif temp > fruit["ideal_temp_max"]:
            temp_deviation = temp - fruit["ideal_temp_max"]
        else:
            temp_deviation = 0

        # Humidity deviation
        humidity = sensor["humidity"]

        if humidity < fruit["ideal_humidity_min"]:
            humidity_deviation = fruit["ideal_humidity_min"] - humidity
        elif humidity > fruit["ideal_humidity_max"]:
            humidity_deviation = humidity - fruit["ideal_humidity_max"]
        else:
            humidity_deviation = 0

        # Calculate individual risk contributions
        temp_risk = min((temp_deviation / 10) * 40, 40)
        humidity_risk = min((humidity_deviation / 20) * 30, 30)

        vibration = sensor["vibration"]
        vibration_risk = min(max(vibration - 0.3, 0) / 0.7 * 30, 30)

        # Final simulated risk score
        total_risk = round(
            temp_risk + humidity_risk + vibration_risk, 2
        )

        # Risk category
        if total_risk < 30:
            risk_level = "Low"
        elif total_risk < 60:
            risk_level = "Medium"
        else:
            risk_level = "High"

        # Recommendation
        if total_risk >= 60:
            recommendation = "Prioritize cargo inspection"
        elif total_risk >= 30:
            recommendation = "Check storage conditions"
        else:
            recommendation = "Continue monitoring"

        risk_results.append({
            "truck_id": sensor["truck_id"],
            "fruit": fruit["fruit"],
            "temperature": temp,
            "humidity": humidity,
            "vibration": vibration,
            "timestamp": sensor["timestamp"],
            "spoilage_risk_percent": total_risk,
            "risk_level": risk_level,
            "recommendation": recommendation
        })

# Save results
risk_df = pd.DataFrame(risk_results)
risk_df.to_csv(output_file, index=False)

print("\nAtmoSync 2.0 - Fruit Spoilage Risk Results")
print(risk_df.head(10))

print("\nTotal risk records:", len(risk_df))
print("Risk calculation completed!")
print("Saved to:", output_file)
