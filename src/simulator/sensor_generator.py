
import pandas as pd
import numpy as np
import json
import time
from datetime import datetime
from pathlib import Path
from kafka import KafkaProducer

# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]

# Load truck configuration
with open(BASE_DIR / "config" / "truck_config.json", "r") as file:
    trucks = json.load(file)["trucks"]

# Kafka producer
producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)

sensor_data = []

print("AtmoSync 2.0 sensor simulator started...")
print("Press CTRL+C to stop.")

try:
    while True:
        for truck in trucks:
            reading = {
                "truck_id": truck["truck_id"],
                "source": truck["source"],
                "destination": truck["destination"],
                "temperature": round(float(np.random.uniform(3, 12)), 2),
                "humidity": round(float(np.random.uniform(70, 95)), 2),
                "vibration": round(float(np.random.uniform(0.1, 0.5)), 2),
                "timestamp": datetime.now().isoformat()
            }

            # Send reading to Kafka
            producer.send("atmosync2-sensor-readings", reading)

            sensor_data.append(reading)

            print(f"Sent: {reading['truck_id']} | "
                  f"Temperature: {reading['temperature']}°C")

        producer.flush()

        # Save raw sensor data
        df = pd.DataFrame(sensor_data)
        df.to_csv(
            BASE_DIR / "data" / "raw" / "sensor_readings.csv",
            index=False
        )

        print("Cycle completed. Waiting 5 seconds...\n")
        time.sleep(5)

except KeyboardInterrupt:
    print("\nSensor simulator stopped.")

finally:
    producer.close()
