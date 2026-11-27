
from kafka import KafkaConsumer
import json
import csv
from pathlib import Path

# Project paths
BASE_DIR = Path(__file__).resolve().parents[2]
OUTPUT_FILE = BASE_DIR / "data" / "raw" / "kafka_sensor_readings.csv"

# Connect to Kafka
consumer = KafkaConsumer(
    "atmosync2-sensor-readings",
    bootstrap_servers=["localhost:9092"],
    auto_offset_reset="earliest",
    enable_auto_commit=True,
    group_id="atmosync2-consumer",
    value_deserializer=lambda value: json.loads(value.decode("utf-8"))
)

# Create CSV with headers if it doesn't exist
if not OUTPUT_FILE.exists():
    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.writer(file)
        writer.writerow([
            "truck_id", "source", "destination",
            "temperature", "humidity", "vibration", "timestamp"
        ])

print("AtmoSync Kafka Consumer started...")
print("Waiting for sensor messages... Press CTRL+C to stop.")

try:
    for message in consumer:
        reading = message.value

        with open(OUTPUT_FILE, "a", newline="") as file:
            writer = csv.DictWriter(
                file,
                fieldnames=[
                    "truck_id", "source", "destination",
                    "temperature", "humidity", "vibration", "timestamp"
                ]
            )
            writer.writerow(reading)

        print(
            f"Received: {reading['truck_id']} | "
            f"Temperature: {reading['temperature']}°C"
        )

except KeyboardInterrupt:
    print("\nKafka Consumer stopped.")

finally:
    consumer.close()
