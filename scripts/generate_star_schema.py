import os
import pandas as pd
import yaml
from tqdm import tqdm

# --- CONFIG ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_PROCESSED_DIR = os.path.join(BASE_DIR, "../data/processed")
STAR_SCHEMA_DIR = os.path.join(BASE_DIR, "../data/star_schema")
YAML_MAPPING_FILE = os.path.join(BASE_DIR, "../core/schema/star_schema_mapping.yaml")
CHUNK_SIZE = 100_000  # Adjust chunk size to reduce memory usage

os.makedirs(STAR_SCHEMA_DIR, exist_ok=True)

# --- LOAD YAML MAPPING ---
with open(YAML_MAPPING_FILE, "r") as f:
    mapping = yaml.safe_load(f)

def generate_dimension(dim_name, conf):
    input_file = os.path.join(BASE_DIR, "../" + conf["file"])
    output_file = os.path.join(STAR_SCHEMA_DIR, conf.get("file", f"{dim_name}.csv"))

    if dim_name == "time_dim":
        min_year = conf.get("min_year", 2015)
        max_year = conf.get("max_year", 2025)
        months = [
            "January","February","March","April","May","June",
            "July","August","September","October","November","December"
        ]
        records = []
        for year in range(min_year, max_year + 1):
            for month_no, month_name in enumerate(months, start=1):
                month_start_date = pd.Timestamp(year=year, month=month_no, day=1)
                # Crop season assignment
                if month_no in [10,11,12,1,2,3]:
                    season = "Rabi"
                elif month_no in [6,7,8,9]:
                    season = "Kharif"
                else:
                    season = "Zaid"

                records.append({
                    conf.get("surrogate_key","time_id"): f"{year}{month_no:02d}",
                    "year": year,
                    "month_no": month_no,
                    "month_name": month_name,
                    "month_start_date": month_start_date,
                    "season": season
                })
        df = pd.DataFrame(records)
        df['month_name'] = df['month_name'].astype('category')
        df['season'] = df['season'].astype('category')
    else:
        df = pd.read_csv(input_file)
        # Add missing columns as NaN
        for col in conf.get("columns", []):
            if col not in df.columns:
                df[col] = pd.NA

    df.to_csv(output_file, index=False)
    print(f"[SUCCESS] Saved '{dim_name}' -> {output_file}")
    return df

def process_fact(fact_name, conf, dim_dfs):
    input_file = os.path.join(BASE_DIR, "../" + conf["file"])
    output_file = os.path.join(STAR_SCHEMA_DIR, conf.get("file", f"{fact_name}.csv"))

    reader = pd.read_csv(input_file, chunksize=CHUNK_SIZE)
    chunks = []
    for chunk in tqdm(reader, desc=f"Processing fact '{fact_name}'"):
        for dim_name, dim_conf in mapping["dimensions"].items():
            surrogate_key = dim_conf.get("surrogate_key", f"{dim_name}_id")
            right_cols = dim_conf.get("fact_columns", [])
            dim_df = dim_dfs[dim_name]

            join_cols = [col for col in right_cols if col in chunk.columns]
            if join_cols:
                try:
                    chunk = chunk.merge(
                        dim_df[[surrogate_key] + join_cols],
                        on=join_cols,
                        how="left"
                    )
                except Exception as e:
                    print(f"[WARN] Could not join {dim_name} to {fact_name}: {e}")
        chunks.append(chunk)
    df_fact = pd.concat(chunks, ignore_index=True)
    df_fact.to_csv(output_file, index=False)
    print(f"[SUCCESS] Saved '{fact_name}' -> {output_file}")

def main():
    dim_dfs = {}
    # Generate dimensions
    for dim_name, conf in mapping["dimensions"].items():
        df = generate_dimension(dim_name, conf)
        dim_dfs[dim_name] = df

    # Generate facts
    for fact_name, conf in mapping["facts"].items():
        process_fact(fact_name, conf, dim_dfs)

if __name__ == "__main__":
    main()
