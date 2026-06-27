"""
Data Validation Component

Validates:
1. Empty dataset
2. Schema
3. Missing values
4. Duplicate rows
5. Target column
5. Generates validation report

Author: Sanket Kulkarni
"""

from __future__ import annotations

import os
import json
import sys

import pandas as pd

from src.logger import logger
from src.exception import CustomException

from src.entity.config_entity import DataValidationConfig
from src.entity.artifact_entity import DataIngestionArtifact

from src.utils.validation import ValidationUtils
from src.config.configuration import Configuration


class DataValidation:
    """
    Production-ready Data Validation Component.
    """

    def __init__(
        self,
        config: DataValidationConfig,
        ingestion_artifact: DataIngestionArtifact,
    ):

        self.config = config
        self.ingestion_artifact = ingestion_artifact

        configuration = Configuration()

        self.schema = configuration.schema

    ##################################################################

    def read_data(self) -> pd.DataFrame:
        """
        Reads ingested dataset.
        """

        logger.info("Reading ingested dataset...")

        dataframe = pd.read_csv(
            self.ingestion_artifact.ingested_data_path
        )

        logger.info(
            f"Dataset Loaded : {dataframe.shape}"
        )

        return dataframe

    ##################################################################

    def validate_dataset(self) -> bool:

        dataframe = self.read_data()

        validation_report = {}

        ############################################################

        logger.info("Checking Empty Dataset...")

        validation_report["empty_dataset"] = (
            ValidationUtils.check_dataframe_empty(dataframe)
        )

        ############################################################

        logger.info("Checking Missing Values...")

        validation_report["missing_values"] = (
            ValidationUtils.check_missing_values(dataframe)
        )

        ############################################################

        logger.info("Checking Duplicate Rows...")

        validation_report["duplicate_rows"] = (
            ValidationUtils.check_duplicate_rows(dataframe)
        )

        ############################################################

        logger.info("Checking Target Column...")

        validation_report["target_present"] = (
            ValidationUtils.validate_target_column(
                dataframe,
                self.schema["TARGET_COLUMN"],
            )
        )

        ############################################################

        logger.info("Checking Column Schema...")

        expected_columns = []

        expected_columns.extend(
            self.schema["NUMERICAL_COLUMNS"]
        )

        expected_columns.extend(
            self.schema["CATEGORICAL_COLUMNS"]
        )

        expected_columns.append(
            self.schema["TARGET_COLUMN"]
        )

        expected_columns.extend(
            self.schema["DROP_COLUMNS"]
        )

        missing_columns, extra_columns = (
            ValidationUtils.check_column_presence(
                dataframe,
                expected_columns,
            )
        )

        validation_report["missing_columns"] = (
            missing_columns
        )

        validation_report["extra_columns"] = (
            extra_columns
        )

        ############################################################

        is_valid = True

        if validation_report["empty_dataset"]:
            is_valid = False

        if not validation_report["target_present"]:
            is_valid = False

        if len(missing_columns) > 0:
            is_valid = False

        ############################################################

        report_path = os.path.join(
            self.config.root_dir,
            "validation_report.json",
        )

        ValidationUtils.save_validation_report(
            validation_report,
            report_path,
        )

        ValidationUtils.write_validation_status(
            is_valid,
            self.config.status_file,
        )

        logger.info(
            "Validation Report Saved."
        )

        return is_valid

    ##################################################################

    def initiate_data_validation(self):

        try:

            logger.info("=" * 70)
            logger.info("DATA VALIDATION STARTED")
            logger.info("=" * 70)

            validation_status = (
                self.validate_dataset()
            )

            logger.info(
                f"Validation Status : {validation_status}"
            )

            logger.info("=" * 70)
            logger.info("DATA VALIDATION COMPLETED")
            logger.info("=" * 70)

            return validation_status

        except Exception as e:

            raise CustomException(
                e,
                sys
            )