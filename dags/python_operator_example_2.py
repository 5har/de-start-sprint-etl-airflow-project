from datetime import datetime, timedelta

from airflow import DAG
from airflow.operators.python import PythonOperator  # Импортируем оператор

default_args = {
    'owner': 'airflow',
    'concurrency': 1,
    'retries': 2,
    'retry_delay': timedelta(seconds=5),
    'catchup': False,
}


def print_dagrun(**kwargs):  # Метод для вывода информации на экран
    dag_run = kwargs['dag_run']  # Подберите нужный ключ 
    print('dagrun is: ', dag_run)


with DAG('python_operator_example_2',
         default_args=default_args,
         start_date=datetime(2024, 1, 1),
         max_active_runs=1,
         tags=["Yandex", "DE_Study"],
         schedule_interval="@once",  # Гарантируем, что будет создан только один DAG Run c заданной датой 
    ) as dag:
    
    dagrun_task = PythonOperator(task_id='dagrun_task',
                                 python_callable=print_dagrun,
                                 op_kwargs={}, # Передайте аргументы в op_kwargs
                                 provide_context=True )

    dagrun_task
