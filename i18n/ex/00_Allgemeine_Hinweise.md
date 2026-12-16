Agricultural Systems Technology, 4th semester, Osnabrück University of Applied Sciences

## Example farm

All exercises use the fictitious "Hof Hasetal": 12 fields of 13.5 ha each near Osnabrück. All data are invented. The data are in the folder `daten` of this package, the environment (database, broker) in the folder `umgebung`.

## Workload and submission

About 6 hours per exercise per student. Work is done in groups of two, formed in week 1. Each group submits a Jupyter notebook (`.ipynb`) with executed cells, Markdown explanations and a short justification of your decisions. Attach SQL scripts as a text file. The notebook must run from top to bottom without errors. Both group members state their contributions.

## Grading (100 points per exercise and group)

| Criterion                                                                          | Points |
|------------------------------------------------------------------------------------|--------|
| Technical correctness of the results                                               | 50     |
| Traceability (comments, explanation, justification of decisions)                   | 20     |
| Reproducibility (runs top to bottom, no fixed paths, packages stated)              | 20     |
| Critical interpretation and limits                                                 | 10     |

## Tools

Python 3.12 with JupyterLab, pandas, numpy, matplotlib, geopandas, shapely, pyproj, rasterio, scipy, scikit-learn, pandera, paho-mqtt, psycopg, SQLAlchemy, fastapi and httpx. PostgreSQL 16 with PostGIS 3 and Mosquitto 2 via Docker Compose (`umgebung/docker-compose.yml`). A step-by-step setup guide is on the “Downloads” page under “Notes for programming beginners”.

## Schedule

The teaching period comprises 14 weeks. Besides the lecture (90 minutes) there is a separate exercise session of 90 minutes every week, independent of the lecture. The tasks are worked on week by week: release in week x, submission in week x+1, discussion in the exercise session of the following week. Work is done in groups of two.

| Exercise        | 1   | 2   | 3   | 4   | 5   | 6   | 7   | 8   | 9   | 10  |
|-----------------|-----|-----|-----|-----|-----|-----|-----|-----|-----|-----|
| Release in week | 2   | 3   | 4   | 5   | 6   | 7   | 9   | 10  | 11  | 13  |
| Due in week     | 3   | 4   | 5   | 6   | 7   | 8   | 10  | 11  | 12  | 14  |

In week 1 the groups form and the environment is set up. In weeks 8 and 12 there is no new release; the exercise session is used for discussion and questions.

## Order and overview

Exercise 1 creates the database, exercise 3 builds on it. The results of exercises 6 and 7 are reused in exercise 10.

| No. | Topic                                  | For L  |
|-----|----------------------------------------|--------|
| 1   | Data model, PostgreSQL, SQL            | 2      |
| 2   | Geodata, CRS, areas                    | 3      |
| 3   | PostGIS, intersection, spatial index   | 4      |
| 4   | ISO-XML, machine data                  | 5      |
| 5   | MQTT, time series                      | 6      |
| 6   | Weather, growing degree days, water balance | 7 |
| 7   | Sentinel-2, NDVI time series           | 8, 9   |
| 8   | Cleaning yield data                    | 10     |
| 9   | REST API, OGC, metadata                | 11     |
| 10  | Mini project: pipeline with model      | 12, 13 |
