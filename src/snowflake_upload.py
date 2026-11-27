
import pandas as pd
import snowflake.connector
from snowflake.connector.pandas_tools import write_pandas
from dotenv import load_dotenv
from pathlib import Path
import os

BASE_DIR = Path(__file__).resolve().parents[1]
load_dotenv(BASE_DIR / ".env")

connection = snowflake.connector.connect(
    account=os.getenv("SNOWFLAKE_ACCOUNT"),
    user=os.getenv("SNOWFLAKE_USER"),
    password=os.getenv("SNOWFLAKE_PASSWORD"),
    warehouse=os.getenv("SNOWFLAKE_WAREHOUSE"),
    database=os.getenv("SNOWFLAKE_DATABASE"),
    schema="RAW",
    role=os.getenv("SNOWFLAKE_ROLE")
)

try:
    # Upload cleaned sensor readings
    sensor_file = BASE_DIR / "data/processed/clean_sensor_readings.csv"
    sensor_df = pd.read_csv(sensor_file)
    sensor_df["timestamp"] = pd.to_datetime(sensor_df["timestamp"])

    result1 = write_pandas(
        connection,
        sensor_df,
        "SENSOR_READINGS",
        database="ATMOSYNC2_DB",
        schema="RAW",
        quote_identifiers=False
    )

    print("Sensor data upload:", result1[0])
    print("Sensor rows uploaded:", result1[2])

    # Upload fruit spoilage risk data
    risk_file = BASE_DIR / "data/processed/spoilage_risk.csv"
    risk_df = pd.read_csv(risk_file)
    risk_df["timestamp"] = pd.to_datetime(risk_df["timestamp"])

    result2 = write_pandas(
        connection,
        risk_df,
        "SPOILAGE_RISK",
        database="ATMOSYNC2_DB",
        schema="ANALYTICS",
        quote_identifiers=False
    )

    print("Risk data upload:", result2[0])
    print("Risk rows uploaded:", result2[2])

finally:
    connection.close()
