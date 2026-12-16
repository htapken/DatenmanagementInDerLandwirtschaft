---
title: "Tutorial: interfaces with FastAPI"
---
**Principle from the slides:** an interface is a contract with all future users: resources instead of verbs, versioning, explained errors, documentation (L11). **Library:** `fastapi` (interface), `uvicorn` (server), `httpx` (tests).

## Install

```bash
pip install fastapi uvicorn httpx geopandas
```

## A small interface

Every function is a resource. At start-up FastAPI generates the interactive documentation under `/docs` automatically.

{{CODE:vl11_api_schlaege.py}}

Start: `uvicorn vl11_api_schlaege:app --reload`, then open `http://127.0.0.1:8000/docs` in the browser.

## Code lists and OGC queries

{{CODE:vl11_codeliste.py}}

{{CODE:vl11_wfs_url.py}}

## Typical pitfalls

- Returning errors without a status code or message.
- Key in the source code instead of environment variables.
- Versioning forgotten: changes break existing clients.

**Next:** [Slides L11](../folien/vl11.html) · [Learning path, exercise 9](../lernpfade/pfad-09.html)
