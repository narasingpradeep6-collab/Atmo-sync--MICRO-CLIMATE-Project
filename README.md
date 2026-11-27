# AtmoSync 2.0 – Climate Tracking and Spoilage Risk Analytics

## Project Overview
AtmoSync 2.0 is a climate-monitoring and data analytics project designed to process environmental sensor readings and analyze potential fruit spoilage risks during transportation.

The project combines simulated sensor data, Python data processing, Apache Kafka streaming, data analytics, and Snowflake integration.

## Project Objectives
- Generate simulated environmental sensor readings.
- Collect and process sensor data.
- Clean datasets using Python.
- Calculate fruit spoilage risk.
- Perform exploratory data analysis.
- Visualize temperature and spoilage patterns.
- Stream sensor data using Apache Kafka.
- Store analytical data in Snowflake.

## Technologies
- Python
- Pandas and NumPy
- Matplotlib
- Apache Kafka
- Snowflake
- SQL

## Project Structure
- config/ – Fruit and truck configurations
- data/raw/ – Raw sensor datasets
- data/processed/ – Cleaned data and risk results
- docs/images/ – Project visualizations
- snowflake/sql/ – Database creation scripts
- src/ – Python source code

## Installation

Create a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Configure your local environment variables in a .env file.

Never upload credentials or private keys to GitHub.

## Main Modules
1. Sensor Simulator
2. Data Processing
3. Spoilage Risk Engine
4. Exploratory Data Analysis
5. Kafka Producer and Consumer
6. Snowflake Integration

## Future Improvements
- Interactive Tableau dashboards
- Power BI dashboards
- Enhanced real-time monitoring
- Advanced spoilage prediction

## Project
AtmoSync 2.0 – Climate Tracking and Sensor Data Analytics.
