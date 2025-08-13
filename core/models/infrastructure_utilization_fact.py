from sqlalchemy import Column, Integer, Float, ForeignKey, String
from core.db.base import Base

class FactInfrastructureUtilization(Base):
    __tablename__ = "infrastructure_utilization_fact"

    infra_fact_id = Column(Integer, primary_key=True, index=True)

    time_id = Column(Integer, ForeignKey("dim_time.time_id"), nullable=False)
    location_id = Column(Integer, ForeignKey("dim_location.location_id"), nullable=False)

    mandi_distance_km = Column(Float)
    transport_rating = Column(Float)
    transport_category = Column(String(50))
    storage_availability = Column(String(50))
    storage_availability_tonnes = Column(Float)

