
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Load datasets
sensor_file = BASE_DIR / "data" / "processed" / "clean_sensor_readings.csv"
risk_file = BASE_DIR / "data" / "processed" / "spoilage_risk.csv"

sensors = pd.read_csv(sensor_file)
risk = pd.read_csv(risk_file)

# 1. Average temperature per truck
print("\nAverage Temperature per Truck")
print(sensors.groupby("truck_id")["temperature"].mean())

# 2. Average humidity per truck
print("\nAverage Humidity per Truck")
print(sensors.groupby("truck_id")["humidity"].mean())

# 3. Average spoilage risk per fruit
print("\nAverage Spoilage Risk per Fruit")
print(risk.groupby("fruit")["spoilage_risk_percent"].mean())

# 4. Risk category counts
print("\nRisk Category Distribution")
print(risk["risk_level"].value_counts())

# 5. Temperature chart
temperature = sensors.groupby("truck_id")["temperature"].mean()

temperature.plot(kind="bar", title="Average Temperature per Truck")
plt.ylabel("Temperature (°C)")
plt.tight_layout()
plt.savefig(BASE_DIR / "docs" / "images" / "truck_temperature.png")
plt.show()

# 6. Fruit risk chart
fruit_risk = risk.groupby("fruit")["spoilage_risk_percent"].mean()

fruit_risk.plot(kind="bar", title="Average Spoilage Risk per Fruit")
plt.ylabel("Risk Score (%)")
plt.tight_layout()
plt.savefig(BASE_DIR / "docs" / "images" / "fruit_spoilage_risk.png")
plt.show()

print("\nEDA completed successfully!")

# 7. Risk category distribution chart
risk_counts = risk["risk_level"].value_counts()

risk_counts.plot(
    kind="bar",
    title="Fruit Spoilage Risk Distribution"
)

plt.xlabel("Risk Level")
plt.ylabel("Number of Records")
plt.tight_layout()
plt.savefig(BASE_DIR / "docs" / "images" / "risk_distribution.png")
plt.show()
