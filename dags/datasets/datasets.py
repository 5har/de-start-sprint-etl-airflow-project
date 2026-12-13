from airflow.datasets import Dataset

order_log_dataset = Dataset(
                "postgres://playground_etl_20261102_13c20edb7a.cdm.f_order")

activity_log_dataset = Dataset(
                "postgres://playground_etl_20261102_13c20edb7a.cdm.f_activity") 

customer_dataset = Dataset (
                "postgres://playground_etl_20261102_13c20edb7a.cdm.d_customer") 

customer_research_dataset = Dataset (
                "postgres://playground_etl_20261102_13c20edb7a.cdm.f_customer_research") 