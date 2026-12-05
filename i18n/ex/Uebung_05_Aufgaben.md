**Learning goal:** Receive a data stream robustly, validate it, store it and check for typical sensor errors.

**Data:** `sensor_sim.py` (simulator, publishes three soil moisture sensors in fast motion).

## Tasks

1.  Start the MQTT broker (Mosquitto). The image `eclipse-mosquitto:2` accepts only local connections inside the container without a configuration file. Therefore mount the supplied `mosquitto.conf` (`listener 1883`, `allow_anonymous true`, for the exercise only).
2.  Create the tables `messung` (primary key sensor and time, value range via CHECK) and `messung_abgelehnt`.
3.  Write a receiver that reads all messages under `hof/hasetal/#` and stores them in `messung`. It must cope with broken messages, out-of-range values and duplicate messages (idempotency) without crashing. Rejected messages are logged with the reason.
4.  Start the simulator and let the data come in.
5.  Analyse with SQL: (a) daily mean soil moisture per sensor, (b) gaps of more than 30 minutes, (c) stuck sensors (12 consecutive measurements with an identical value).
6.  Describe for each sensor which error is present and how an operator could detect and report it automatically.

## Hints

Start the receiver first, then the simulator. Window functions (`LAG`, `MIN` and `MAX` with `OVER`) help for (b) and (c). Store times as `TIMESTAMPTZ`.

## Submission

Schema, receiver, SQL queries, results and the error description.
