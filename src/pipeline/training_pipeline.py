"""
Training Pipeline

Runs complete ML workflow.

Author:
Sanket Kulkarni
"""

from src.logger import logger

from src.entity.artifact_entity import (
    DataValidationArtifact,
)

from src.config.configuration_manager import (
    ConfigurationManager
)

from src.components.data_ingestion import (
    DataIngestion
)

from src.components.data_validation import (
    DataValidation
)

from src.components.data_transformation import (
    DataTransformation,
)


class TrainingPipeline:

    """
    Executes complete training pipeline.
    """

    def __init__(self):

        self.config = ConfigurationManager()

    ###########################################################

    def start(self):

        logger.info("=" * 80)
        logger.info("TRAINING PIPELINE STARTED")
        logger.info("=" * 80)

        #######################################################
        # Data Ingestion
        #######################################################

        logger.info("Stage 1 : Data Ingestion")

        ingestion_config = (
            self.config.get_data_ingestion_config()
        )

        ingestion = DataIngestion(
            ingestion_config
        )

        ingestion_artifact = (
            ingestion.initiate_data_ingestion()
        )

        logger.info(
            "[SUCCESS] Data Ingestion Completed"
        )

        #######################################################
        # Data Validation
        #######################################################

        logger.info("Stage 2 : Data Validation")

        validation_config = (
            self.config.get_data_validation_config()
        )

        validation = DataValidation(
            validation_config,
            ingestion_artifact
        )

        validation_status = (
            validation.initiate_data_validation()
        )

        if not validation_status:

            raise Exception(
                "Dataset Validation Failed."
            )

        logger.info(
            "[SUCCESS] Data Validation Completed"
        )

        #######################################################
        # Stage 3
        #######################################################

        logger.info(
            "Stage 3 : Data Transformation"
        )

        transformation_config = (

            self.config.get_data_transformation_config()

        )

        validation_artifact = DataValidationArtifact(

            validation_status=True,

            validation_report_path="artifacts/data_validation/validation_report.json",

            status_file_path="artifacts/data_validation/validation_status.txt",

        )

        transformation = DataTransformation(

            transformation_config,

            ingestion_artifact,

            validation_artifact,

        )

        transformation_artifact = (

            transformation.initiate_data_transformation()

        )

        logger.info(
            "[SUCCESS] Data Transformation Completed"
        )

        #######################################################

        logger.info("=" * 80)
        logger.info("PIPELINE COMPLETED")
        logger.info("=" * 80)