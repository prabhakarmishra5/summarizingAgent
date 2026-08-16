import os
from urllib.parse import quote_plus

from dotenv import load_dotenv
import psycopg2

load_dotenv()

def main():
    username = os.getenv("POSTGRESQL_USERNAME")
    password = os.getenv("POSTGRESQL_PASSWORD")
    host = os.getenv("POSTGRESQL_HOST")
    port = os.getenv("POSTGRESQL_PORT")
    dbname = os.getenv("POSTGRESQL_DBNAME")
    sqlmode = os.getenv("POSTGRESQL_SSLMODE")

    if not username:
        raise ValueError("POSTGRESQL_USERNAME is not set")
    if not password:
        raise ValueError("POSTGRESQL_PASSWORD is not set")
    if not host:
        raise ValueError("POSTGRESQL_HOST is not set")
    if not port:
        raise ValueError("POSTGRESQL_PORT is not set")
    if not dbname:
        raise ValueError("POSTGRESQL_DBNAME is not set")
    if not sqlmode:
        raise ValueError("POSTGRESQL_SSLMODE is not set")

    conn = psycopg2.connect(f'postgres://{username}:{password}@{host}:{port}/{dbname}?sslmode={sqlmode}')
    query_sql = 'SELECT VERSION()'
    cur = conn.cursor()
    cur.execute(query_sql)

    version = cur.fetchone()[0]
    print(version)


if __name__ == "__main__":
    main()