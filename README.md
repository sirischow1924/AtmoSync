
# AtmoSync: Micro-Climate Arbitrage Analytics

## Project Overview

AtmoSync is a Data Analytics project designed to monitor micro-climate conditions during the transportation and storage of perishable products.

The project uses simulated IoT sensor data to analyze temperature, humidity, and vibration readings, identify potential spoilage risks, and present actionable insights through an interactive dashboard.

## Objectives

- Collect simulated sensor readings from multiple containers.
- Clean and preprocess sensor data.
- Analyze temperature, humidity, and vibration patterns.
- Classify potential spoilage risk as Low, Medium, or High.
- Store and analyze data using SQLite and SQL.
- Visualize insights through a Streamlit dashboard.
- Explore real-time data streaming using Apache Kafka.
- Containerize the application using Docker.

## Technology Stack

| Technology | Purpose |
|---|---|
| Python | Data processing and analysis |
| Pandas | Data cleaning and manipulation |
| NumPy | Numerical operations |
| SQL | Data querying and analysis |
| SQLite | Database storage |
| Streamlit | Interactive dashboard |
| Apache Kafka | Sensor data streaming |
| Docker | Application containerization |
| Matplotlib | Data visualization |
| Git & GitHub | Version control |

## Project Structure

```text
AtmoSync/
├── dashboard/
│   └── app.py
├── data/
│   ├── raw/
│   └── processed/
├── sql/
│   └── analysis_queries.sql
├── src/
│   ├── sensor_simulator.py
│   ├── data_cleaning.py
│   ├── data_analysis.py
│   ├── spoilage_analysis.py
│   ├── load_sqlite.py
│   ├── run_sql_queries.py
│   └── kafka_producer.py
├── visualizations/
├── Dockerfile
├── docker-compose.yml
├── requirements.txt
├── requirements-docker.txt
└── README.md
```

## Data Processing Workflow

1. Generate simulated sensor readings.
2. Store raw readings in CSV and JSON formats.
3. Clean and preprocess the data.
4. Analyze environmental conditions.
5. Calculate spoilage risk categories.
6. Store processed data in SQLite.
7. Generate visualizations and dashboard insights.

## Current Project Results

- 30 simulated sensor readings generated.
- 3 containers monitored.
- No missing values in the initial dataset.
- No duplicate records in the initial dataset.
- Spoilage risk classification:
  - Low: 15 readings
  - Medium: 11 readings
  - High: 4 readings

## Dashboard

The Streamlit dashboard presents:

- Total sensor readings.
- Average temperature.
- High-risk readings.
- Temperature trends.
- Spoilage risk distribution.

## Running the Dashboard

Install dependencies:

```bash
pip install -r requirements.txt
```

Run the dashboard:

```bash
streamlit run dashboard/app.py
```

Open in your browser:

```text
http://localhost:8501
```

## Docker

Build the Docker image:

```bash
docker build -t atmosync-dashboard .
```

Run the container:

```bash
docker run -d --name atmosync-app -p 8501:8501 atmosync-dashboard
```

## Future Enhancements

- Complete Kafka-based live sensor data integration.
- Connect streaming data to the analytics dashboard.
- Add advanced spoilage prediction models.
- Improve monitoring and alerting capabilities.
- Explore cloud-based deployment.

## Project Status

Development in progress.

This project is developed as part of the Infotact Solutions Data Analytics Internship.

## Author

GitHub: [@sirischow1924](https://github.com/sirischow1924)

