# Datenmanagement in der Landwirtschaft · Data Management in Agriculture

Quarto-Projekt (DE/EN) zum Modul im 4. Semester Agrarsystemtechnologien, Hochschule Osnabrück (Prof. Dr. Heiko Tapken).
Quarto project (DE/EN) for the 4th-semester module, Osnabrück University of Applied Sciences.

Inhalt / Contents: Ablaufplan/Schedule · Skript/Lecture notes (14) · Folien/Slides (14, Reveal.js im Hochschul-Design, Export nur als PDF) · Übungen/Exercises (10) · AI-Tutor · Daten/Data (synthetisch/synthetic) · Umgebung/Environment (Docker Compose).
Alle Daten sind synthetisch (fiktiver „Hof Hasetal“). / All data are synthetic.

## Zwei Repositories / Two repositories

| Repo | Sichtbarkeit | Inhalt |
|---|---|---|
| `htapken/DatenmanagementInDerLandwirtschaft-intern` | **privat** | alles inkl. Musterlösungen (`de/loesungen/`, `code_loes/`, `src_md/l/`, `_quarto-private.yml`) |
| `htapken/DatenmanagementInDerLandwirtschaft` | **öffentlich**, GitHub Pages | automatisch gespiegelt, **ohne Lösungen** |

**Lösungen dürfen nie öffentlich werden.** `scripts/sync_public.sh` schließt sie aus und bricht bei jedem Fund ab (Leak-Check).

## Einrichtung / Setup

**Schnellweg:** `scripts/github_setup.sh` (benötigt `git` und `gh`, einmal `gh auth login`) legt beide Repos an, pusht alles ins private Repo, das gespiegelte Projekt ohne Lösungen ins öffentliche Repo und aktiviert Pages. Mit `PUBLIC_REPO_TOKEN=<PAT> scripts/github_setup.sh` wird zusätzlich der automatische Sync eingerichtet. Manuell:

1. Beide Repos unter `htapken` anlegen (privat/öffentlich). Den Inhalt dieses Ordners in das **private** Repo pushen (Branch `main`).
2. Öffentliches Repo: Settings → Pages → Source: *GitHub Actions*.
3. Fine-grained Personal Access Token erzeugen (nur das öffentliche Repo, *Contents: Read and write* und *Workflows: Read and write*) und im privaten Repo als Secret `PUBLIC_REPO_TOKEN` hinterlegen (Settings → Secrets and variables → Actions).
4. Bei jedem Push auf `main` im privaten Repo läuft `.github/workflows/sync-public.yml`: Spiegel ohne Lösungen → öffentliches Repo → `pages.yml` baut und veröffentlicht die Seite (`https://htapken.github.io/DatenmanagementInDerLandwirtschaft`).

## Lokal bauen / Build locally

```bash
# Quarto >= 1.5 und Python 3 (nur Standardbibliothek)
quarto preview                          # öffentliche Sicht
quarto preview --profile private        # inkl. Lösungen (nur privates Repo)
quarto render                           # erzeugt _site/ (build_index.py läuft als pre-render)
```

`scripts/gen.py` und `scripts/gen_static.py` erzeugen die `.qmd`-Dateien aus `scripts/slides.json`, `i18n/` und `src_md/` (nur im privaten Repo; im öffentlichen Repo sind die erzeugten `.qmd` enthalten).
Reihenfolge: `python3 scripts/gen.py de en && python3 scripts/gen_static.py`.

PDF-Downloads (Folien und Übungen, DE/EN) liegen in `{de,en}/{folien,uebungen}/downloads/`. Neu erzeugen nach Inhaltsänderungen: `quarto render` → `python3 scripts/make_pdfs.py` (Python-Playwright + Chromium) → `quarto render`.

## AI-Tutor

Statische Seite (`assets/tutor.js`), kein Server. Die Studierenden wählen den **Anbieter** (Anthropic, OpenAI, Google Gemini, Mistral, OpenRouter, Groq, eigener OpenAI-kompatibler Server, oder **lokal** mit Ollama bzw. LM Studio) und tragen ggf. ihren **eigenen API-Schlüssel** ein; er bleibt im Browser (sessionStorage, optional localStorage) und wird nur an den gewählten Anbieter gesendet. Lokale Modelle brauchen weder Konto noch Schlüssel (Ollama mit `OLLAMA_ORIGINS` starten, damit die Seite zugreifen darf). Der Tutor sucht per Stichwortsuche passende Stellen (`assets/tutor-index-*.json`, aus Skript, Folien, Aufgabenblättern; **keine Lösungen**) und arbeitet **sokratisch**. Kosten trägt, wer einen Cloud-Schlüssel nutzt. Hinweis an Studierende: Eingaben gehen bei Cloud-Anbietern an diesen Anbieter (keine personenbezogenen Daten eingeben). Modell und Adresse sind einstellbar; kleine lokale Modelle antworten schwächer.

Alternative ohne Schlüssel bei den Studierenden: Proxy auf Hochschulserver (Schlüssel serverseitig, Rate-Limit) – nicht enthalten.

## Hinweise / Notes

- Rechtsstand der Vorlesung 14: 11.11.2026, vor Semesterbeginn prüfen; keine Rechtsberatung.
- Folien: komplexe Diagramme/Karten der Original-PPTX sind als Tabellen/Text vereinfacht.
- Musterlösungen sind nur deutsch.
- Lizenz / License: [CC BY 4.0](LICENSE) – Namensnennung: Prof. Dr. Heiko Tapken, Hochschule Osnabrück. Ausnahmen (Hochschul-Template/Logos, Drittbibliotheken) siehe `LICENSE`.
