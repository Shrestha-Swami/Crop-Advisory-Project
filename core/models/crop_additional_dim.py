from sqlalchemy import Column, Integer, String, Float
from core.db.base import Base

class DimCropAdditional(Base):
    __tablename__ = "dim_crop_additional"

    crop_extra_id = Column(Integer, primary_key=True, index=True)
    crop = Column(String(100), nullable=False)
    water_req_liters_per_acre = Column(Float)
    growth_duration_days = Column(Integer)
    fertilizer_npk_ratio = Column(String(50))
    irrigation_method = Column(String(50))
