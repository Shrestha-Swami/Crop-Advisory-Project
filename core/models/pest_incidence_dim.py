from sqlalchemy import Column, Integer, String, Float
from core.db.base import Base

class DimPest(Base):
    __tablename__ = "dim_pest_incidence"

    pest_id = Column(Integer, primary_key=True, index=True)
    year = Column(Integer)
    season = Column(String(30))
    state = Column(String(50))
    district = Column(String(50))
    crop = Column(String(100))
    avg_temp_c = Column(Float)
    avg_rainfall_mm = Column(Float)
    avg_humidity_percent = Column(Float)
    pest_type = Column(String(50))
    pest_incidence_level = Column(String(10))
