# core/schema/schema_generator.py

import yaml
import os

class SchemaGenerator:
    def __init__(self, schema_folder: str):
        self.schema_folder = schema_folder
        self.schema_cache = {}

    def load_schema(self, schema_name: str) -> dict:
        """Load and return a specific YAML schema."""
        if schema_name in self.schema_cache:
            return self.schema_cache[schema_name]

        schema_path = os.path.join(self.schema_folder, f"{schema_name}.yaml")
        if not os.path.exists(schema_path):
            raise FileNotFoundError(f"Schema file not found: {schema_path}")

        with open(schema_path, "r") as f:
            schema = yaml.safe_load(f)
            self.schema_cache[schema_name] = schema
            return schema

    def get_columns_and_types(self, schema_name: str) -> dict:
        schema = self.load_schema(schema_name)
        return {
            col["name"]: col.get("type", "string")
            for col in schema.get("columns", [])
        }

    def get_required_columns(self, schema_name: str) -> list:
        schema = self.load_schema(schema_name)
        return [
            col["name"]
            for col in schema.get("columns", [])
            if col.get("required", False)
        ]

    def get_column_order(self, schema_name: str) -> list:
        schema = self.load_schema(schema_name)
        return [col["name"] for col in schema.get("columns", [])]
