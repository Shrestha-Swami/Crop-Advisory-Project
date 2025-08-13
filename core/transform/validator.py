# core/transform/validator.py

import pandas as pd

class DataValidator:
    def __init__(self, required_columns: list):
        self.required_columns = required_columns

    def validate_and_clean(self, df: pd.DataFrame) -> pd.DataFrame:
        missing = [col for col in self.required_columns if col not in df.columns]
        if missing:
            raise ValueError(f"Missing columns: {missing}")
        
        # Drop rows with any required field missing
        df = df.dropna(subset=self.required_columns)
        
        # Strip strings and convert to lowercase for all object/string columns
        for col in df.select_dtypes(include=['object']).columns:
            df[col] = df[col].astype(str).str.strip().str.lower()

        return df
