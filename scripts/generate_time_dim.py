import pandas as pd
import os

def generate_time_dimension(start_year=2000, end_year=2050):
    records = []

    for year in range(start_year, end_year + 1):
        for month in range(1, 13):
            month_str = f"{month:02d}"
            month_name = pd.to_datetime(f"{year}-{month_str}-01").strftime("%B")

            quarter = f"Q{((month - 1) // 3) + 1}"
            q_start = pd.to_datetime(f"{year}-{(3 * ((month - 1) // 3) + 1):02d}-01")
            q_end = (q_start + pd.DateOffset(months=3)) - pd.DateOffset(days=1)

            m_start = pd.to_datetime(f"{year}-{month_str}-01")
            m_end = (m_start + pd.DateOffset(months=1)) - pd.DateOffset(days=1)

            for day in pd.date_range(m_start, m_end):
                records.append({
                    "year": year,
                    "quarter": quarter,
                    "quarter_start_date": q_start.strftime("%Y-%m-%d"),
                    "quarter_end_date": q_end.strftime("%Y-%m-%d"),
                    "month": month_name,
                    "month_no": month,
                    "month_start_date": m_start.strftime("%Y-%m-%d"),
                    "month_end_date": m_end.strftime("%Y-%m-%d"),
                    "week_no": day.isocalendar().week,
                    "week_year": day.isocalendar().year,
                    "weekday": day.strftime("%A")
                })

    return pd.DataFrame(records)

if __name__ == "__main__":
    BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), '..'))
    OUTPUT_PATH = os.path.join(BASE_DIR, 'data', 'star_schema', 'time_dim.csv')

    df = generate_time_dimension()
    df.drop_duplicates(inplace=True)
    df.reset_index(drop=True, inplace=True)
    df.to_csv(OUTPUT_PATH, index=False)
    print(f"time_dim.csv generated at: {OUTPUT_PATH}")
