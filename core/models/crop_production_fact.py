from sqlalchemy import Column, Integer, ForeignKey, Numeric
from core.db.base import Base

class FactCropProduction(Base):
    __tablename__ = "fact_crop_production"

    id = Column(Integer, primary_key=True, index=True)

    crop_id = Column(Integer, ForeignKey("dim_crop.crop_id"), nullable=False)
    crop_additional_id = Column(Integer, ForeignKey("dim_crop_additional.crop_extra_id"), nullable=True)
    time_id = Column(Integer, ForeignKey("dim_time.time_id"), nullable=False)

    location_id = Column(Integer, ForeignKey("dim_location.location_id"), nullable=False)
    soil_id = Column(Integer, ForeignKey("dim_soil.soil_id"), nullable=True)
    weather_id = Column(Integer, ForeignKey("dim_weather.weather_id"), nullable=True)
    water_id = Column(Integer, ForeignKey("dim_water.water_id"), nullable=True)
    market_id = Column(Integer, ForeignKey("dim_market_demand.market_demand_id"), nullable=True)
    pest_id = Column(Integer, ForeignKey("dim_pest_incidence.pest_id"), nullable=True)
    infrastructure_id = Column(Integer, ForeignKey("dim_infrastructure.infra_id"), nullable=True)
    farming_mode_id = Column(Integer, ForeignKey("farming_mode_dim.farming_mode_id"), nullable=True)


    area_hectares = Column(Numeric(10, 2), nullable=True)
    production_tonnes = Column(Numeric(10, 2), nullable=True)
    yield_tonnes_per_hectare = Column(Numeric(10, 2), nullable=True)
