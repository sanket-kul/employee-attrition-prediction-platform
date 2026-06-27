"""
Database Utility

Supports PostgreSQL connection.
CSV loading is also supported by
DataIngestion component.
"""

from sqlalchemy import create_engine
import pandas as pd


class Database:

    def __init__(
        self,
        username: str,
        password: str,
        host: str,
        database: str,
        port: int = 5432,
    ):

        self.connection_string = (
            f"postgresql://{username}:{password}@"
            f"{host}:{port}/{database}"
        )

    def read_table(self, table_name: str) -> pd.DataFrame:

        engine = create_engine(self.connection_string)

        query = f"SELECT * FROM {table_name}"

        df = pd.read_sql(query, engine)

        engine.dispose()

        return df