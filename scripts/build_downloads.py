"""Baut die Download-Pakete in downloads/ und die Seiten de/downloads.qmd, en/downloads.qmd."""
import os, zipfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = f'{ROOT}/downloads'; os.makedirs(OUT, exist_ok=True)

def add(z, base, rel_dirs, skip=()):
    for d in rel_dirs:
        for dp, dn, fn in os.walk(f'{ROOT}/{d}'):
            dn[:] = [x for x in dn if x != '__pycache__']
            for f in sorted(fn):
                if f.endswith('.pyc') or f in skip: continue
                full = os.path.join(dp, f)
                z.write(full, 'dm-' + base + '/' + os.path.relpath(full, ROOT))

README_PY = '''Lizenz: CC BY 4.0, Namensnennung Prof. Dr. Heiko Tapken, Hochschule Osnabrück. Alle Daten sind synthetisch.
Datenmanagement in der Landwirtschaft - Python-Beispiele
=========================================================
Entpacken Sie das ZIP komplett (die Ordner "beispiele" und "daten" müssen nebeneinander liegen).
  python -m venv .venv
  .venv\\\\Scripts\\\\activate        (Windows)   bzw.   source .venv/bin/activate   (Linux/macOS)
  pip install -r umgebung/requirements.txt
  python beispiele/python/vl01_schlaege_flaeche.py
Beispiele mit Datenbank (vl02, vl06): oben in der Datei DB_NAME, DB_USER und DB_PASSWORD eintragen;
die Datenbank vorher mit beispiele/sql/01_ddl.sql und 02_inserts.sql anlegen.
'''
README_JAVA = '''Lizenz: CC BY 4.0, Namensnennung Prof. Dr. Heiko Tapken, Hochschule Osnabrück. Alle Daten sind synthetisch.
Datenmanagement in der Landwirtschaft - Java-Beispiele
=======================================================
Voraussetzung: JDK 17 oder neuer. Das ZIP komplett entpacken ("beispiele" und "daten" nebeneinander).
  cd beispiele/java
  java Vl01SchlaegeFlaeche.java
Alle Beispiele nutzen nur das JDK (keine Maven-Abhängigkeiten). Wo Python eine GIS-Bibliothek nutzt,
rechnet das Java-Beispiel vereinfacht selbst; das steht im Kopfkommentar der Datei.
Beispiele mit Datenbank (Vl02, Vl06): DB_NAME, DB_USER, DB_PASSWORD oben in der Datei eintragen und den
PostgreSQL-JDBC-Treiber (jar, https://jdbc.postgresql.org) angeben:
  java -cp postgresql-<version>.jar Vl02AbfrageDataframe.java
'''
def build():
    for name, dirs, readme in (
        ('sql-paket', ['beispiele/sql'], None),
        ('beispiele-python', ['beispiele/python', 'daten', 'umgebung', 'beispiele/sql'], README_PY),
        ('beispiele-java', ['beispiele/java', 'daten', 'beispiele/sql'], README_JAVA),
        ('daten', ['daten', 'umgebung'], None)):
        p = f'{OUT}/dm-{name}.zip'
        with zipfile.ZipFile(p, 'w', zipfile.ZIP_DEFLATED) as z:
            add(z, name, dirs)
            z.write(f'{ROOT}/LICENSE', f'dm-{name}/LICENSE')
            if readme: z.writestr(f'dm-{name}/LIESMICH.txt', readme)
        print(p, os.path.getsize(p) // 1024, 'KB')

PAGE = {
 'de': ('Downloads', '''Alle Dateien liegen auch einzeln im Ordner `beispiele/` und `daten/` des Repositories. Alle Daten sind **synthetisch**. Lizenz: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/deed.de), Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück.

## Pakete

| Paket | Inhalt |
|---|---|
| [dm-sql-paket.zip](../downloads/dm-sql-paket.zip) | DDL (`01_ddl.sql`), Insert-Skripte (`02_inserts.sql`, `03_inserts_messung.sql`) und die SQL-Befehle der Vorlesungen (`10_vlNN_befehle.sql`) für PostgreSQL/PostGIS |
| [dm-beispiele-python.zip](../downloads/dm-beispiele-python.zip) | 29 lauffähige Python-Beispiele, Daten, Umgebung (`requirements.txt`), SQL-Paket |
| [dm-beispiele-java.zip](../downloads/dm-beispiele-java.zip) | 29 lauffähige Java-Beispiele (nur JDK), Daten, SQL-Paket |
| [dm-daten.zip](../downloads/dm-daten.zip) | alle Daten der Übungen und die Entwicklungsumgebung (`docker-compose.yml`, `mosquitto.conf`, `requirements.txt`) |

## Hinweise für Programmieranfänger

-   Die Beispiele mit Datenbank (Python `vl02`, `vl06`; Java `Vl02`, `Vl06`) enthalten oben **Platzhalter** für Datenbankname, Benutzer und Passwort (`DEINE_DATENBANK`, `DEIN_BENUTZER`, `DEIN_PASSWORT`). Tragen Sie dort Ihre Werte ein und laden Sie die Datei nie mit echtem Passwort in ein öffentliches Repository hoch.
-   Zuerst die Datenbank anlegen: `01_ddl.sql`, dann `02_inserts.sql` (und `03_inserts_messung.sql`) ausführen.
-   Java: `java Vl01SchlaegeFlaeche.java` startet eine Datei direkt, ohne vorher zu kompilieren (JDK 17 oder neuer).
-   Beispiele mit Internetzugriff (Wetter-API, STAC) fallen ohne Netz auf Beispieldaten in `daten/` zurück.

### Datenbank und MQTT-Broker mit Docker Compose einrichten

Ausführlich mit Beispielen: [Tutorial Docker Compose](tutorials/docker-compose.html).

Statt PostgreSQL und Mosquitto einzeln zu installieren, startet eine einzige Datei beide Dienste: `umgebung/docker-compose.yml` (liegt in `dm-daten.zip`). Docker Compose beschreibt darin, welche Programme in welchen Containern laufen. Ein Container ist eine abgeschottete, sofort lauffähige Umgebung, die nichts auf Ihrem Rechner dauerhaft verändert.

1.  **Docker installieren.** Windows und macOS: *Docker Desktop* von docker.com installieren und starten (unter Windows mit WSL 2, die Installation schlägt das vor; danach neu starten). Linux: *Docker Engine* und das Paket *docker-compose-plugin* über die Paketverwaltung installieren. Prüfen Sie in einem Terminal mit `docker --version` und `docker compose version`, ob beides vorhanden ist.
2.  **Ordner öffnen.** Entpacken Sie `dm-daten.zip` und wechseln Sie im Terminal in den Ordner `umgebung` (`cd pfad/zu/umgebung`). Dort müssen `docker-compose.yml` und `mosquitto.conf` liegen.
3.  **Starten:** `docker compose up -d`. Beim ersten Mal lädt Docker die Images herunter (einige hundert MB, dauert ein paar Minuten). `-d` lässt die Dienste im Hintergrund laufen.
4.  **Prüfen:** `docker compose ps` zeigt `db` und `mqtt` mit dem Status *running*. Bei Problemen hilft `docker compose logs db`.
5.  **Verbindungsdaten für Ihre Programme.** Datenbank: Host `localhost`, Port `5432`, Datenbank `agrar`, Benutzer `agrar`, Passwort `agrar`. MQTT-Broker: Host `localhost`, Port `1883`. Das sind Werte nur für Ihren eigenen Rechner. Tragen Sie sie anstelle der Platzhalter `DEINE_DATENBANK`, `DEIN_BENUTZER` und `DEIN_PASSWORT` ein. Für echte Server verwenden Sie nie diese einfachen Zugangsdaten.
6.  **Datenbank füllen** (aus dem Ordner mit den SQL-Dateien, ohne dass `psql` auf Ihrem Rechner installiert sein muss):
    `docker compose -f umgebung/docker-compose.yml exec -T db psql -U agrar -d agrar < 01_ddl.sql`, danach ebenso `02_inserts.sql` und `03_inserts_messung.sql`. Unter Windows PowerShell funktioniert die Umleitung `<` nicht, nutzen Sie dort `Get-Content 01_ddl.sql | docker compose -f umgebung/docker-compose.yml exec -T db psql -U agrar -d agrar`.
7.  **Beenden:** `docker compose stop` hält die Dienste an, die Daten bleiben erhalten. `docker compose down` entfernt die Container, die Daten bleiben im Volume `pgdata`. `docker compose down -v` löscht zusätzlich alle Daten. Das ist nützlich für einen sauberen Neustart, aber unwiderruflich.

Häufige Probleme: *Port 5432 is already allocated* heißt, dass schon ein PostgreSQL auf Ihrem Rechner läuft. Beenden Sie es oder ändern Sie in der Compose-Datei `"5432:5432"` zu `"5433:5432"` und verwenden Sie dann Port 5433 in Ihrem Programm. *Cannot connect to the Docker daemon* heißt, dass Docker Desktop noch nicht gestartet ist. Nach `up -d` braucht die Datenbank einige Sekunden, bis sie Verbindungen annimmt.

## Python-Beispiele

{PY}

## Java-Beispiele

{JV}
'''),
 'en': ('Downloads', '''All files are also available individually in the `beispiele/` and `daten/` folders of the repository. All data is **synthetic**. License: [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/), attribution: Prof. Dr. Heiko Tapken, Hochschule Osnabrück.

## Packages

| Package | Contents |
|---|---|
| [dm-sql-paket.zip](../downloads/dm-sql-paket.zip) | DDL (`01_ddl.sql`), insert scripts (`02_inserts.sql`, `03_inserts_messung.sql`) and the SQL commands of the lectures (`10_vlNN_befehle.sql`) for PostgreSQL/PostGIS |
| [dm-beispiele-python.zip](../downloads/dm-beispiele-python.zip) | 29 runnable Python examples, data, environment (`requirements.txt`), SQL package |
| [dm-beispiele-java.zip](../downloads/dm-beispiele-java.zip) | 29 runnable Java examples (JDK only), data, SQL package |
| [dm-daten.zip](../downloads/dm-daten.zip) | all exercise data and the development environment (`docker-compose.yml`, `mosquitto.conf`, `requirements.txt`) |

## Notes for programming beginners

-   The examples with a database (Python `vl02`, `vl06`; Java `Vl02`, `Vl06`) have **placeholders** at the top for database name, user and password (`DEINE_DATENBANK`, `DEIN_BENUTZER`, `DEIN_PASSWORT`). Enter your own values and never upload a file with a real password to a public repository.
-   Create the database first: run `01_ddl.sql`, then `02_inserts.sql` (and `03_inserts_messung.sql`).
-   Java: `java Vl01SchlaegeFlaeche.java` runs a file directly without compiling first (JDK 17 or newer).
-   Examples that need internet access (weather API, STAC) fall back to sample data in `daten/` when offline.

### Setting up the database and MQTT broker with Docker Compose

In more detail with examples: [Docker Compose tutorial](tutorials/docker-compose.html).

Instead of installing PostgreSQL and Mosquitto separately, a single file starts both services: `umgebung/docker-compose.yml` (in `dm-daten.zip`). Docker Compose describes in it which programs run in which containers. A container is an isolated, ready-to-run environment that does not permanently change anything on your computer.

1.  **Install Docker.** Windows and macOS: install and start *Docker Desktop* from docker.com (on Windows with WSL 2, the installer suggests it; restart afterwards). Linux: install *Docker Engine* and the *docker-compose-plugin* package with your package manager. In a terminal, check with `docker --version` and `docker compose version` that both are available.
2.  **Open the folder.** Unzip `dm-daten.zip` and change in the terminal to the folder `umgebung` (`cd path/to/umgebung`). `docker-compose.yml` and `mosquitto.conf` must be there.
3.  **Start:** `docker compose up -d`. The first time, Docker downloads the images (a few hundred MB, takes a few minutes). `-d` keeps the services running in the background.
4.  **Check:** `docker compose ps` shows `db` and `mqtt` with status *running*. If there are problems, `docker compose logs db` helps.
5.  **Connection details for your programs.** Database: host `localhost`, port `5432`, database `agrar`, user `agrar`, password `agrar`. MQTT broker: host `localhost`, port `1883`. These values are for your own computer only. Enter them in place of the placeholders `DEINE_DATENBANK`, `DEIN_BENUTZER` and `DEIN_PASSWORT`. Never use these simple credentials for real servers.
6.  **Fill the database** (from the folder with the SQL files, without needing `psql` installed on your computer):
    `docker compose -f umgebung/docker-compose.yml exec -T db psql -U agrar -d agrar < 01_ddl.sql`, then likewise `02_inserts.sql` and `03_inserts_messung.sql`. In Windows PowerShell the redirection `<` does not work; use `Get-Content 01_ddl.sql | docker compose -f umgebung/docker-compose.yml exec -T db psql -U agrar -d agrar` there.
7.  **Stop:** `docker compose stop` pauses the services, the data are kept. `docker compose down` removes the containers, the data stay in the volume `pgdata`. `docker compose down -v` additionally deletes all data. That is useful for a clean restart but irreversible.

Common problems: *Port 5432 is already allocated* means a PostgreSQL is already running on your computer. Stop it or change `"5432:5432"` to `"5433:5432"` in the Compose file and use port 5433 in your program. *Cannot connect to the Docker daemon* means Docker Desktop is not started yet. After `up -d` the database needs a few seconds before it accepts connections.

## Python examples

{PY}

## Java examples

{JV}
''')}

def pages():
    import sys; sys.path.insert(0, f'{ROOT}/scripts')
    from dl_map import M
    for lang in ('de', 'en'):
        title, tpl = PAGE[lang]
        sl = 'Folie' if lang == 'de' else 'Slide'
        py = '| VL | ' + sl + ' | Datei |\n|---|---|---|\n' + '\n'.join(f'| {v} | {t} | [`{p}.py`](../beispiele/python/{p}.py) |' for v, t, p, j in M)
        jv = '| VL | ' + sl + ' | Datei |\n|---|---|---|\n' + '\n'.join(f'| {v} | {t} | [`{j}.java`](../beispiele/java/{j}.java) |' for v, t, p, j in M)
        body = tpl.replace('{PY}', py).replace('{JV}', jv)
        open(f'{ROOT}/{lang}/downloads.qmd', 'w', encoding='utf-8').write(f'---\ntitle: "{title}"\nlang: {lang}\n---\n\n{body}')

if __name__ == '__main__':
    build(); pages()
