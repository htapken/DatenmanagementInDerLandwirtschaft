---
title: "Tutorial: Schnittstellen mit FastAPI"
---
**Prinzip aus den Folien:** Eine Schnittstelle ist ein Vertrag mit allen künftigen Nutzern: Ressourcen statt Verben, Versionierung, erklärte Fehler, Dokumentation (VL 11). **Bibliothek:** `fastapi` (Schnittstelle), `uvicorn` (Server), `httpx` (Tests).

## Installieren

```bash
pip install fastapi uvicorn httpx geopandas
```

## Eine kleine Schnittstelle

Jede Funktion ist eine Ressource. Beim Start erzeugt FastAPI unter `/docs` automatisch die interaktive Dokumentation.

{{CODE:vl11_api_schlaege.py}}

Starten: `uvicorn vl11_api_schlaege:app --reload`, dann im Browser `http://127.0.0.1:8000/docs` öffnen.

## Codelisten und OGC-Abfragen

{{CODE:vl11_codeliste.py}}

{{CODE:vl11_wfs_url.py}}

## Typische Stolpersteine

- Fehler ohne Statuscode oder Meldung zurückgeben.
- Schlüssel im Quelltext statt in Umgebungsvariablen.
- Versionierung vergessen: Änderungen brechen bestehende Clients.

**Weiter:** [Folien VL 11](../folien/vl11.html) · [Lernpfad Übung 9](../lernpfade/pfad-09.html)
