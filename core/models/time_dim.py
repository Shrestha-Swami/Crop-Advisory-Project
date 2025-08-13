# core/models/time_dim.py

from sqlalchemy import Column, Integer, String, Date
from core.db.base import Base

class DimTime(Base):
    __tablename__ = "dim_time"

    time_id = Column(Integer, primary_key=True, index=True)

    year = Column(Integer, nullable=False)
    quarter = Column(String(10), nullable=True)
    quarter_start_date = Column(Date, nullable=True)
    quarter_end_date = Column(Date, nullable=True)

    month = Column(String(20), nullable=True)
    month_no = Column(Integer, nullable=True)
    month_start_date = Column(Date, nullable=True)
    month_end_date = Column(Date, nullable=True)

    week_no = Column(Integer, nullable=True)
    week_year = Column(Integer, nullable=True)
    weekday = Column(String(15), nullable=True)
