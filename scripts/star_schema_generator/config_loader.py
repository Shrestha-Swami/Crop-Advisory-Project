# scripts/star_schema_generator/config_loader.py
import yaml
import os

class ConfigLoader:
    def __init__(self, config_path):
        self.config_path = config_path
        if not os.path.exists(self.config_path):
            raise FileNotFoundError(f"Config file not found: {self.config_path}")

    def load(self):
        with open(self.config_path, "r", encoding="utf-8") as f:
            config = yaml.safe_load(f)
        return config
