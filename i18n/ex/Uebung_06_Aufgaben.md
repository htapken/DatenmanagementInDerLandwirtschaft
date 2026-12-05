**Learning goal:** Aggregate weather data and compute agrometeorological indicators from it.

**Data:** `wetter_tag.csv` (Tmax, Tmin, precipitation, 122 days April to July 2026, synthetic), `wetter_stunden.csv` (hourly values, UTC) and `stationen.csv` (four stations). Optionally you can repeat the procedure with real DWD data, for example via Bright Sky or DWD Open Data.

## Tasks

1.  Load `wetter_tag.csv`. Compute daily means, growing degree days (base 5 °C) and the cumulative sum of growing degree days.
2.  Compute the reference evapotranspiration ET0 after Hargreaves (latitude 52.3° N) and the climatic water balance (CWB) per day and cumulative.
3.  Combine the values into monthly values (temperature, precipitation, ET0, degree days, CWB). Also give the sums for May to July.
4.  Count summer days (Tmax ≥ 25 °C), hot days (Tmax ≥ 30 °C), frost days (Tmin \< 0 °C) and dry days (precipitation \< 1 mm).
5.  Aggregate `wetter_stunden.csv` (UTC) to daily values and additionally form daily precipitation sums in the window 06 to 06 UTC. Explain the difference.
6.  Transfer the precipitation of four stations (`stationen.csv`) to the field with inverse distance weighting (exponent 2) and compare with the nearest station and the mean.

## Hints

Contributions to the growing degree days must not be negative. The formula for the extraterrestrial radiation is in the lecture notes (L 7). `resample("D")` works in the time zone of the index.

## Submission

Notebook with a monthly table, a chart of the cumulative water balance and a short interpretation.
