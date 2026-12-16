---
title: "Tutorial: Python-Umgebung und JupyterLab einrichten"
---
**Wofür:** Alle Übungen laufen in Python 3.12 mit JupyterLab. Eine eigene **virtuelle Umgebung** pro Projekt hält die Pakete getrennt und macht Ihre Abgabe reproduzierbar (VL 13). **Werkzeuge:** `venv`, `pip`, JupyterLab.

## 1. Python prüfen

```bash
python --version      # unter Linux/macOS oft: python3 --version
```

Benötigt wird Python 3.12 oder neuer. Fehlt es, installieren Sie es von python.org (Windows: Haken bei „Add python.exe to PATH“ setzen) oder mit der Paketverwaltung Ihres Systems.

## 2. Eine virtuelle Umgebung anlegen

Eine virtuelle Umgebung ist ein Ordner mit einer eigenen Python-Installation. Pakete, die Sie dort installieren, verändern das System nicht.

```bash
cd mein-projekt
python -m venv .venv
```

Aktivieren (jedes Mal in einem neuen Terminal):

```bash
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1
# Windows Eingabeaufforderung
.venv\Scripts\activate.bat
```

Vor der Eingabezeile steht nun `(.venv)`. Unter Windows PowerShell blockiert manchmal eine Richtlinie das Skript. Einmalig hilft `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned`.

## 3. Pakete installieren

Die Datei `umgebung/requirements.txt` aus `dm-daten.zip` listet alle Pakete der Übungen:

```bash
python -m pip install --upgrade pip
pip install -r umgebung/requirements.txt
```

Die Installation dauert einige Minuten. Prüfen Sie sie:

```bash
python -c "import pandas, geopandas, rasterio, paho.mqtt, psycopg; print('ok')"
```

Falls `rasterio` oder `geopandas` unter Windows Probleme macht, aktualisieren Sie `pip` und versuchen Sie es erneut. Für die meisten Systeme gibt es fertige Pakete (Wheels), die keine Compiler brauchen.

## 4. JupyterLab starten

```bash
jupyter lab
```

Der Browser öffnet sich mit der Oberfläche. Legen Sie über *File → New → Notebook* ein Notebook an und wählen Sie den Kernel „Python 3“. Starten Sie JupyterLab im Ordner, in dem auch `daten` liegt, oder passen Sie die Pfade an.

Ein Notebook besteht aus **Zellen**: Code-Zellen führen Sie mit `Umschalt + Enter` aus, Markdown-Zellen enthalten Erläuterungen. Die Abgabe verlangt ein Notebook, das **von oben nach unten ohne Fehler läuft**. Prüfen Sie das vor der Abgabe mit *Kernel → Restart Kernel and Run All Cells*.

## 5. Daten finden, ohne feste Pfade

Absolute Pfade wie `C:\Users\anna\daten\...` laufen auf dem Rechner Ihrer Gruppenpartnerin nicht. Verwenden Sie relative Pfade mit `pathlib`:

```python
from pathlib import Path
DATEN = Path("daten")          # Ordner neben dem Notebook
import geopandas as gpd
s = gpd.read_file(DATEN / "hof_hasetal.gpkg", layer="schlaege")
```

## 6. Pakete dokumentieren

Zur Reproduzierbarkeit gehört die Angabe der Paketversionen:

```bash
pip freeze > requirements-abgabe.txt
```

Legen Sie die Datei Ihrer Abgabe bei. Wer sie hat, kann Ihre Umgebung mit `pip install -r requirements-abgabe.txt` nachbauen.

## Typische Stolpersteine

- **Das Notebook findet ein Paket nicht:** JupyterLab läuft nicht in der Umgebung, in der Sie installiert haben. Aktivieren Sie `.venv`, installieren Sie dort `jupyterlab` und starten Sie es von dort.
- **`pip` installiert ins falsche Python:** Verwenden Sie `python -m pip install …`, dann stimmt die Zuordnung.
- **Ein Befehl heißt `python3` statt `python`:** Das ist unter Linux und macOS üblich, innerhalb der aktivierten Umgebung funktioniert `python`.
- **Die Umgebung ist kaputt:** Löschen Sie den Ordner `.venv` und legen Sie ihn neu an. Das kostet nur Zeit, keine Daten.

**Weiter:** [Datenbank mit Docker Compose](docker-compose.html) · [Git für Ihre Abgabe](git.html) · [Folien VL 13](../folien/vl13.html)
