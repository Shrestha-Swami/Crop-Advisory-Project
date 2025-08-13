import pandas as pd
import os

# Read from processed, save to star_schema
processed_folder = 'data/processed'
star_schema_folder = 'data/star_schema'
location_dim_path = os.path.join(star_schema_folder, 'location_dim.csv')

# Files to extract state-district from
files_to_check = [
    'soil_data_cleaned.csv',
    'weather_data_cleaned.csv',
    'water_availability_irrigation_2015_2025_cleaned.csv',
    'market_demand_buyer_preferences_2015_2025_cleaned.csv',
    'pest_incidence_weather_correlation_2015_2025_cleaned.csv',
    'market_infrastructure_2020_2025_cleaned.csv',
    'production_data_cleaned.csv',
]

all_locations = []

for filename in files_to_check:
    filepath = os.path.join(processed_folder, filename)
    if os.path.exists(filepath):
        df = pd.read_csv(filepath)
        if 'state' in df.columns and 'district' in df.columns:
            subset = df[['state', 'district']].drop_duplicates()
            all_locations.append(subset)
        else:
            print(f"Skipping {filename} - no state/district columns found.")
    else:
        print(f"File not found: {filename}")

if all_locations:
    location_df = pd.concat(all_locations).drop_duplicates().reset_index(drop=True)
    location_df.insert(0, 'location_id', range(1, len(location_df) + 1))
    os.makedirs(star_schema_folder, exist_ok=True)
    location_df.to_csv(location_dim_path, index=False)
    print(f"Generated location_dim.csv with {len(location_df)} unique state/district pairs in star_schema folder.")
else:
    print("No location data found in the provided files.")
