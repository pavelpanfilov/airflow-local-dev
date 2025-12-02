from datetime import datetime
from airflow import DAG
from airflow.providers.standard.operators.bash import BashOperator

with DAG(
    dag_id="my_test",
    start_date=datetime(2023, 1, 1),  # Use a past date
    schedule="*/1 * * * *",           # Every minute
    catchup=False,
) as dag:

    print_date = BashOperator(
        task_id="print_date",
        bash_command="date",
    )

    print_hello = BashOperator(
        task_id="print_hello",
        bash_command='echo "Hello from Airflow 3.x!"',
    )

    print_date >> print_hello
