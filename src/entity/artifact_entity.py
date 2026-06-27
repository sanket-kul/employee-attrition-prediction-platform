"""
artifact_entity.py

Contains artifact dataclasses exchanged between
pipeline components.

Each component returns an Artifact object instead
of raw variables, making the pipeline modular,
testable and production-ready.
"""

from dataclasses import dataclass


# ==========================================================
# Data Ingestion
# ==========================================================

@dataclass(frozen=True)
class DataIngestionArtifact:
    """
    Output of Data Ingestion.
    """

    raw_data_path: str
    ingested_data_path: str


# ==========================================================
# Data Validation
# ==========================================================

@dataclass(frozen=True)
class DataValidationArtifact:
    """
    Output of Data Validation.
    """

    validation_status: bool
    validation_report_path: str
    status_file_path: str


# ==========================================================
# Data Transformation
# ==========================================================

@dataclass(frozen=True)
class DataTransformationArtifact:
    """
    Output of Data Transformation.
    """

    transformed_train_path: str
    transformed_test_path: str
    preprocessor_path: str


# ==========================================================
# Model Trainer
# ==========================================================

@dataclass(frozen=True)
class ModelTrainerArtifact:
    """
    Output of Model Training.
    """

    model_path: str
    model_name: str
    train_f1: float
    test_f1: float
    train_auc: float
    test_auc: float


# ==========================================================
# Model Evaluation
# ==========================================================

@dataclass(frozen=True)
class ModelEvaluationArtifact:
    """
    Output of Model Evaluation.
    """

    is_model_accepted: bool
    best_model_path: str
    roc_auc: float
    f1_score: float


# ==========================================================
# Prediction
# ==========================================================

@dataclass(frozen=True)
class PredictionArtifact:
    """
    Output of Prediction Pipeline.
    """

    prediction: int
    probability: float