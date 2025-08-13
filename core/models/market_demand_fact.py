from sqlalchemy import Column, Integer, ForeignKey, Float
from core.db.base import Base

class FactMarketDemand(Base):
    __tablename__ = "fact_market_demand"

    market_demand_fact_id = Column(Integer, primary_key=True, index=True)
    crop_id = Column(Integer, ForeignKey("dim_crop.crop_id"))
    location_id = Column(Integer, ForeignKey("dim_location.location_id"))
    time_id = Column(Integer, ForeignKey("dim_time.time_id"))  # added time dimension FK
    demand_index = Column(Float)
    local_consumption_tonnes = Column(Float)
    export_volume_tonnes = Column(Float)
    import_volume_tonnes = Column(Float)
