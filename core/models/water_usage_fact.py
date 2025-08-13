from sqlalchemy import Column, Integer, Float, ForeignKey, String
from core.db.base import Base

class FactWaterUsage(Base):
    __tablename__ = "water_usage_fact"

    water_usage_fact_id = Column(Integer, primary_key=True, index=True)

    time_id = Column(Integer, ForeignKey("dim_time.time_id"), nullable=False)
    location_id = Column(Integer, ForeignKey("dim_location.location_id"), nullable=False)

    groundwater_level_m = Column(Float)
    canal_availability_percent = Column(Float)
    irrigation_method_used = Column(String(50))
    available_water_mcm = Column(Float)

