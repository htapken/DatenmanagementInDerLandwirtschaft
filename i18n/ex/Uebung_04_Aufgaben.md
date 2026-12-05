**Learning goal:** Read task data in ISO-XML format, georeference a machine log and check it for plausibility.

**Data:** `TASKDATA.XML` (12 fields, 12 tasks) and `protokoll_schlag3.csv` (fertiliser spreader, target 120 kg N/ha, simplified time log).

## Tasks

1.  Read `TASKDATA.XML` with `xml.etree.ElementTree`. Build a GeoDataFrame from the `PFD` elements (field, area according to the file, polygon from the `PNT` points, EPSG:4326). Compare the area stated in the file with the area computed from the geometry (in EPSG:25832).
2.  Link the tasks (`TSK`) to the fields via the field reference.
3.  Load `protokoll_schlag3.csv`, convert it to a GeoDataFrame and project it to EPSG:25832.
4.  Check plausibility: do all points lie within the field? How long is the task? How long is the distance driven (without turns), and does the speed computed from distance and time match the logged one? How many tracks were driven?
5.  Compute the total amount applied, the share of points with more than 10 % deviation from the target, and the coverage (distance × working width 24 m / field area).
6.  Show the application rate as a track map (points coloured by amount, with the field outline).

## Hints

In ISO-XML the latitude is in `C` and the longitude in `D`. You recognise turns by large jumps between consecutive points.

## Submission

Notebook with a table of the checks, track map and a short assessment of the log.
