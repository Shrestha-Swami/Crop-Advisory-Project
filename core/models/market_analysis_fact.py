from sqlalchemy import Column, Integer, Float, ForeignKey, String
from core.db.base import Base

class FactMarketAnalysis(Base):
    __tablename__ = "market_analysis_fact"

    market_fact_id = Column(Integer, primary_key=True, index=True)
    time_id = Column(Integer, ForeignKey("dim_time.time_id"), nullable=False)
    location_id = Column(Integer, ForeignKey("dim_location.location_id"), nullable=False)
    # mandi_id = Column(Integer, ForeignKey("dim_mandi.mandi_id"), nullable=True)   For future when have mandi_data also
    crop_id = Column(Integer, ForeignKey("dim_crop.crop_id"), nullable=False)
    mandi_name = Column(String(100), nullable=True)
    min_price = Column(Float)
    max_price = Column(Float)
    price = Column(Float)
