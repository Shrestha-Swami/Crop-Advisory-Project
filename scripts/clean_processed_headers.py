import os
import pandas as pd

PROCESSED_DIR = "data/processed"

def clean_headers():
    for filename in os.listdir(PROCESSED_DIR):
        if filename.endswith(".csv"):
            file_path = os.path.join(PROCESSED_DIR, filename)
            try:
                df = pd.read_csv(file_path)
                original_columns = df.columns.tolist()
                cleaned_columns = [col.strip() for col in original_columns]
                df.columns = cleaned_columns
                df.to_csv(file_path, index=False)
                print(f"Cleaned headers in: {filename}")
            except Exception as e:
                print(f"Failed to process {filename}: {e}")

if __name__ == "__main__":
    print("Cleaning headers in processed CSV files...")
    clean_headers()
    print("All headers cleaned.")
