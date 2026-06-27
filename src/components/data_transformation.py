"""
Data Transformation Component

Responsibilities
----------------
1. Read validated dataset
2. Perform feature engineering
3. Train/Test split
4. Build preprocessing pipeline
5. Apply transformations
6. Handle class imbalance using SMOTE
7. Save transformed artifacts
8. Serialize preprocessor
"""

from __future__ import annotations

import os
import sys
import joblib
import numpy as np
import pandas as pd

from typing import Tuple

from sklearn.model_selection import train_test_split

from imblearn.over_sampling import SMOTE

from src.logger import logger
from src.exception import CustomException

from src.entity.config_entity import (
    DataTransformationConfig
)

from src.entity.artifact_entity import (
    DataTransformationArtifact,
    DataValidationArtifact,
    DataIngestionArtifact
)

from src.utils.preprocessing import (
    DataPreprocessor
)

from src.config.configuration_manager import (
    ConfigurationManager
)


class DataTransformation:
    """
    Enterprise-grade data transformation component.

    This component is responsible for:

    • Reading validated dataset
    • Feature Engineering
    • Encoding
    • Scaling
    • Train/Test Split
    • SMOTE
    • Saving artifacts
    """

    def __init__(
        self,
        config: DataTransformationConfig,
        ingestion_artifact: DataIngestionArtifact,
        validation_artifact: DataValidationArtifact,
    ):

        self.config = config

        self.ingestion_artifact = ingestion_artifact

        self.validation_artifact = validation_artifact

        configuration = ConfigurationManager()

        self.schema = configuration.schema

        logger.info(
            "DataTransformation initialized."
        )

    ####################################################################

    def read_data(self) -> pd.DataFrame:
        """
        Reads validated dataset.
        """

        logger.info(
            "Reading validated dataset..."
        )

        dataframe = pd.read_csv(
            self.ingestion_artifact.ingested_data_path
        )

        logger.info(
            f"Dataset Shape : {dataframe.shape}"
        )

        return dataframe

    ####################################################################

    def feature_engineering(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:

        logger.info(
            "Starting Feature Engineering..."
        )

        df = dataframe.copy()

        ##########################################################
        # Age Group
        ##########################################################

        df["AgeGroup"] = pd.cut(

            df["Age"],

            bins=[18, 25, 35, 45, 60],

            labels=[
                "Young",
                "EarlyCareer",
                "MidCareer",
                "Senior"
            ]

        )

        ##########################################################

        df["IncomePerYear"] = (
            df["MonthlyIncome"] * 12
        )

        ##########################################################

        df["YearsSincePromotionRatio"] = (

            df["YearsSinceLastPromotion"]

            /

            (df["TotalWorkingYears"] + 1)

        )

        ##########################################################

        df["CompanyLoyalty"] = (

            df["YearsAtCompany"]

            /

            (df["TotalWorkingYears"] + 1)

        )

        ##########################################################

        df["WorkLifeRisk"] = (

            df["OverTime"].map(
                {
                    "Yes": 1,
                    "No": 0,
                }
            )

            *

            (5 - df["JobSatisfaction"])

        )

        ##########################################################

        logger.info(
            "Feature Engineering Completed."
        )

        logger.info(
            f"New Shape : {df.shape}"
        )

        return df

    ####################################################################

    def read_data(self) -> pd.DataFrame:
        """
        Reads validated dataset.
        """

        logger.info(
            "Reading validated dataset..."
        )

        dataframe = pd.read_csv(
            self.ingestion_artifact.ingested_data_path
        )

        logger.info(
            f"Dataset Shape : {dataframe.shape}"
        )

        return dataframe
    
    ####################################################################


    # def split_features_target(self, df, target_column):
    #     X = df.drop(columns=[target_column])
    #     y = df[target_column]
    #     return X, y

    ####################################################################

    def feature_engineering(
        self,
        dataframe: pd.DataFrame,
    ) -> pd.DataFrame:

        logger.info(
            "Starting Feature Engineering..."
        )

        df = dataframe.copy()

        ##########################################################
        # Age Group
        ##########################################################

        df["AgeGroup"] = pd.cut(

            df["Age"],

            bins=[18, 25, 35, 45, 60],

            labels=[
                "Young",
                "EarlyCareer",
                "MidCareer",
                "Senior"
            ]

        )

        ##########################################################

        df["IncomePerYear"] = (
            df["MonthlyIncome"] * 12
        )

        ##########################################################

        df["YearsSincePromotionRatio"] = (

            df["YearsSinceLastPromotion"]

            /

            (df["TotalWorkingYears"] + 1)

        )

        ##########################################################

        df["CompanyLoyalty"] = (

            df["YearsAtCompany"]

            /

            (df["TotalWorkingYears"] + 1)

        )

        ##########################################################

        df["WorkLifeRisk"] = (

            df["OverTime"].map(
                {
                    "Yes": 1,
                    "No": 0,
                }
            )

            *

            (5 - df["JobSatisfaction"])

        )

        ##########################################################

        logger.info(
            "Feature Engineering Completed."
        )

        logger.info(
            f"New Shape : {df.shape}"
        )

        return df

    ####################################################################

    ####################################################################

    def apply_smote(
        self,
        X_train: np.ndarray,
        y_train: pd.Series,
    ) -> tuple[np.ndarray, np.ndarray]:
        """
        Apply SMOTE to handle class imbalance.
        """

        logger.info("=" * 70)
        logger.info("Applying SMOTE...")
        logger.info("=" * 70)

        logger.info(
            f"Before SMOTE : {np.bincount(y_train)}"
        )

        smote = SMOTE(
            sampling_strategy="auto",
            random_state=self.config.random_state,
            k_neighbors=5,
        )

        X_train_resampled, y_train_resampled = smote.fit_resample(
            X_train,
            y_train,
        )

        logger.info(
            f"After SMOTE : {np.bincount(y_train_resampled)}"
        )

        logger.info(
            f"Training Shape After SMOTE : {X_train_resampled.shape}"
        )

        return X_train_resampled, y_train_resampled

    ####################################################################

    def save_artifacts(
        self,
        X_train: np.ndarray,
        X_test: np.ndarray,
        y_train: np.ndarray,
        y_test: np.ndarray,
        preprocessor,
        feature_names: list[str],
    ) -> None:
        """
        Save transformation artifacts.
        """

        logger.info("=" * 70)
        logger.info("Saving Transformation Artifacts...")
        logger.info("=" * 70)

        os.makedirs(self.config.root_dir, exist_ok=True)

        train_array = np.c_[X_train, y_train]

        test_array = np.c_[X_test, y_test]

        np.save(
            self.config.transformed_train_path,
            train_array,
        )

        np.save(
            self.config.transformed_test_path,
            test_array,
        )

        joblib.dump(
            preprocessor,
            self.config.preprocessor_path,
        )

        joblib.dump(
            feature_names,
            self.config.feature_names_path,
        )

        pd.DataFrame(
            X_train,
            columns=feature_names,
        ).to_parquet(
            os.path.join(
                self.config.root_dir,
                "train_features.parquet",
            ),
            index=False,
        )

        pd.DataFrame(
            X_test,
            columns=feature_names,
        ).to_parquet(
            os.path.join(
                self.config.root_dir,
                "test_features.parquet",
            ),
            index=False,
        )

        logger.info("Artifacts Saved Successfully.")

    ####################################################################

    @staticmethod
    def get_feature_names(preprocessor) -> list[str]:
        """
        Extract transformed feature names from ColumnTransformer.
        """

        try:

            feature_names = list(
                preprocessor.get_feature_names_out()
            )

        except Exception:

            feature_names = [
                f"feature_{i}"
                for i in range(
                    preprocessor.transformers_[0][2].__len__()
                )
            ]

        return feature_names

    ####################################################################

    ####################################################################

    def initiate_data_transformation(
        self,
    ) -> DataTransformationArtifact:

        """
        Executes complete transformation pipeline.
        """

        try:

            logger.info("=" * 80)
            logger.info("DATA TRANSFORMATION STARTED")
            logger.info("=" * 80)

            ########################################################

            dataframe = self.read_data()

            ########################################################

            dataframe = self.feature_engineering(
                dataframe
            )

            ########################################################

            X, y = self.split_features_target(
                dataframe
            )

            ########################################################

            X_train, X_test, y_train, y_test = (

                self.train_test_split_data(
                    X,
                    y
                )

            )

            ########################################################

            (
                X_train,

                X_test,

                preprocessor,

            ) = self.preprocess_data(

                X_train,

                X_test,

            )

            ########################################################

            feature_names = (

                self.get_feature_names(
                    preprocessor
                )

            )

            ########################################################

            (
                X_train,

                y_train,

            ) = self.apply_smote(

                X_train,

                y_train,

            )

            ########################################################

            self.save_artifacts(

                X_train,

                X_test,

                y_train,

                y_test,

                preprocessor,

                feature_names,

            )

            ########################################################

            artifact = DataTransformationArtifact(

                transformed_train_path=self.config.transformed_train_path,

                transformed_test_path=self.config.transformed_test_path,

                preprocessor_path=self.config.preprocessor_path,

            )

            logger.info("=" * 80)
            logger.info("DATA TRANSFORMATION COMPLETED")
            logger.info("=" * 80)

            return artifact

        except Exception as e:

            raise CustomException(
                e,
                sys
            )