"""
validation.py

Utility functions used across
Data Validation component.

Author: Sanket Kulkarni
"""

from __future__ import annotations

import json
from pathlib import Path

import pandas as pd


class ValidationUtils:
    """
    Collection of reusable validation methods.
    """

    @staticmethod
    def check_missing_values(df: pd.DataFrame) -> dict:
        """
        Returns missing values count.

        Returns
        -------
        dict
        """

        return df.isnull().sum().to_dict()

    ############################################################

    @staticmethod
    def check_duplicate_rows(df: pd.DataFrame) -> int:
        """
        Number of duplicate rows.
        """

        return int(df.duplicated().sum())

    ############################################################

    @staticmethod
    def check_column_presence(
        dataframe: pd.DataFrame,
        expected_columns: list
    ) -> tuple:

        missing = [
            col
            for col in expected_columns
            if col not in dataframe.columns
        ]

        extra = [
            col
            for col in dataframe.columns
            if col not in expected_columns
        ]

        return missing, extra

    ############################################################

    @staticmethod
    def validate_target_column(
        dataframe: pd.DataFrame,
        target_column: str
    ) -> bool:

        return target_column in dataframe.columns

    ############################################################

    @staticmethod
    def check_dataframe_empty(
        dataframe: pd.DataFrame
    ) -> bool:

        return dataframe.empty

    ############################################################

    @staticmethod
    def save_validation_report(
        report: dict,
        output_path: str
    ):

        Path(output_path).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(output_path, "w") as file:

            json.dump(
                report,
                file,
                indent=4
            )

    ############################################################

    @staticmethod
    def write_validation_status(
        status: bool,
        output_path: str
    ):

        Path(output_path).parent.mkdir(
            parents=True,
            exist_ok=True
        )

        with open(output_path, "w") as file:

            if status:
                file.write("VALID")
            else:
                file.write("INVALID")