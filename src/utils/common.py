import os
import yaml


def read_yaml(path: str):

    with open(path, "r") as file:
        return yaml.safe_load(file)


def create_directories(paths):

    for path in paths:
        os.makedirs(path, exist_ok=True)