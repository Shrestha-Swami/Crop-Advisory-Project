import pandas as pd
from core.db.database import SessionLocal
from core.models.location_dim import DimLocation

def seed_location_dim():
    session = SessionLocal()
    session.query(DimLocation).delete()

    df = pd.read_csv("data/star_schema/location_dim.csv")
    for _, row in df.iterrows():
        loc = DimLocation(
            location_id=row["location_id"],
            state=row["state"],
            district=row["district"]
        )
        session.add(loc)

    session.commit()
    session.close()
    print("Seeded location_dim successfully.")

if __name__ == "__main__":
    seed_location_dim()
