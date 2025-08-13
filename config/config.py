import os
from dotenv import load_dotenv

load_dotenv()  # load from .env

DATABASE_TYPE = os.getenv("DATABASE_TYPE", "sqlite")

if DATABASE_TYPE == "sqlite":
    DATABASE_URL = f"sqlite:///{os.getenv('DATABASE_NAME', 'data/crop_advisory.db')}"

elif DATABASE_TYPE == "postgresql":
    user = os.getenv("POSTGRES_USER")
    password = os.getenv("POSTGRES_PASSWORD")
    host = os.getenv("POSTGRES_HOST", "localhost")
    port = os.getenv("POSTGRES_PORT", "5432")
    dbname = os.getenv("POSTGRES_DB")
    DATABASE_URL = f"postgresql://{user}:{password}@{host}:{port}/{dbname}"

# You can add elif blocks for MySQL or others later
else:
    raise ValueError(f"Unsupported DB type: {DATABASE_TYPE}")
