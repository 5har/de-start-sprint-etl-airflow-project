from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.bash import BashOperator
from airflow.utils.dates import days_ago 

default_args = {
    'owner': 'airflow',  # Здесь указывается логин разработчика. По умолчанию это airflow 
    'concurrency': 1,  # Максимальное количество единовременно работающих запусков задач
    'retries': 3,  # Количество перезапусков в случае падения DAG Run
    'retry_delay': timedelta(seconds=10),  # Время, через которое попытка запуска DAG повторится
} 

with DAG(
        dag_id='sample_bash_operator',
        default_args=default_args,
        start_date=days_ago(2),
        max_active_runs=1,  # Количество одновременно работающих DAG Run
        catchup=False,  # Подсказываем Airflow, что выполнять DAG за предыдущие дни не нужно
        schedule_interval='@once',
        tags=['BashOperator', "Yandex", "DE_Study"]  # Это новый аргумент — набор тегов. Подробнее о нём дальше
) as dag:
    echo_date_task = BashOperator(
        task_id='echo_date',
        bash_command='date',
    )
    go2sleep_task = BashOperator(
        task_id='go2sleep',
        bash_command='sleep 5',
    )

    wakeup_task = BashOperator(
        task_id='wake_up',
        bash_command='echo good morning',
    )

    wakeup_task >> go2sleep_task >> echo_date_task
