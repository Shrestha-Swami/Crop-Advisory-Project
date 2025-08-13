from sqlalchemy import Column, Integer, String, Float
from core.db.base import Base

class DimInfrastructure(Base):
    __tablename__ = "dim_infrastructure"

    infra_id = Column(Integer, primary_key=True, index=True)
    year = Column(Integer)
    season = Column(String(30))
    state = Column(String(50))
    district = Column(String(50))
    crop = Column(String(100))
    mandi_distance_km = Column(Float)
    transport_rating = Column(Float)
    transport_category = Column(String(50))
    storage_availability = Column(String(50))
    storage_availability_tonnes = Column(Float)
