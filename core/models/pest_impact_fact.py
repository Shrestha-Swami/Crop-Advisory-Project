from sqlalchemy import Column, Integer, String, ForeignKey
from core.db.base import Base

class FactPestImpact(Base):
    __tablename__ = "pest_impact_fact"

    pest_fact_id = Column(Integer, primary_key=True, index=True)

    time_id = Column(Integer, ForeignKey("dim_time.time_id"), nullable=False)
    location_id = Column(Integer, ForeignKey("dim_location.location_id"), nullable=False)

    common_pests = Column(String(200))
    control_methods = Column(String(300))
    prevention_steps = Column(String(300))

