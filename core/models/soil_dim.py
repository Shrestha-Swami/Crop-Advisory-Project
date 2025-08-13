from sqlalchemy import Column, Integer, String, Float
from core.db.base import Base

class DimSoil(Base):
    __tablename__ = "dim_soil"

    soil_id = Column(Integer, primary_key=True, index=True)
    state = Column(String(50), nullable=False)
    district = Column(String(50), nullable=False)
    soil_type = Column(String(50))
    soil_texture = Column(String(50))
    pH_min = Column(Float)
    pH_max = Column(Float)
    organic_matter_min = Column(Float)
    organic_matter_max = Column(Float)
    nitrogen_min = Column(Float)
    nitrogen_max = Column(Float)
    phosphorus_min = Column(Float)
    phosphorus_max = Column(Float)
    potassium_min = Column(Float)
    potassium_max = Column(Float)
    moisture_min = Column(Float)
    moisture_max = Column(Float)
