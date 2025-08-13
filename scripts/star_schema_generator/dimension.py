# scripts/star_schema_generator/dimension.py
import polars as pl
import os

class Dimension:
    def __init__(self, name, config, output_dir):
        self.name = name
        self.config = config
        self.output_dir = output_dir
        self.file_path = config.get("source_file")  # aligned with your YAML
        self.surrogate_key = config.get("surrogate_key")
        self.column_types = config.get("column_types", {})

    def load(self):
        # Load CSV
        df = pl.read_csv(self.file_path)

        # Apply column types if defined
        if self.column_types:
            for col, dtype in self.column_types.items():
                if col in df.columns:
                    df = df.with_columns(df[col].cast(dtype))

        # Ensure surrogate key is unique
        if self.surrogate_key in df.columns:
            df = df.drop(self.surrogate_key)
        df = df.with_row_count(self.surrogate_key, offset=1)

        # Reorder columns to put surrogate key first
        cols = [self.surrogate_key] + [c for c in df.columns if c != self.surrogate_key]
        df = df.select(cols)

        # Save dimension CSV
        output_path = os.path.join(self.output_dir, f"{self.name}.csv")
        df.write_csv(output_path)

        print(f"Dimension {self.name} saved to {output_path}")
        return df
