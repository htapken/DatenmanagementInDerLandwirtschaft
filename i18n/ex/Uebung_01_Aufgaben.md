**Learning goal:** Design a farm data model, implement it in PostgreSQL and analyse it with SQL.

**Data:** `hof_hasetal.gpkg` (fields with name and crop 2026).

## Tasks

1.  Design an ER model for the farm with fields, crops per year, inputs and actions (sowing, fertilisation, plant protection, harvest). Draw the model and justify the cardinalities.
2.  Implement the model as an SQL schema (primary and foreign keys, at least three CHECK or UNIQUE constraints).
3.  Load the basic field data from `hof_hasetal.gpkg` (name, area, crop 2026) into the database with Python and enter the inputs and actions from the table below.
4.  Write SQL queries for: (a) area per crop 2026, (b) nitrogen fertilisation per field in kg N/ha and kg N in total, (c) fields without fertilisation in 2026, (d) cumulative nitrogen amount per field by date.
5.  Test that an invalid record (negative amount) is rejected.

| Field | Date       | Type           | Input               | Amount (kg product/ha) |
|-------|------------|----------------|---------------------|------------------------|
| 1     | 2026-03-10 | Fertilisation  | CAN 27 (27 % N)     | 250                    |
| 1     | 2026-04-20 | Fertilisation  | CAN 27              | 200                    |
| 1     | 2026-05-15 | Plant protection | Fungicide X       | 1                      |
| 2     | 2026-04-05 | Fertilisation  | Urea (46 % N)       | 150                    |
| 3     | 2026-05-12 | Fertilisation  | CAN 27              | 444                    |
| 4     | 2026-04-25 | Fertilisation  | CAN 27              | 300                    |

## Hints

The area can be computed from the geometry in a metric coordinate system. The nitrogen content belongs to the input, not to the action. A window function helps for task 4d.

## Submission

ER diagram (image), SQL schema, loading script, queries with results.
