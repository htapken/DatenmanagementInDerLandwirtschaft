**Learning goal:** Handle coordinate systems confidently and compute areas correctly.

**Data:** `hof_hasetal.gpkg`.

## Tasks

1.  Load `hof_hasetal.gpkg` with GeoPandas. Print the coordinate system (EPSG code), number of objects, geometry type, extent and validity of all geometries.
2.  Compute the area of field 1 in EPSG:25832, EPSG:3035, EPSG:3857 and EPSG:4326 as well as geodetically (`pyproj.Geod`). Tabulate the results in ha and explain the deviations.
3.  Transform the point Osnabrück Cathedral (52.2799° N, 8.0472° E) to EPSG:25832 and compute its distance to the centroid of field 1 in metres. Which field is nearest to the point?
4.  Export the fields as GeoJSON (EPSG:4326) and as a Shapefile. Compare file sizes and column names with the GeoPackage and explain the differences.
5.  Create an invalid polygon (loop, "bow tie"), check `is_valid` and repair it with `make_valid`. What happens to the area?

## Hints

Mind the order of longitude/latitude for points. `to_crs` transforms whole GeoDataFrames. An area in degrees is not an area in hectares.

## Submission

Notebook with a table of the areas, an explanation of the deviations and a short comparison of the file formats.
