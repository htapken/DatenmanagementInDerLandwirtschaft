---
title: "Tutorial: MQTT mit paho-mqtt"
---
**Prinzip aus den Folien:** Publish/Subscribe entkoppelt Sensoren und Empfänger. Der Broker verteilt Nachrichten nach Topics (VL 6). **Bibliothek:** `paho-mqtt` (Client für Python).

## Installieren

```bash
pip install paho-mqtt
```

Für die Übung läuft ein Mosquitto-Broker lokal (Docker Compose im Ordner `umgebung`). Benutzer und Passwort stehen als Platzhalter im Beispiel.

## Ein robuster Empfänger

Er abonniert ein Topic, validiert jede Nachricht und lehnt Defektes ab, ohne abzustürzen. Das Speichern ist idempotent.

{{CODE:vl06_empfaenger.py}}

## Typische Stolpersteine

- Empfänger nach dem Simulator gestartet: Daten gehen verloren.
- Nachrichten ungeprüft gespeichert: ein einziges defektes JSON stoppt die Verarbeitung.
- Ohne Verschlüsselung und Zugangsdaten im Betrieb: nur für lokale Tests.

**Weiter:** [Folien VL 6](../folien/vl06.html) · [Lernpfad Übung 5](../lernpfade/pfad-05.html)
