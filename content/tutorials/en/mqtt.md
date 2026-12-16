---
title: "Tutorial: MQTT with paho-mqtt"
---
**Principle from the slides:** publish/subscribe decouples sensors and receivers. The broker distributes messages by topic (L6). **Library:** `paho-mqtt` (client for Python).

## Install

```bash
pip install paho-mqtt
```

For the exercise a Mosquitto broker runs locally (Docker Compose in the folder `umgebung`). User and password are placeholders in the example.

## A robust receiver

It subscribes to a topic, validates every message and rejects defective ones without crashing. Storing is idempotent.

{{CODE:vl06_empfaenger.py}}

## Typical pitfalls

- Receiver started after the simulator: data are lost.
- Messages stored unchecked: one single defective JSON stops the processing.
- No encryption and no credentials in operation: only acceptable for local tests.

**Next:** [Slides L6](../folien/vl06.html) · [Learning path, exercise 5](../lernpfade/pfad-05.html)
