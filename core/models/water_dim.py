from sqlalchemy import Column, Integer, String, Float
from core.db.base import Base

class DimWater(Base):
    __tablename__ = "dim_water"

    water_id = Column(Integer, primary_key=True, index=True)
    year = Column(Integer)
    season = Column(String(30))
    state = Column(String(50))
    district = Column(String(50))
    crop = Column(String(100))
    groundwater_level_m = Column(Float)
    canal_availability_percent = Column(Float)
    irrigation_method_used = Column(String(50))
    available_water_mcm = Column(Float)
