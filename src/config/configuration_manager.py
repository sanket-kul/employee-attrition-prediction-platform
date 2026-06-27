import os

from src.config.configuration import Configuration

from src.entity.config_entity import (
    DataIngestionConfig,
    DataValidationConfig,
    DataTransformationConfig,
    ModelTrainerConfig
)

from src.utils.common import create_directories


class ConfigurationManager(Configuration):

    def __init__(self):

        super().__init__()

        create_directories([self.config["artifacts_root"]])

    def get_data_ingestion_config(self):

        config = self.config["data_ingestion"]

        create_directories([config["root_dir"]])

        return DataIngestionConfig(
            root_dir=config["root_dir"],
            raw_data_path=config["raw_data_path"],
            ingested_data_path=config["ingested_data_path"]
        )

    def get_data_validation_config(self):

        config = self.config["data_validation"]

        create_directories([config["root_dir"]])

        return DataValidationConfig(
            root_dir=config["root_dir"],
            status_file=config["status_file"]
        )

        ##############################################################

    def get_data_transformation_config(
        self,
    ) -> DataTransformationConfig:

        config = self.config["data_transformation"]

        return DataTransformationConfig(

            root_dir=config["root_dir"],

            transformed_train_path=config[
                "transformed_train_path"
            ],

            transformed_test_path=config[
                "transformed_test_path"
            ],

            preprocessor_path=config[
                "preprocessor_path"
            ],

            feature_names_path=config[
                "feature_names_path"
            ],

            random_state=config[
                "random_state"
            ],

            test_size=config[
                "test_size"
            ],
        )

    def get_model_trainer_config(self):

        config = self.config["model_trainer"]

        create_directories([config["root_dir"]])

        return ModelTrainerConfig(
            root_dir=config["root_dir"],
            trained_model_path=config["trained_model_path"]
        )