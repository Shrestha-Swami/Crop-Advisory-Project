# core/models/fact_crop_advisory.py

from sqlalchemy import Column, Integer, ForeignKey, String, Float, Text
from core.db.base import Base

class FactCropAdvisory(Base):
    __tablename__ = "fact_crop_advisory"

    id = Column(Integer, primary_key=True, index=True)

    crop_id = Column(Integer, ForeignKey("dim_crop.crop_id"), nullable=False)
    location_id = Column(Integer, ForeignKey("dim_location.location_id"), nullable=False)
    soil_id = Column(Integer, ForeignKey("dim_soil.soil_id"), nullable=True)
    weather_id = Column(Integer, ForeignKey("dim_weather.weather_id"), nullable=True)
    market_id = Column(Integer, ForeignKey("dim_market.market_id"), nullable=True)
    water_id = Column(Integer, ForeignKey("dim_water.water_id"), nullable=True)
    pest_id = Column(Integer, ForeignKey("dim_pest.pest_id"), nullable=True)
    infrastructure_id = Column(Integer, ForeignKey("dim_infrastructure.infra_id"), nullable=True)
    time_id = Column(Integer, ForeignKey("dim_time.time_id"), nullable=True)

    # Advisory specific columns:
    recommended_area_hectares = Column(Float, nullable=True)  # Suggested cultivation area
    expected_yield_tonnes = Column(Float, nullable=True)      # Expected yield from advisory
    risk_level = Column(String(20), nullable=True)            # e.g. "Low", "Medium", "High"
    pest_risk_score = Column(Float, nullable=True)            # Score indicating pest risk
    water_sufficiency_score = Column(Float, nullable=True)    # Water availability advisory score
    advisory_notes = Column(Text, nullable=True)              # Any textual advice or instructions

    # Add other advisory metrics or flags as needed
