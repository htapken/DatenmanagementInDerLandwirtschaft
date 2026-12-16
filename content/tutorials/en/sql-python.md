---
title: "Tutorial: PostgreSQL from Python (SQLAlchemy, pandas)"
---
**Principle from the slides:** the database computes, Python fetches the result (L2). **Libraries:** `sqlalchemy` opens the connection, `psycopg` is the driver, `pandas.read_sql` loads query results as a DataFrame.

## Install

```bash
pip install sqlalchemy "psycopg[binary]" pandas
```

## Connection with placeholders

User, password and database name are placeholders. Enter your own values or read them from environment variables. Passwords never belong in published source code.

{{CODE:vl02_abfrage_dataframe.py}}

## Typical pitfalls

- Connection fails: is the database server running (Docker Compose), are host, port and user correct?
- Never build parameters in by string concatenation; pass them as parameters (protection against SQL injection).
- Store times as `TIMESTAMPTZ`.

**Next:** [Slides L2](../folien/vl02.html) · [Learning path, exercise 1](../lernpfade/pfad-01.html)
