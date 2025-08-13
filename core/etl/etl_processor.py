import pandas as pd
from core.schema.schema_mapper import SchemaMapper
from core.transform.validator import DataValidator

class ETLProcessor:
    def __init__(self, mapping_file):
        self.mapper = SchemaMapper(mapping_file)

    def process(self, input_path, output_path, dataset_type, required_columns):
        df = pd.read_csv(input_path)

        # Standardize columns
        df = self.mapper.standardize_columns(df, dataset_type)

        print(f"Processing {input_path} as {dataset_type}")
        print(f"Columns before standardization: {list(df.columns)}")
        df = self.mapper.standardize_columns(df, dataset_type)
        print(f"Columns after standardization: {list(df.columns)}")
        print(f"Required columns expected: {required_columns}")


        # Validate and clean using required columns
        validator = DataValidator(required_columns)
        df_clean = validator.validate_and_clean(df)

        df_clean.to_csv(output_path, index=False)
        print(f"Processed: {input_path} → {output_path}")

