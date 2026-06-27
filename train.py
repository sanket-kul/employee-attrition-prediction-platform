from src.logger import logger

from src.pipeline.training_pipeline import (
    TrainingPipeline
)


def main():

    logger.info("Launching Training Pipeline...")

    pipeline = TrainingPipeline()

    pipeline.start()

    logger.info("Training Finished Successfully.")


if __name__ == "__main__":

    main()