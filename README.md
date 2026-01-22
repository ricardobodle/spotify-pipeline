# Spotify Data Pipeline

An end-to-end data engineering project that automates the extraction, transformation, and visualization of personal Spotify listening history.

## Architecture
**Extract** (Python) -> **Load** (DuckDB) -> **Transform** (dbt) -> **Visualize** (Streamlit)
* **Orchestration:** Apache Airflow (Scheduled Daily)

## Tech Stack
* **Airflow 2.9:** Orchestrates the DAG to run the ingestion script and trigger dbt models.
* **DuckDB:** High-performance local data warehouse.
* **dbt Core:** Handles data transformation, cleaning, and schema modeling.
* **Streamlit:** Frontend dashboard for visualizing top artists and listening trends.
* **Python:** Handles API connection and raw data processing.

## Project Structure
* `dags/`: Airflow DAG configurations.
* `scripts/`: Python scripts for API extraction and data loading.
* `transformation/`: dbt project files (models, seeds, tests).
* `dashboard.py`: Streamlit visualization application.

## How it Works
1. Airflow triggers `ingest_data.py`, which fetches recent tracks from the Spotify API.
2. Raw data is loaded into the `raw_recently_played` table in DuckDB.
3. Airflow triggers the `dbt run` task to transform raw data into a clean `stg_spotify_tracks` model.
4. Streamlit reads the transformed data to display KPIs and charts.

## Dashboard Preview
![Dashboard Preview](dashboard_screenshot.png)