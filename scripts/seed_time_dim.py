# scripts/seed_time_dim.py

from datetime import datetime, timedelta
from core.db.database import SessionLocal
from core.models.time_dim import DimTime
import calendar

def generate_time_dimension(start_year=2000, end_year=2030):
    session = SessionLocal()
    session.query(DimTime).delete()  # Clear old data

    current_date = datetime(start_year, 1, 1)
    end_date = datetime(end_year, 12, 31)

    while current_date <= end_date:
        year = current_date.year
        month = current_date.month
        day = current_date.day
        week_no = int(current_date.strftime("%U"))
        week_year = int(current_date.strftime("%Y"))

        quarter = (month - 1) // 3 + 1
        quarter_start_month = (quarter - 1) * 3 + 1
        quarter_start = datetime(year, quarter_start_month, 1)
        quarter_end_month = quarter_start_month + 2
        last_day_qtr = calendar.monthrange(year, quarter_end_month)[1]
        quarter_end = datetime(year, quarter_end_month, last_day_qtr)

        month_start = datetime(year, month, 1)
        last_day_month = calendar.monthrange(year, month)[1]
        month_end = datetime(year, month, last_day_month)

        weekday = current_date.strftime("%A")  # weekday of this specific day

        time_dim = DimTime(
            year=year,
            quarter=f"Q{quarter}",
            quarter_start_date=quarter_start,
            quarter_end_date=quarter_end,
            month=current_date.strftime("%B"),
            month_no=month,
            month_start_date=month_start,
            month_end_date=month_end,
            week_no=week_no,
            week_year=week_year,
            weekday=weekday
        )

        session.add(time_dim)
        current_date += timedelta(days=1)

    session.commit()
    session.close()
    print("DimTime table seeded with distinct time rows.")


if __name__ == "__main__":
    generate_time_dimension()
