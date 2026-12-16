---
title: "Tutorial: setting up the database and MQTT broker with Docker Compose"
---
**What for:** For the exercises you need a PostgreSQL server with PostGIS (L2 to L4, exercises 1 and 3) and an MQTT broker (L6, exercise 5). Instead of installing both separately, you start both with one command. **Tool:** Docker Compose.

## The principle

A **container** is an isolated, ready-configured environment for one program, for example a database server. It does not permanently change your computer and can be deleted and recreated at any time. An **image** is the template from which a container is created. **Docker Compose** describes in a text file (`docker-compose.yml`) which containers should run and starts them together.

## 1. Install Docker

- **Windows:** install *Docker Desktop* from docker.com. The installation sets up *WSL 2*; afterwards restart the computer and open Docker Desktop.
- **macOS:** install and start *Docker Desktop*.
- **Linux:** install *Docker Engine* and the package *docker-compose-plugin* with your package manager. For `docker` to work without `sudo`, your user must be in the group `docker` (log in again afterwards).

Check in the terminal:

```bash
docker --version
docker compose version
```

Both commands must print a version. On newer systems you write `docker compose` (with a space), older guides use `docker-compose`.

## 2. Understand the Compose file

The file `umgebung/docker-compose.yml` from `dm-daten.zip` describes two services:

```yaml
services:
  db:
    image: postgis/postgis:16-3.4      # PostgreSQL 16 with PostGIS 3.4
    environment:
      POSTGRES_USER: agrar             # user
      POSTGRES_PASSWORD: agrar         # password (local exercises only!)
      POSTGRES_DB: agrar               # database name
    ports:
      - "5432:5432"                    # computer:container
    volumes:
      - pgdata:/var/lib/postgresql/data   # data are kept
  mqtt:
    image: eclipse-mosquitto:2
    volumes:
      - ./mosquitto.conf:/mosquitto/config/mosquitto.conf
    ports:
      - "1883:1883"
volumes:
  pgdata:
```

Three things matter. `ports` connects a port of your computer with the port in the container, which is why you reach the services at `localhost`. The **volume** `pgdata` keeps the database files outside the container so that they survive a restart. The credentials `agrar`/`agrar` are deliberately simple and meant only for your own computer, never for a server on the network.

## 3. Start and check

Change to the folder `umgebung` (it contains `docker-compose.yml` and `mosquitto.conf`):

```bash
cd umgebung
docker compose up -d
docker compose ps
```

On the first start Docker downloads the images (a few hundred MB). `-d` keeps the services running in the background. `docker compose ps` shows `db` and `mqtt` with status *running*. If there are problems, `docker compose logs db` (or `mqtt`) shows the messages of the service.

## 4. Fill the database

The SQL package (`dm-sql-paket.zip`) contains `01_ddl.sql` (tables) and `02_inserts.sql` (data). Run them in the container. Adapt the path to the files to where you stored them:

```bash
docker compose exec -T db psql -U agrar -d agrar < PATH/01_ddl.sql
docker compose exec -T db psql -U agrar -d agrar < PATH/02_inserts.sql
docker compose exec -T db psql -U agrar -d agrar < PATH/03_inserts_messung.sql
```

`-T` switches off the interactive terminal, otherwise the redirection `<` does not work. In Windows PowerShell `<` does not work; use this there:

```powershell
Get-Content PATH\01_ddl.sql | docker compose exec -T db psql -U agrar -d agrar
```

Check in an interactive session:

```bash
docker compose exec db psql -U agrar -d agrar
```

```sql
SELECT COUNT(*) FROM schlag;   -- 12
\q
```

## 5. Connect from Python and tools

All programs on your computer reach the database with these values: host `localhost`, port `5432`, database `agrar`, user `agrar`, password `agrar`. In Python with SQLAlchemy the address is `postgresql+psycopg://agrar:agrar@localhost:5432/agrar` (details in the tutorial [PostgreSQL from Python](sql-python.html)). Graphical tools such as DBeaver or pgAdmin need the same five details. Enter the values in place of the placeholders `DEINE_DATENBANK`, `DEIN_BENUTZER` and `DEIN_PASSWORT` in the examples.

## 6. Test the MQTT broker

Open two terminals. In the first, subscribe to a topic:

```bash
docker compose exec mqtt mosquitto_sub -t "hof/hasetal/test" -v
```

In the second, send a message:

```bash
docker compose exec mqtt mosquitto_pub -t "hof/hasetal/test" -m '{"vwc": 0.31}'
```

The message appears in the first terminal. After that the receiver from the tutorial [MQTT with paho-mqtt](mqtt.html) works too (host `localhost`, port `1883`). The supplied `mosquitto.conf` allows anonymous connections. That is sensible only for local exercises; in operation, passwords and TLS are required (L6).

## 7. Stop, restart, clean up

| Command | Effect |
|---|---|
| `docker compose stop` | pauses the services, everything is kept |
| `docker compose start` | starts paused services again |
| `docker compose down` | removes the containers, the data in the volume stay |
| `docker compose down -v` | also removes the volume: **all database data are irreversibly deleted** |

`down -v` is the right way for a clean start. Afterwards you load `01_ddl.sql` and `02_inserts.sql` again.

## Typical pitfalls

- **"Port 5432 is already allocated":** a PostgreSQL is already running on your computer. Stop it, or change `"5432:5432"` to `"5433:5432"` in the Compose file and then use port 5433.
- **"Cannot connect to the Docker daemon":** Docker Desktop is not started. Start it and wait until it is ready.
- **Connection refused right after starting:** the database needs a few seconds. Wait briefly or check `docker compose logs db`.
- **Changes to `mosquitto.conf` have no effect:** restart with `docker compose restart mqtt`.
- **Password changed, access fails:** the credentials are set only when the volume is first created. Start over with `docker compose down -v`.

**Next:** [Notes for programming beginners](../downloads.html) · [Slides L2](../folien/vl02.html) · [Learning path, exercise 1](../lernpfade/pfad-01.html) · [Learning path, exercise 5](../lernpfade/pfad-05.html)
