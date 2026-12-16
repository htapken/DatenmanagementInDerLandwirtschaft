---
title: "Tutorial: Git für reproduzierbare Abgaben"
---
**Wofür:** Git hält fest, wer wann was geändert hat. In Zweiergruppen vermeidet es überschriebene Dateien, und es ist einer der vier Bausteine der Reproduzierbarkeit (VL 13: Code in Git). **Werkzeug:** `git` und optional ein Konto bei GitHub.

## Das Prinzip

Ein **Repository** ist ein Ordner, dessen Verlauf Git verwaltet. Ein **Commit** ist ein gespeicherter Stand mit Beschreibung. Sie wählen mit `git add`, welche Änderungen in den nächsten Commit kommen (die **Staging-Area**), und speichern sie mit `git commit`. Jeder Commit hat eine Kennung, zu der Sie jederzeit zurückkehren können.

## 1. Installieren und einmalig einrichten

Installieren Sie Git von git-scm.com (Windows, macOS) oder mit der Paketverwaltung (Linux). Danach tragen Sie Ihren Namen und Ihre E-Mail-Adresse ein:

```bash
git config --global user.name "Ihr Name"
git config --global user.email "ihre.adresse@hs-osnabrueck.de"
git --version
```

## 2. Ein Repository anlegen

```bash
cd mein-projekt
git init
```

Legen Sie zuerst eine Datei `.gitignore` an. Sie nennt Dateien, die nicht ins Repository gehören:

```
.venv/
__pycache__/
.ipynb_checkpoints/
*.env
```

Die virtuelle Umgebung, Zwischenstände von Jupyter und Dateien mit Zugangsdaten gehören nie hinein.

## 3. Der tägliche Ablauf

```bash
git status                       # Was hat sich geändert?
git add uebung01.ipynb 01_ddl.sql
git commit -m "Übung 1: Schema und erste Abfragen"
git log --oneline                # Verlauf anzeigen
```

Schreiben Sie Commit-Nachrichten, die in einem Satz sagen, **was** und **warum** geändert wurde. „Fix“ oder „Änderungen“ helfen später nicht.

## 4. Mit der Gruppe über GitHub arbeiten

Eine Person legt auf github.com ein Repository an (privat, nur die Gruppe hat Zugriff) und gibt der Partnerin Zugriff. Dann:

```bash
git clone https://github.com/GRUPPE/uebung.git     # Kopie holen (einmalig)
git pull                                           # Stand der anderen holen
git add .
git commit -m "Übung 2: Flächen in vier Systemen"
git push                                           # eigenen Stand hochladen
```

Arbeiten Sie immer erst `git pull`, bevor Sie `git push` ausführen. Bei Änderungen in derselben Datei verlangt Git eine Zusammenführung. Das heißt **Merge-Konflikt**: Git markiert die Stellen mit `<<<<<<<` und `>>>>>>>`, Sie entscheiden, welche Fassung bleibt, speichern, und führen `git add` sowie `git commit` aus. Verteilen Sie die Arbeit so, dass nicht beide gleichzeitig am selben Notebook schreiben.

## 5. Zu einem früheren Stand zurück

```bash
git restore uebung01.ipynb                 # nicht gespeicherte Änderungen verwerfen
git checkout <Kennung> -- uebung01.ipynb   # Datei aus einem älteren Commit holen
```

## 6. Keine Passwörter und keine Rohdaten in Git

Ein einmal hochgeladenes Passwort bleibt im Verlauf, auch wenn Sie die Datei später löschen. Legen Sie Zugangsdaten deshalb nie in Code oder Notebook ab. Verwenden Sie Platzhalter oder Umgebungsvariablen (`os.environ["DB_PASSWORT"]`) und führen Sie solche Dateien in `.gitignore`. Große Rohdaten gehören ebenfalls nicht ins Repository. Notieren Sie stattdessen Quelle und Hash (VL 11). Ist doch ein Passwort hochgeladen worden, ändern Sie es sofort, denn das Löschen im nächsten Commit genügt nicht.

## Typische Stolpersteine

- **„Please tell me who you are“:** `user.name` und `user.email` sind noch nicht gesetzt (Schritt 1).
- **`git push` wird abgelehnt:** Jemand hat inzwischen etwas hochgeladen. Erst `git pull`, dann `git push`.
- **Notebooks erzeugen riesige Unterschiede:** Notebooks enthalten Ausgaben und Zähler. Führen Sie vor dem Commit *Restart Kernel and Run All Cells* aus, damit die Abweichungen klein bleiben.
- **Der Ordner `.venv` ist im Repository:** In `.gitignore` aufnehmen und mit `git rm -r --cached .venv` aus der Verfolgung nehmen.

**Weiter:** [Python-Umgebung](python-umgebung.html) · [Folien VL 13](../folien/vl13.html) · [Lernpfad Übung 10](../lernpfade/pfad-10.html)
