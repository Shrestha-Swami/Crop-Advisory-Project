# core/utils/time_utils.py

from datetime import date
from sqlalchemy.orm import Session
from core.models.time_dim import DimTime


def get_time_id(session: Session, year: int, month: int = None, day: int = None):
    """
    Returns the time_id from dim_time for a given year, and optionally month/day.
    
    If only year → returns first time_id of that year
    If year + month → returns first time_id of that month
    If year + month + day → returns exact match
    Returns None if not found
    """
    try:
        if year and month and day:
            # Exact daily match
            target_date = date(year, month, day)
            result = session.query(DimTime).filter(DimTime.month_start_date <= target_date,
                                                   DimTime.month_end_date >= target_date).order_by(DimTime.time_id).first()

        elif year and month:
            # First day of month
            result = session.query(DimTime).filter(
                DimTime.year == year,
                DimTime.month_no == month
            ).order_by(DimTime.month_start_date.asc()).first()

        elif year:
            # First day of year
            result = session.query(DimTime).filter(
                DimTime.year == year
            ).order_by(DimTime.month_start_date.asc()).first()

        else:
            return None

        return result.time_id if result else None

    except Exception as e:
        # Handle malformed input or date issues
        print(f"Time ID fetch error: {e}")
        return None
