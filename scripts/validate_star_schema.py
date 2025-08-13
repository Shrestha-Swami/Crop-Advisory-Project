import os
import pandas as pd

star_schema_dir = "data/star_schema"  # update if different

def validate_csv(file_path):
    print(f"\nValidating {file_path} ...")
    df = pd.read_csv(file_path)

    print(f"Columns: {list(df.columns)}")
    print(f"Number of rows: {len(df)}")
    print(f"Number of duplicated rows: {df.duplicated().sum()}")
    print("Missing values per column:")
    print(df.isna().sum())

    # Check for surrogate key presence
    sk_cols = [col for col in df.columns if col.endswith("_id")]
    if sk_cols:
        print(f"Surrogate keys found: {sk_cols}")
    else:
        print("Warning: No surrogate keys found!")

def main():
    for fname in os.listdir(star_schema_dir):
        if fname.endswith(".csv"):
            validate_csv(os.path.join(star_schema_dir, fname))

if __name__ == "__main__":
    main()
