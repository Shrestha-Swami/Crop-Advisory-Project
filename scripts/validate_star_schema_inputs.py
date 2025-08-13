import yaml
import pandas as pd
from pathlib import Path
from collections import defaultdict

SCHEMA_FILE = Path("core/schema/star_schema_mapping.yaml")
PROCESSED_DIR = Path("data/processed")

def load_yaml_schema(path):
    with open(path, "r") as f:
        return yaml.safe_load(f)

def check_fact_column_dependencies(schema, processed_dir):
    errors = defaultdict(list)

    for fact_name, fact_info in schema.get("facts", {}).items():
        source_file = fact_info["source_file"]
        fact_path = processed_dir / source_file

        if not fact_path.exists():
            errors[fact_name].append(f"❌ Source file not found: {source_file}")
            continue

        df = pd.read_csv(fact_path)
        df_cols = set(df.columns.str.lower())

        print(f"\nChecking fact table: {fact_name} — ({source_file})")

        # 1. Dimension joins
        for dim_name, ref in fact_info.get("dimension_references", {}).items():
            join_on = ref.get("join_on", {})
            required_fact_cols = {v.lower() for v in join_on.values()}

            missing_cols = required_fact_cols - df_cols
            if missing_cols:
                errors[fact_name].append(f"❌ Missing columns for join with `{dim_name}`: {sorted(missing_cols)}")
            else:
                print(f"Join columns for {dim_name} are present.")

        # 2. Fact measures
        columns = fact_info.get("columns", {})
        fact_measures = {v.lower() for v in columns.values()}
        missing_measures = fact_measures - df_cols
        if missing_measures:
            errors[fact_name].append(f"❌ Missing fact measure columns: {sorted(missing_measures)}")
        else:
            print(f"All fact measures present.")

    return errors


def main():
    schema = load_yaml_schema(SCHEMA_FILE)
    errors = check_fact_column_dependencies(schema, PROCESSED_DIR)

    print("\n" + "="*60)
    if not errors:
        print("All fact files have required columns for dimension joins and measures.")
    else:
        print("Issues found:")
        for fact, msgs in errors.items():
            print(f"\n❗ Fact: {fact}")
            for msg in msgs:
                print("   - " + msg)

if __name__ == "__main__":
    main()
