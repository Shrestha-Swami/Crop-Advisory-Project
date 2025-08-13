import yaml
import pandas as pd

class SchemaMapper:
    def __init__(self, mapping_file):
        with open(mapping_file, "r") as file:
            self.mappings = yaml.safe_load(file)

    def standardize_columns(self, df: pd.DataFrame, dataset_type: str) -> pd.DataFrame:
        dataset_mapping = self.mappings.get(dataset_type, {})
        field_map = dataset_mapping.get("fields", {})

        new_columns = {}
        for standard_col, aliases in field_map.items():
            for alias in aliases:
                for col in df.columns:
                    if col.strip().lower() == alias.strip().lower():
                        new_columns[col] = standard_col
                        break

        df = df.rename(columns=new_columns)
        return df

    def get_required_columns(self, dataset_type: str) -> list:
        dataset_mapping = self.mappings.get(dataset_type, {})
        required_fields_dict = dataset_mapping.get("required_fields", {})
        # The keys of required_fields dict are standardized field names
        return list(required_fields_dict.keys())
