# core/models/pest_weather_advisory_fact.py

from sqlalchemy import Column, Integer, ForeignKey, Float, String, Text
from core.db.base import Base

class PestWeatherAdvisoryFact(Base):
    __tablename__ = "fact_pest_weather_advisory"

    id = Column(Integer, primary_key=True, index=True)

    pest_id = Column(Integer, ForeignKey("dim_pest_incidence.pest_id"), nullable=False)
    weather_id = Column(Integer, ForeignKey("dim_weather.weather_id"), nullable=False)
    location_id = Column(Integer, ForeignKey("dim_location.location_id"), nullable=False)
    time_id = Column(Integer, ForeignKey("dim_time.time_id"), nullable=False)

    pest_risk_score = Column(Float, nullable=True)           # Numerical score estimating pest risk
    weather_risk_factor = Column(Float, nullable=True)       # Influence of weather on pest risk
    advisory_recommendation = Column(Text, nullable=True)    # Textual advisory for pest control
    control_method = Column(String(100), nullable=True)      # Recommended control method(s)
    prevention_steps = Column(Text, nullable=True)           # Preventive measures description

    # Add other relevant metrics or flags as needed
