# AtmoSync 2.0 – Climate Tracking and Spoilage Risk Analytics

## 1. Project Overview

AtmoSync 2.0 is a climate-monitoring and data analytics project designed to monitor environmental conditions during fruit transportation and analyze potential spoilage risks.

The project uses simulated sensor readings, Python data processing, Apache Kafka, Snowflake and Power BI to create an end-to-end data analytics workflow.

## 2. Project Objectives

- Generate environmental sensor readings.
- Process and clean sensor datasets.
- Analyze temperature, humidity and vibration.
- Calculate fruit spoilage risk.
- Perform exploratory data analysis.
- Stream sensor data using Apache Kafka.
- Integrate analytical data with Snowflake.
- Visualize insights using Power BI.

## 3. Technologies Used

| Technology | Purpose |
|---|---|
| Python | Data processing |
| Pandas, NumPy | Data cleaning and analysis |
| Matplotlib | Data visualization |
| Apache Kafka | Data streaming |
| Snowflake | Cloud data warehouse |
| SQL | Database operations |
| Power BI | Interactive dashboard |

## 4. Project Structure

- config/ – Fruit and truck configurations
- data/raw/ – Raw sensor datasets
- data/processed/ – Cleaned datasets and spoilage risk results
- dashboards/power_bi/ – Power BI dashboard
- docs/images/ – Analytical visualizations
- snowflake/sql/ – Snowflake SQL scripts
- src/simulator/ – Sensor data generation
- src/processing/ – Data cleaning
- src/risk_engine/ – Spoilage risk calculation
- src/analytics/ – Exploratory data analysis
- src/kafka/ – Kafka producer and consumer
- src/ – Snowflake integration modules

## 5. Data Analytics Workflow

1. Generate simulated sensor readings.
2. Store raw sensor data.
3. Clean and preprocess the datasets.
4. Calculate spoilage risk.
5. Perform exploratory data analysis.
6. Stream sensor readings using Kafka.
7. Prepare Snowflake database and tables.
8. Visualize analytical results using Power BI.

## 6. Dashboard

The project includes an interactive Power BI dashboard.

Dashboard file:
dashboards/power_bi/Atmosync2.0 Dashboard.pbix

## 7. Visualizations

The project includes:
- Fruit spoilage risk analysis
- Risk distribution
- Truck temperature analysis

## 8. Installation

Create a virtual environment:

    python3 -m venv .venv
    source .venv/bin/activate

Install dependencies:

    pip install -r requirements.txt

Configure your local environment variables in a .env file.

Never upload credentials or private keys to GitHub.

## 9. Future Enhancements

- Tableau dashboard integration
- Advanced spoilage prediction models
- Real-time monitoring improvements
- Additional sensor analytics

## 10. Project Outcome

AtmoSync 2.0 demonstrates an end-to-end data analytics workflow combining sensor data simulation, Python processing, streaming technologies, cloud data warehousing and business intelligence visualization.
