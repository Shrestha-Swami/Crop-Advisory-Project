from sqlalchemy import Column, Integer, String
from core.db.base import Base

class DimFarmingMode(Base):
    __tablename__ = "farming_mode_dim"

    farming_mode_id = Column(Integer, primary_key=True, index=True)
    mode_of_farming = Column(String(50), nullable=False, unique=True)
