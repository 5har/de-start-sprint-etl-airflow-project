import psycopg
from repository.shop_api_postgres_repository import ShopAPIPostgresRepository


class ShopAPITestPostgresRepository(ShopAPIPostgresRepository):
    def __init__(self): #переписываем параметр conn_info
        self.conn_info = {
            'user': 'airflow',
            'password': 'airflow',
            'dbname': 'airflow',
            'host': 'localhost',
            'port': 5432,
            'autocommit': True
        }

    def create_test_db(self):
        with psycopg.connect(**self.conn_info) as conn:
            dbid = uuid.uuid1()
            self.dbid = "aftest_" + str(dbid).replace("-", "_")
            conn.execute("CREATE DATABASE " + str(self.dbid))
            print("dbid is", dbid)
            self.conn_info["dbname"] = self.dbid

    def prepare_data (repo, scripts =[]):
        for script in scripts:
            script = 'test_data/' + script
            query = read_sql_query(script)
            repo.execute_postgres_query(**{'query': query, 'params': []}) 