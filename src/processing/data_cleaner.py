
import pandas as pd
from pathlib import Path

# Project directory
BASE_DIR = Path(__file__).resolve().parents[2]

# Input and output files
raw_file = BASE_DIR / "data" / "raw" / "kafka_sensor_readings.csv"
processed_file = BASE_DIR / "data" / "processed" / "clean_sensor_readings.csv"

# Load raw data
df = pd.read_csv(raw_file)

print("Original data:")
print(df.head())

# Remove duplicate records
df = df.drop_duplicates()

# Handle missing values
df = df.dropna()

# Validate sensor ranges
df = df[
    (df["temperature"].between(-10, 60)) &
    (df["humidity"].between(0, 100)) &
    (df["vibration"] >= 0)
]

# Convert timestamp into datetime format
df["timestamp"] = pd.to_datetime(df["timestamp"], errors="coerce")

# Remove invalid timestamps
df = df.dropna(subset=["timestamp"])

# Save cleaned data
df.to_csv(processed_file, index=False)

print("\nData cleaning completed!")
print("Total cleaned records:", len(df))
print("Saved to:", processed_file)
