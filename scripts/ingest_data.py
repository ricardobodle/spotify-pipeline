import duckdb
import json
import pandas as pd
import os
from datetime import datetime

# Path Configuration
script_dir = os.path.dirname(os.path.abspath(__file__))
project_root = os.path.dirname(script_dir)
file_path = os.path.join(project_root, 'data', 'raw_tracks.json')
db_path = os.path.join(project_root, 'my_spotify_warehouse.db')

# Setup: Initialize DuckDB connection
con = duckdb.connect(db_path)

# Extract: Load raw JSON data
print(f"Reading data from: {file_path}")

try:
    with open(file_path, 'r') as f:
        raw_data = json.load(f)
except FileNotFoundError:
    print(f"Error: File not found at {file_path}")
    print("Ensure the 'data' directory exists in the project root.")
    exit()

# Transform: Flatten JSON structure
tracks = []
for item in raw_data['items']:
    track = item['track']
    played_at = item.get('played_at', datetime.now().isoformat())

    tracks.append({
        'track_id': track['id'],
        'track_name': track['name'],
        'artist': track['artists'][0]['name'],
        'album': track['album']['name'],
        'popularity': track['popularity'],
        'duration_ms': track['duration_ms'],  # <--- THIS WAS MISSING!
        'played_at': played_at,
        'ingested_at': datetime.now()
    })

# Convert directly to DataFrame
df = pd.DataFrame(tracks)

# Load: Write to Data Warehouse
con.execute("CREATE OR REPLACE TABLE raw_recently_played AS SELECT * FROM df")

print(f"Success. {len(df)} rows inserted into DuckDB.")

# Verify: Inspect loaded data
print("--- Current Data in Warehouse ---")
result = con.execute("SELECT * FROM raw_recently_played").df()
print(result)