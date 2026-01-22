import streamlit as st
import duckdb
import pandas as pd

# Page config
st.set_page_config(page_title="Spotify Dashboard", layout="wide")

# Connect to the database
con = duckdb.connect('my_spotify_warehouse.db', read_only=True)

# Fetch data using SQL
df = con.execute("""
    SELECT 
        artist,
        track_name,
        duration_minutes,
        played_at
    FROM stg_spotify_tracks
    ORDER BY played_at DESC
""").df()

con.close()

# Title and header
st.title("Spotify Listening Dashboard")
st.markdown("Monitor your recently played tracks from the automated pipeline.")

# KPI metrics
col1, col2, col3 = st.columns(3)
col1.metric("Total Tracks", len(df))
col2.metric("Unique Artists", df['artist'].nunique())
col3.metric("Avg Duration (mins)", round(df['duration_minutes'].mean(), 2))

st.divider()

# Charts & analysis
col_left, col_right = st.columns(2)

with col_left:
    st.subheader("Top Artists")
    # Count how many times each artist appears
    top_artists = df['artist'].value_counts().head(5)
    st.bar_chart(top_artists)

with col_right:
    st.subheader("Duration Distribution")
    st.line_chart(df['duration_minutes'])

# Raw data table
st.divider()
st.subheader("Recent Tracks Data")
st.dataframe(df)