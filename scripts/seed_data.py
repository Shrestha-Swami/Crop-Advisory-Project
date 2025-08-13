import sys
from pathlib import Path
import pandas as pd
from loguru import logger
from sqlalchemy.exc import SQLAlchemyError
from yaml import safe_load

# Add root to sys.path to resolve imports
sys.path.append(str(Path(__file__).resolve().parent.parent))

from core.db.database import SessionLocal

from core import models


class Seeder:
    def __init__(self, mapping_path: str = "core/schema/seed_mapping.yaml", data_dir: str = "data/star_schema"):
        self.mapping_path = Path(mapping_path)
        self.data_dir = Path(data_dir)
        self.session = SessionLocal()

    def load_mapping(self):
        if not self.mapping_path.exists():
            logger.error(f"Mapping YAML not found at {self.mapping_path}")
            raise FileNotFoundError(f"Mapping YAML not found at {self.mapping_path}")
        with open(self.mapping_path, "r", encoding="utf-8") as f:
            return safe_load(f)

    def run(self):
        logger.info("Starting seeding process...")
        mapping = self.load_mapping()
        seeded_tables = 0

        for table_name, table_info in mapping.get("tables", {}).items():
            model_name = table_info.get("model")
            source_file = table_info.get("source_file")

            model = getattr(models, model_name, None)
            if model is None:
                logger.warning(f"Model '{model_name}' not found. Skipping table '{table_name}'.")
                continue

            if source_file:
                csv_path = self.data_dir / source_file
                if not csv_path.exists():
                    logger.warning(f"Source file '{source_file}' not found for table '{table_name}'. Skipping.")
                    continue

                try:
                    df = pd.read_csv(csv_path)
                    df = df.where(pd.notnull(df), None)  # Convert NaNs to None for DB

                    records = [model(**row) for row in df.to_dict(orient="records")]
                    self.session.bulk_save_objects(records)
                    self.session.commit()

                    logger.success(f"Seeded {len(records)} rows into '{table_name}'.")
                    seeded_tables += 1
                except SQLAlchemyError as e:
                    logger.error(f"Database error while seeding '{table_name}': {e}")
                    self.session.rollback()
                except Exception as e:
                    logger.error(f"Error processing '{table_name}': {e}")
                    self.session.rollback()
            else:
                logger.info(f"No source file defined for '{table_name}'. Assuming pre-populated or runtime-managed.")

        logger.info(f"Seeding complete. {seeded_tables} table(s) seeded successfully.")
        self.session.close()


def main():
    try:
        seeder = Seeder()
        seeder.run()
    except Exception as e:
        logger.critical(f"Seeding failed: {e}")


if __name__ == "__main__":
    main()
