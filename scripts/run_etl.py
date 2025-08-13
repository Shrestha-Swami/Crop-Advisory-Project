import os
import yaml
from core.etl.etl_processor import ETLProcessor

# Load schema mapping from YAML
with open("config/schema_mapping.yaml") as f:
    schema_mapping = yaml.safe_load(f)

etl = ETLProcessor("config/schema_mapping.yaml")

raw_data_dir = "data/raw"
processed_data_dir = "data/processed"

# Sort schema keys by length descending, so more specific keys get matched first
sorted_dataset_types = sorted(schema_mapping.keys(), key=len, reverse=True)

for filename in os.listdir(raw_data_dir):
    if not filename.endswith(".csv"):
        continue

    filepath = os.path.join(raw_data_dir, filename)
    fname_lower = filename.lower()

    matched_dataset_type = None
    for dataset_type in sorted_dataset_types:
        if dataset_type.lower() in fname_lower:
            matched_dataset_type = dataset_type
            break

    if matched_dataset_type:
        required_columns = list(schema_mapping[matched_dataset_type].get("required_fields", {}).keys())

        output_path = os.path.join(processed_data_dir, f"{matched_dataset_type}_cleaned.csv")

        print(f"Processing {filename} as {matched_dataset_type}")
        print(f"Required columns expected: {required_columns}")

        try:
            etl.process(filepath, output_path, matched_dataset_type, required_columns)
        except Exception as e:
            print(f"Failed processing '{filename}': {e}")
    else:
        print(f"No matching dataset type found for file: {filename}")
