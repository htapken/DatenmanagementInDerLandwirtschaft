---
title: "Tutorial: Ertragsmodelle mit scikit-learn"
---
**Prinzip aus den Folien:** Die Güte eines Modells steht und fällt mit der Validierung. Man vergleicht immer gegen eine einfache Basis und prüft jedes Merkmal auf Datenlecks (VL 12). **Bibliothek:** `scikit-learn`.

## Installieren

```bash
pip install scikit-learn pandas numpy
```

## Random Forest mit gruppierter Kreuzvalidierung

`GroupKFold` hält alle Zeilen eines Schlags zusammen, so liegen sie nie zugleich in Training und Test.

{{CODE:vl12_random_forest.py}}

## Eine Pipeline, die man wiederholen kann

{{CODE:vl13_pipeline.py}}

## Typische Stolpersteine

- Zufällige Kreuzvalidierung bei abhängigen Daten: Güte zu optimistisch.
- Ein Merkmal, das erst nach der Ernte bekannt ist: Datenleck.
- Kein Vergleich mit Mittelwert oder Vorjahr: man weiß nicht, ob das Modell etwas bringt.

**Weiter:** [Folien VL 12](../folien/vl12.html) · [Folien VL 13](../folien/vl13.html) · [Lernpfad Übung 10](../lernpfade/pfad-10.html)
