from pathlib import Path

from src.utils.common import read_yaml


class Configuration:

    def __init__(self):

        self.config = read_yaml(Path("config/config.yaml"))

        self.params = read_yaml(Path("config/params.yaml"))

        self.schema = read_yaml(Path("config/schema.yaml"))