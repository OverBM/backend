import os
import pyodbc
from contextlib import contextmanager
from typing import Iterator

LOCAL_DSN = (
    "DRIVER={ODBC Driver 17 for SQL Server};"
    "SERVER=J301-31;"
    "DATABASE=Persona;"
    "Trusted_Connection=yes;"
)

DSN = os.environ.get('DATABASE_DSN', LOCAL_DSN)


@contextmanager
def get_connection() -> Iterator[pyodbc.Connection]:
    conn = pyodbc.connect(DSN, autocommit=False)
    try:
        yield conn
    finally:
        conn.close()
