**Learning goal:** Build a reproducible, idempotent pipeline that combines weather, satellite and field data into features, validates a yield model and delivers a forecast with a report.

**Scenario:** Winter wheat on all twelve fields of Hof Hasetal, season 2026. Working time: one week (project task, functions from exercises 6 and 7 are reused). Inputs: `wetter_tag.csv` (exercise 6), the scene stack `szenen/*.tif` (exercise 7), `bodenpunkte.csv`, `hof_hasetal.gpkg` and `historie.csv` (10 years, 12 fields, 120 rows with NDVI maximum, growing degree days and water balance from May to July, soil points and yield).

## Tasks

1.  **Bronze:** Copy the input files unchanged to `data/bronze`. An existing file with the same hash is not overwritten.
2.  **Silver:** Compute from the weather the growing degree days and the climatic water balance for May to July 2026 and from the scenes (with cloud mask, share of valid pixels at least 80 %, smoothing) the NDVI maximum per field. Add the soil points and save the feature table as a Parquet file.
3.  **Gold:** Validate three models (mean, linear regression, random forest) on the history with grouping by field (`GroupKFold`, 5 folds). Train the models on the whole history and forecast the yields 2026. Check how far the 2026 features deviate from the history (z-value of the mean against mean and standard deviation of the history).
4.  **Idempotency:** Run the pipeline twice. Nothing may be recomputed in the second run.
5.  **Report:** Write the model metrics (RMSE, R²) and the note on extrapolation to a JSON file.
6.  **Interpretation:** Compare the forecasts with the history. Which models are credible, which warning signs do you recognise?

## Hints

Reuse functions from exercises 6 and 7. Give paths relative to the project folder. Also report what you could not check.

## Submission

Pipeline script, the two run logs, feature and forecast table, report and one page of documentation (assumptions, checks, limits). The exercise is suitable as an assessed piece of work (project work).
