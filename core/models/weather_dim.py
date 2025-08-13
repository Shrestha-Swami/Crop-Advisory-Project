from sqlalchemy import Column, Integer, String, Float
from core.db.base import Base

class DimWeather(Base):
    __tablename__ = "dim_weather"

    weather_id = Column(Integer, primary_key=True, index=True)
    state = Column(String(50), nullable=False)
    district = Column(String(50), nullable=False)
    year = Column(Integer)
    month = Column(Integer)
    avg_temp_c = Column(Float)
    rainfall_mm = Column(Float)
