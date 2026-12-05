**Learning goal:** Search scenes, compute NDVI per field, mask clouds and produce a smoothed time series with key figures.

**Data:** Scene stack `szenen/s2_YYYYMMDD.tif` (26 scenes from March to July 2026, three bands each: red, NIR, SCL; scaling 10,000, offset 1,000; synthetic, winter wheat on all fields; 13 scenes contain a cloud with shadow).

**Part A (optional, online):** With `pystac-client`, search Sentinel-2 L2A scenes for the extent of the fields (April to July, cloud cover below 30 %) and read the bands `red`, `nir` and `scl` for field 1 with `rasterio.mask`.

## Tasks (part B)

1.  Read all scenes. Convert the pixel values to reflectance using offset and scaling and compute the NDVI.
2.  Compute per scene and field the mean NDVI over the valid pixels (exclude SCL classes 0, 1, 3, 8, 9, 10, 11) and the share of valid pixels.
3.  Use only observations with at least 80 % valid pixels. Count how many rows are dropped.
4.  Build a time series for field 1: interpolate to a daily grid and smooth with Savitzky-Golay (window 21, degree 3).
5.  Determine the maximum and its date, the first day with NDVI ≥ 0.5 and the day from which the NDVI falls below 0.5 again after the maximum.
6.  For the observation most affected by clouds, compare the NDVI without and with the mask.
7.  Determine the smoothed NDVI maximum for all twelve fields and save it (needed in exercise 10).

## Hints

Reflectance = (pixel value − offset) / scaling. `rasterio.features.geometry_mask` creates a field mask. Filter before you interpolate and smooth.

## Submission

Notebook with a time series chart, a table of the key figures and a comparison with and without the mask.
