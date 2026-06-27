from dataclasses import dataclass


@dataclass(frozen=True)
class DataIngestionConfig:

    root_dir: str

    raw_data_path: str

    ingested_data_path: str


@dataclass(frozen=True)
class DataValidationConfig:

    root_dir: str

    status_file: str


@dataclass(frozen=True)
class DataTransformationConfig:
    """
    Configuration for Data Transformation Component.
    """

    root_dir: str

    transformed_train_path: str

    transformed_test_path: str

    preprocessor_path: str

    feature_names_path: str

    random_state: int

    test_size: float


@dataclass(frozen=True)
class ModelTrainerConfig:

    root_dir: str

    trained_model_path: str