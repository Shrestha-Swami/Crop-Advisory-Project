import os
import pandas as pd
import difflib
import yaml

class StarSchemaGenerator:
    def __init__(self, mapping_file, output_dir):
        self.mapping_file = mapping_file
        self.output_dir = output_dir
        os.makedirs(self.output_dir, exist_ok=True)
        self.load_mapping()

    def load_mapping(self):
        with open(self.mapping_file, 'r', encoding='utf-8') as f:
            self.mapping = yaml.safe_load(f)

    def fuzzy_match_columns(self, actual_cols, expected_cols):
        """Map actual CSV columns to expected columns using fuzzy matching."""
        col_map = {}
        normalized_actual = {col.lower().replace(" ", "_"): col for col in actual_cols}
        for exp in expected_cols:
            normalized_exp = exp.lower().replace(" ", "_")
            best_match = difflib.get_close_matches(normalized_exp, normalized_actual.keys(), n=1, cutoff=0.6)
            if best_match:
                col_map[normalized_actual[best_match[0]]] = exp
            else:
                print(f"[WARN] Column '{exp}' not found in CSV, will add as NaN")
        return col_map

    def cast_columns(self, df, column_types):
        """Cast columns to the types defined in YAML column_types."""
        for col, dtype in column_types.items():
            if col in df.columns:
                # Map string to pandas dtype
                if dtype in ["pl.Utf8", "str"]:
                    df[col] = df[col].astype(str)
                elif dtype in ["pl.Int32", "int"]:
                    df[col] = pd.to_numeric(df[col], errors='coerce').astype("Int32")
                elif dtype in ["pl.Float32", "float"]:
                    df[col] = pd.to_numeric(df[col], errors='coerce').astype("float32")
        return df

    def process_table(self, table_name, config):
        src_file = config['source_file']  # Use YAML path as-is
        if not os.path.exists(src_file):
            print(f"[ERROR] File not found: {src_file}")
            return

        print(f"Generating table '{table_name}' from {src_file}")
        df = pd.read_csv(src_file)

        # Expected columns from YAML
        expected_cols = list(config['columns'].keys()) if isinstance(config['columns'], dict) else config['columns']
        # Map actual columns to expected columns
        col_map = self.fuzzy_match_columns(df.columns, expected_cols)
        df = df.rename(columns=col_map)

        # Add missing columns as NaN
        for col in expected_cols:
            if col not in df.columns:
                df[col] = pd.NA

        # Reorder columns
        df = df[expected_cols]

        # Cast columns to correct types
        if "column_types" in config:
            df = self.cast_columns(df, config["column_types"])

        # Save CSV to output
        out_file = os.path.join(self.output_dir, f"{table_name}.csv")
        df.to_csv(out_file, index=False)
        print(f"[SUCCESS] Saved '{table_name}' -> {out_file}")

    def run(self):
        # Process all dimensions
        for dim_name, dim_conf in self.mapping.get('dimensions', {}).items():
            self.process_table(dim_name, dim_conf)
        # Process all facts
        for fact_name, fact_conf in self.mapping.get('facts', {}).items():
            self.process_table(fact_name, fact_conf)

if __name__ == "__main__":
    generator = StarSchemaGenerator(
        mapping_file="./core/schema/star_schema_mapping.yaml",
        output_dir="./data/star_schema"
    )
    generator.run()
