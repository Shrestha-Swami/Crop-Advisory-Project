import os
import pandas as pd
from sqlalchemy import create_engine

# Path to your star schema CSV folder
STAR_SCHEMA_DIR = "data/star_schema"

# Your database URL — update as needed
# For SQLite (local file)
DB_URL = "sqlite:///data/crop_advisory.db"

# For PostgreSQL example (adjust with your credentials):
# DB_URL = "postgresql+psycopg2://user:password@localhost:5432/crop_advisory_db"

engine = create_engine(DB_URL)

def load_csv_to_db(csv_path, table_name):
    print(f"Loading {csv_path} into table '{table_name}'...")
    df = pd.read_csv(csv_path)
    df.to_sql(table_name, engine, if_exists='replace', index=False)
    print(f"Loaded {len(df)} rows into '{table_name}'.\n")

def main():
    for fname in os.listdir(STAR_SCHEMA_DIR):
        if fname.endswith(".csv"):
            table_name = os.path.splitext(fname)[0]
            csv_path = os.path.join(STAR_SCHEMA_DIR, fname)
            load_csv_to_db(csv_path, table_name)

if __name__ == "__main__":
    main()
