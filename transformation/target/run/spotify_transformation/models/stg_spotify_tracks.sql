
  
  create view "my_spotify_warehouse"."main"."stg_spotify_tracks__dbt_tmp" as (
    WITH raw_source AS (
    SELECT * FROM raw_recently_played
),

final AS (
    SELECT
        track_id,
        track_name,
        artist,
        album,
        -- Convert milliseconds to minutes for easier reading
        duration_ms / 60000.0 AS duration_minutes,
        popularity,
        -- Make sure the date format is clean
        CAST(played_at AS TIMESTAMP) AS played_at
    FROM raw_source
)

SELECT * FROM final
  );
