from datetime import timedelta
from airflow import DAG
from airflow.operators.python_operator import python_operator
from airflow.utils.dates import days_ago
from datetime import datetime

from twitter import run_twitter_etl

default_args - {
    'owner':'airflow',
    'depends_on_past': False,
    'start_date': datetime(2020,11,8),
    'email':['airflow@example.com'],
    'email_on_fail': False,
    'email_on_rety': False,
    'retries': 1,
    'retry_delay':timedelta(minutes=1)

}

dag = DAG(
'twitter_dag',
default_args = default_args,
description = 'TWITTER_DATA_ETL'
)

run_etl = python_operator(
    task_id = 'complete_twitter_etl',
    python_callable = run_twitter_etl,
    dag = dag,
)

run_etl