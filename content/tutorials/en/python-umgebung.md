---
title: "Tutorial: setting up the Python environment and JupyterLab"
---
**What for:** All exercises run in Python 3.12 with JupyterLab. A separate **virtual environment** per project keeps packages apart and makes your submission reproducible (L13). **Tools:** `venv`, `pip`, JupyterLab.

## 1. Check Python

```bash
python --version      # on Linux/macOS often: python3 --version
```

Python 3.12 or newer is required. If it is missing, install it from python.org (Windows: tick "Add python.exe to PATH") or with your system's package manager.

## 2. Create a virtual environment

A virtual environment is a folder with its own Python installation. Packages you install there do not change the system.

```bash
cd my-project
python -m venv .venv
```

Activate (every time in a new terminal):

```bash
# Linux / macOS
source .venv/bin/activate
# Windows PowerShell
.venv\Scripts\Activate.ps1
# Windows command prompt
.venv\Scripts\activate.bat
```

Now `(.venv)` appears in front of the prompt. In Windows PowerShell a policy sometimes blocks the script. Once, `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` helps.

## 3. Install packages

The file `umgebung/requirements.txt` from `dm-daten.zip` lists all packages of the exercises:

```bash
python -m pip install --upgrade pip
pip install -r umgebung/requirements.txt
```

Installation takes a few minutes. Check it:

```bash
python -c "import pandas, geopandas, rasterio, paho.mqtt, psycopg; print('ok')"
```

If `rasterio` or `geopandas` causes problems on Windows, update `pip` and try again. For most systems there are ready-made packages (wheels) that need no compiler.

## 4. Start JupyterLab

```bash
jupyter lab
```

The browser opens with the interface. Create a notebook via *File → New → Notebook* and choose the kernel "Python 3". Start JupyterLab in the folder that also contains `daten`, or adapt the paths.

A notebook consists of **cells**: you run code cells with `Shift + Enter`, Markdown cells contain explanations. The submission requires a notebook that **runs from top to bottom without errors**. Check this before submitting with *Kernel → Restart Kernel and Run All Cells*.

## 5. Find data without fixed paths

Absolute paths such as `C:\Users\anna\daten\...` do not run on your group partner's computer. Use relative paths with `pathlib`:

```python
from pathlib import Path
DATEN = Path("daten")          # folder next to the notebook
import geopandas as gpd
s = gpd.read_file(DATEN / "hof_hasetal.gpkg", layer="schlaege")
```

## 6. Document packages

Reproducibility includes stating the package versions:

```bash
pip freeze > requirements-abgabe.txt
```

Attach the file to your submission. Whoever has it can rebuild your environment with `pip install -r requirements-abgabe.txt`.

## Typical pitfalls

- **The notebook cannot find a package:** JupyterLab is not running in the environment where you installed. Activate `.venv`, install `jupyterlab` there and start it from there.
- **`pip` installs into the wrong Python:** use `python -m pip install …`, then the assignment is correct.
- **A command is called `python3` instead of `python`:** that is usual on Linux and macOS; inside the activated environment `python` works.
- **The environment is broken:** delete the folder `.venv` and create it again. That costs only time, no data.

**Next:** [Database with Docker Compose](docker-compose.html) · [Git for your submission](git.html) · [Slides L13](../folien/vl13.html)
