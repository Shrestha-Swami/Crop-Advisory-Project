from sqlalchemy import Column, Integer, String
from core.db.base import Base

class DimLocation(Base):
    __tablename__ = "dim_location"

    location_id = Column(Integer, primary_key=True, index=True)
    state = Column(String(50), nullable=False)
    district = Column(String(50), nullable=False)
