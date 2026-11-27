
from kafka import KafkaProducer
import json
from datetime import datetime

# Connect Python to Kafka
producer = KafkaProducer(
    bootstrap_servers=["localhost:9092"],
    value_serializer=lambda value: json.dumps(value).encode("utf-8")
)

# Test sensor message
sensor_data = {
    "truck_id": "C001",
    "temperature": 6.5,
    "humidity": 85.0,
    "vibration": 0.25,
    "timestamp": datetime.now().isoformat()
}

# Send message to Kafka
future = producer.send("sensor-readings", sensor_data)
metadata = future.get(timeout=10)

producer.flush()
producer.close()

print("Message sent successfully!")
print("Topic:", metadata.topic)
print("Partition:", metadata.partition)
