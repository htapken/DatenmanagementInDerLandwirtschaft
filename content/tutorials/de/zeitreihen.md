---
title: "Tutorial: Zeitreihen bereinigen und glätten (pandas, SciPy)"
---
**Prinzip aus den Folien:** Die Zeitreihe ist die Information, nicht die Einzelszene. Lücken und Ausreißer müssen erkannt, behandelt und dokumentiert werden (VL 9). **Bibliotheken:** `pandas` für Zeitreihen, `scipy.signal` für Filter.

## Installieren

```bash
pip install pandas scipy
```

## Ausreißer entfernen, interpolieren, glätten

{{CODE:vl09_zeitreihe_glaetten.py}}

## Regeln als Code prüfen (pandera)

{{CODE:vl10_pandera_regeln.py}}

## Typische Stolpersteine

- Lücken mit Null füllen: Mittelwerte werden verfälscht.
- Interpolierte Werte nicht kennzeichnen: sie täuschen Messungen vor.
- Verfahren und Parameter nicht dokumentieren: das Ergebnis ist nicht wiederholbar.

**Weiter:** [Folien VL 9](../folien/vl09.html) · [Folien VL 10](../folien/vl10.html) · [Lernpfad Übung 8](../lernpfade/pfad-08.html)
