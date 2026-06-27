"""
Reusable preprocessing utilities.

Author:
Sanket Kulkarni
"""

from __future__ import annotations

from typing import List, Tuple

import joblib
import pandas as pd

from sklearn.compose import ColumnTransformer
from sklearn.pipeline import Pipeline

from sklearn.preprocessing import (
    OneHotEncoder,
    StandardScaler
)

from sklearn.impute import (
    SimpleImputer
)


class DataPreprocessor:
    """
    Builds reusable sklearn preprocessing pipeline.
    """

    def __init__(
        self,
        numerical_columns: List[str],
        categorical_columns: List[str],
    ):

        self.numerical_columns = numerical_columns
        self.categorical_columns = categorical_columns

    #################################################################

    def build_pipeline(
        self
    ) -> ColumnTransformer:

        numerical_pipeline = Pipeline(
            steps=[

                (
                    "imputer",
                    SimpleImputer(
                        strategy="median"
                    ),
                ),

                (
                    "scaler",
                    StandardScaler(),
                ),

            ]
        )

        categorical_pipeline = Pipeline(
            steps=[

                (
                    "imputer",
                    SimpleImputer(
                        strategy="most_frequent"
                    ),
                ),

                (
                    "encoder",
                    OneHotEncoder(
                        handle_unknown="ignore",
                        sparse_output=False,
                    ),
                ),

            ]
        )

        preprocessor = ColumnTransformer(

            transformers=[

                (
                    "num",
                    numerical_pipeline,
                    self.numerical_columns,
                ),

                (
                    "cat",
                    categorical_pipeline,
                    self.categorical_columns,
                ),

            ],

            remainder="drop",

        )

        return preprocessor

    #################################################################

    @staticmethod
    def fit_transform(
        preprocessor: ColumnTransformer,
        train_df: pd.DataFrame,
        test_df: pd.DataFrame,
    ) -> Tuple:

        x_train = preprocessor.fit_transform(
            train_df
        )

        x_test = preprocessor.transform(
            test_df
        )

        return x_train, x_test

    #################################################################

    @staticmethod
    def save_preprocessor(
        preprocessor: ColumnTransformer,
        output_path: str,
    ):

        joblib.dump(
            preprocessor,
            output_path,
        )