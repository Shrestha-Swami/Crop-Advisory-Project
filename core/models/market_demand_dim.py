from sqlalchemy import Column, Integer, String, Float
from core.db.base import Base

class DimMarket(Base):
    __tablename__ = "dim_market_demand"

    market_demand_id = Column(Integer, primary_key=True, index=True)
    year = Column(Integer)
    season = Column(String(30))
    state = Column(String(50))
    district = Column(String(50))
    crop = Column(String(100))
    mode_of_farming = Column(String(50))
    demand_index = Column(Float)
    local_consumption_tonnes = Column(Float)
    export_volume_tonnes = Column(Float)
    import_volume_tonnes = Column(Float)
    price_trend = Column(String(50))
