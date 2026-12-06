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
