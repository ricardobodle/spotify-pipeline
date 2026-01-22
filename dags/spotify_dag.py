from airflow import DAG
from airflow.operators.bash import BashOperator
from datetime import datetime, timedelta
import os

# Path Configuration
project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Define paths to scripts and dbt
ingest_script = os.path.join(project_root, 'scripts', 'ingest_data.py')
dbt_dir = os.path.join(project_root, 'transformation')
venv_python = os.path.join(project_root, '.venv', 'bin', 'python')

# DAG Definition
default_args = {
    'owner': 'ricardo',
    'retries': 0,
    'retry_delay': timedelta(minutes=5),
}

with DAG(
    dag_id='spotify_etl_pipeline',
    default_args=default_args,
    description='A simple pipeline: Extract -> Load -> Transform',
    start_date=datetime(2023, 1, 1),
    schedule_interval='@daily',      # Run once a day
    catchup=False,                   # Don't run for past dates
) as dag:

    # Task 1: Run the Python Ingestion Script
    task_ingest = BashOperator(
        task_id='ingest_data',
        bash_command=f'"{venv_python}" "{ingest_script}"'
    )

    # Task 2: Run dbt Transformation
    task_dbt = BashOperator(
        task_id='transform_data',
        bash_command=f'cd "{dbt_dir}" && dbt run --profiles-dir .'
    )

    # Orchestration
    task_ingest >> task_dbt