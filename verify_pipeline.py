import duckdb
import pandas as pd

# Connect to the database
con = duckdb.connect('my_spotify_warehouse.db')

# Check the raw data
print("--- RAW DATA (From Ingestion) ---")
print(con.execute("SELECT track_name, ingested_at FROM raw_recently_played LIMIT 3").df())

print("\n")

# Check the Transformed Data
print("--- CLEAN DATA (From dbt) ---")
print(con.execute("""
    SELECT 
        track_name, 
        artist, 
        duration_minutes, 
        played_at 
    FROM stg_spotify_tracks 
    LIMIT 3
""").df())