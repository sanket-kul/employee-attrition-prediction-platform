import os
import shutil

import pandas as pd

from src.logger import logger
from src.exception import CustomException

from src.entity.artifact_entity import (
    DataIngestionArtifact
)

from src.entity.config_entity import (
    DataIngestionConfig
)

from src.utils.database import Database


class DataIngestion:

    """
    Handles

    • CSV ingestion

    • PostgreSQL ingestion

    • Artifact creation
    """

    def __init__(
        self,
        config: DataIngestionConfig
    ):

        self.config = config

    ##################################################

    def from_csv(self) -> pd.DataFrame:

        logger.info("Reading dataset from CSV...")

        df = pd.read_csv(self.config.raw_data_path)

        logger.info(f"Dataset Loaded Successfully")
        logger.info(f"Shape : {df.shape}")

        return df

    ##################################################

    def from_postgres(
        self,
        username,
        password,
        host,
        database,
        table
    ):

        logger.info(
            "Reading PostgreSQL..."
        )

        db = Database(
            username,
            password,
            host,
            database
        )

        df = db.read_table(table)

        logger.info(
            "Data Retrieved."
        )

        return df

    ##################################################

    def save_dataset(
        self,
        dataframe: pd.DataFrame
    ):

        os.makedirs(
            os.path.dirname(
                self.config.ingested_data_path
            ),
            exist_ok=True
        )

        logger.info(
            f"Saving dataset to {self.config.ingested_data_path}"
        )

        dataframe.to_csv(
            self.config.ingested_data_path,
            index=False
        )

        logger.info("Dataset Saved Successfully")

    ##################################################

    def initiate_data_ingestion(
        self,
        source="csv",
        **kwargs
    ) -> DataIngestionArtifact:

        try:

            logger.info(
                "Starting Data Ingestion..."
            )

            if source == "csv":

                df = self.from_csv()

            elif source == "postgres":

                df = self.from_postgres(
                    **kwargs
                )

            else:

                raise Exception(
                    "Unknown Source."
                )

            self.save_dataset(df)

            artifact = DataIngestionArtifact(

                raw_data_path=self.config.raw_data_path,

                ingested_data_path=self.config.ingested_data_path

            )

            logger.info(
                "Data Ingestion Completed."
            )

            return artifact

        except Exception as e:

            raise CustomException(
                e,
                __import__("sys")
            )