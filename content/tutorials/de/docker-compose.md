---
title: "Tutorial: Datenbank und MQTT-Broker mit Docker Compose einrichten"
---
**Wofür:** Für die Übungen brauchen Sie einen PostgreSQL-Server mit PostGIS (VL 2 bis 4, Übung 1 und 3) und einen MQTT-Broker (VL 6, Übung 5). Statt beides einzeln zu installieren, starten Sie beide mit einem Befehl. **Werkzeug:** Docker Compose.

## Das Prinzip

Ein **Container** ist eine abgeschottete, fertig eingerichtete Umgebung für ein Programm, zum Beispiel einen Datenbankserver. Er verändert Ihren Rechner nicht dauerhaft und lässt sich jederzeit löschen und neu anlegen. Ein **Image** ist die Vorlage, aus der ein Container entsteht. **Docker Compose** beschreibt in einer Textdatei (`docker-compose.yml`), welche Container laufen sollen, und startet sie gemeinsam.

## 1. Docker installieren

- **Windows:** *Docker Desktop* von docker.com installieren. Die Installation richtet *WSL 2* ein, danach den Rechner neu starten und Docker Desktop öffnen.
- **macOS:** *Docker Desktop* installieren und starten.
- **Linux:** *Docker Engine* und das Paket *docker-compose-plugin* mit der Paketverwaltung installieren. Damit `docker` ohne `sudo` läuft, gehört Ihr Benutzer in die Gruppe `docker` (danach neu anmelden).

Prüfen Sie im Terminal:

```bash
docker --version
docker compose version
```

Beide Befehle müssen eine Version ausgeben. Auf neueren Systemen schreibt man `docker compose` (mit Leerzeichen), ältere Anleitungen nutzen `docker-compose`.

## 2. Die Compose-Datei verstehen

Die Datei `umgebung/docker-compose.yml` aus `dm-daten.zip` beschreibt zwei Dienste:

```yaml
services:
  db:
    image: postgis/postgis:16-3.4      # PostgreSQL 16 mit PostGIS 3.4
    environment:
      POSTGRES_USER: agrar             # Benutzer
      POSTGRES_PASSWORD: agrar         # Passwort (nur für lokale Übungen!)
      POSTGRES_DB: agrar               # Datenbankname
    ports:
      - "5432:5432"                    # Rechner:Container
    volumes:
      - pgdata:/var/lib/postgresql/data   # Daten bleiben erhalten
  mqtt:
    image: eclipse-mosquitto:2
    volumes:
      - ./mosquitto.conf:/mosquitto/config/mosquitto.conf
    ports:
      - "1883:1883"
volumes:
  pgdata:
```

Wichtig sind drei Dinge. `ports` verbindet einen Port Ihres Rechners mit dem Port im Container, deshalb erreichen Sie die Dienste unter `localhost`. Das **Volume** `pgdata` hält die Datenbankdateien außerhalb des Containers, sodass sie einen Neustart überstehen. Die Zugangsdaten `agrar`/`agrar` sind absichtlich einfach und nur für Ihren eigenen Rechner gedacht, nie für einen Server im Netz.

## 3. Starten und prüfen

Wechseln Sie in den Ordner `umgebung` (dort liegen `docker-compose.yml` und `mosquitto.conf`):

```bash
cd umgebung
docker compose up -d
docker compose ps
```

Beim ersten Start lädt Docker die Images herunter (einige hundert MB). `-d` lässt die Dienste im Hintergrund laufen. `docker compose ps` zeigt `db` und `mqtt` mit dem Status *running*. Bei Problemen zeigt `docker compose logs db` (oder `mqtt`) die Meldungen des Dienstes.

## 4. Die Datenbank füllen

Das SQL-Paket (`dm-sql-paket.zip`) enthält `01_ddl.sql` (Tabellen) und `02_inserts.sql` (Daten). Führen Sie sie im Container aus. Passen Sie den Pfad zu den Dateien an Ihren Ablageort an:

```bash
docker compose exec -T db psql -U agrar -d agrar < PFAD/01_ddl.sql
docker compose exec -T db psql -U agrar -d agrar < PFAD/02_inserts.sql
docker compose exec -T db psql -U agrar -d agrar < PFAD/03_inserts_messung.sql
```

`-T` schaltet das interaktive Terminal ab, sonst funktioniert die Umleitung `<` nicht. In der Windows PowerShell funktioniert `<` nicht, verwenden Sie dort:

```powershell
Get-Content PFAD\01_ddl.sql | docker compose exec -T db psql -U agrar -d agrar
```

Kontrolle in einer interaktiven Sitzung:

```bash
docker compose exec db psql -U agrar -d agrar
```

```sql
SELECT COUNT(*) FROM schlag;   -- 12
\q
```

## 5. Aus Python und von Werkzeugen verbinden

Alle Programme auf Ihrem Rechner erreichen die Datenbank über diese Werte: Host `localhost`, Port `5432`, Datenbank `agrar`, Benutzer `agrar`, Passwort `agrar`. In Python mit SQLAlchemy lautet die Adresse `postgresql+psycopg://agrar:agrar@localhost:5432/agrar` (Details im Tutorial [PostgreSQL aus Python](sql-python.html)). Grafische Werkzeuge wie DBeaver oder pgAdmin brauchen dieselben fünf Angaben. Tragen Sie die Werte an die Stelle der Platzhalter `DEINE_DATENBANK`, `DEIN_BENUTZER` und `DEIN_PASSWORT` in den Beispielen ein.

## 6. Den MQTT-Broker testen

Öffnen Sie zwei Terminals. Im ersten abonnieren Sie ein Topic:

```bash
docker compose exec mqtt mosquitto_sub -t "hof/hasetal/test" -v
```

Im zweiten senden Sie eine Nachricht:

```bash
docker compose exec mqtt mosquitto_pub -t "hof/hasetal/test" -m '{"vwc": 0.31}'
```

Im ersten Terminal erscheint die Nachricht. Danach funktioniert auch der Empfänger aus dem Tutorial [MQTT mit paho-mqtt](mqtt.html) (Host `localhost`, Port `1883`). Die mitgelieferte `mosquitto.conf` erlaubt anonyme Verbindungen. Das ist nur für lokale Übungen sinnvoll, im Betrieb gehören Passwort und TLS dazu (VL 6).

## 7. Stoppen, neu starten, aufräumen

| Befehl | Wirkung |
|---|---|
| `docker compose stop` | hält die Dienste an, alles bleibt erhalten |
| `docker compose start` | startet angehaltene Dienste wieder |
| `docker compose down` | entfernt die Container, die Daten im Volume bleiben |
| `docker compose down -v` | entfernt auch das Volume: **alle Datenbankdaten sind unwiderruflich gelöscht** |

`down -v` ist der richtige Weg für einen sauberen Neuanfang. Danach spielen Sie `01_ddl.sql` und `02_inserts.sql` erneut ein.

## Typische Stolpersteine

- **„Port 5432 is already allocated“:** Auf Ihrem Rechner läuft schon ein PostgreSQL. Beenden Sie es oder ändern Sie in der Compose-Datei `"5432:5432"` in `"5433:5432"` und verwenden Sie dann Port 5433.
- **„Cannot connect to the Docker daemon“:** Docker Desktop ist nicht gestartet. Starten Sie es und warten Sie, bis es bereit ist.
- **Verbindung wird abgelehnt direkt nach dem Start:** Die Datenbank braucht einige Sekunden. Warten Sie kurz oder prüfen Sie `docker compose logs db`.
- **Änderungen an `mosquitto.conf` wirken nicht:** Mit `docker compose restart mqtt` neu starten.
- **Passwort geändert, Zugriff schlägt fehl:** Die Zugangsdaten werden nur beim ersten Anlegen des Volumes gesetzt. Mit `docker compose down -v` neu beginnen.

**Weiter:** [Hinweise für Programmieranfänger](../downloads.html) · [Folien VL 2](../folien/vl02.html) · [Lernpfad Übung 1](../lernpfade/pfad-01.html) · [Lernpfad Übung 5](../lernpfade/pfad-05.html)
