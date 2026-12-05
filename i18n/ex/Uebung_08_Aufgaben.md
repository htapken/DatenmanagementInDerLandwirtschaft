**Learning goal:** Clean an error-prone yield data set with documented rules, demonstrate the effect and produce a yield map.

**Data:** `ertrag_schlag1.csv` (3,748 points, winter wheat, harvest on 5 August 2026, synthetic, with built-in errors) and `hof_hasetal.gpkg`.

## Tasks

1.  Check the data set for missing values, duplicate timestamps and temporal order.
2.  Compute for every point the distance to the field boundary (EPSG:25832, metres).
3.  Develop cleaning rules for standstill (v \< 1 km/h), edge zone (under 15 m), value range (0 to 200 dt/ha) and statistical outliers (3 × IQR). Apply them one after another and count how many points each rule removes.
4.  Compare mean, median and standard deviation before and after cleaning as well as edge zone against interior.
5.  Create a 10 m grid (cell mean) from the cleaned points. State the number of cells, cells with data, share of NoData and the mean number of points per cell. Explain the NoData cells.
6.  Check the raw and the cleaned data set with `pandera` and produce a quality report as a JSON file.
7.  Bonus: Replace the edge distance with a negative buffer of the field geometry and compare the number of points.

## Hints

The position is in `rechtswert` and `hochwert` (EPSG:25832). The grid can be built with integer division of the coordinates by the cell size. Never overwrite raw data.

## Submission

Notebook with a rule log (points removed per rule), before-and-after comparison, yield map and report.
