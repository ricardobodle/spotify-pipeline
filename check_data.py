import duckdb

# Connect to the database file in the same folder
con = duckdb.connect('my_spotify_warehouse.db')

# Select from the clean view that dbt created
print("--- Data from dbt View ---")
print(con.execute("SELECT * FROM stg_spotify_tracks").df())