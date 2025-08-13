from sqlalchemy import Column, Integer, String, Float
from core.db.base import Base

class DimCrop(Base):
    __tablename__ = "dim_crop"  # match CSV filename/table name

    crop_id = Column(Integer, primary_key=True, index=True)
    crop = Column(String(100), nullable=False)             # use 'crop' as per CSV
    season = Column(String(30))
    temp_min_c = Column(Float)
    temp_max_c = Column(Float)
    rainfall_min_mm = Column(Float)
    rainfall_max_mm = Column(Float)
    soil_type = Column(String(50))
    pH_min = Column(Float)
    pH_max = Column(Float)
    water_req_liters_per_acre = Column(Float)
    growth_duration_days = Column(Integer)
    fertilizer_npk_ratio = Column(String(50))
    irrigation_method = Column(String(50))
