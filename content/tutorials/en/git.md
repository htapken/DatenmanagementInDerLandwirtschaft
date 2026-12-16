---
title: "Tutorial: Git for reproducible submissions"
---
**What for:** Git records who changed what and when. In groups of two it avoids overwritten files, and it is one of the four building blocks of reproducibility (L13: code in Git). **Tool:** `git` and optionally an account at GitHub.

## The principle

A **repository** is a folder whose history Git manages. A **commit** is a saved state with a description. With `git add` you choose which changes go into the next commit (the **staging area**) and save them with `git commit`. Every commit has an identifier to which you can return at any time.

## 1. Install and set up once

Install Git from git-scm.com (Windows, macOS) or with the package manager (Linux). Then enter your name and e-mail address:

```bash
git config --global user.name "Your Name"
git config --global user.email "your.address@hs-osnabrueck.de"
git --version
```

## 2. Create a repository

```bash
cd my-project
git init
```

First create a file `.gitignore`. It names files that do not belong in the repository:

```
.venv/
__pycache__/
.ipynb_checkpoints/
*.env
```

The virtual environment, Jupyter intermediate states and files with credentials never belong in it.

## 3. The daily routine

```bash
git status                       # what has changed?
git add uebung01.ipynb 01_ddl.sql
git commit -m "Exercise 1: schema and first queries"
git log --oneline                # show history
```

Write commit messages that say in one sentence **what** and **why** was changed. "Fix" or "changes" will not help later.

## 4. Working with the group via GitHub

One person creates a repository on github.com (private, only the group has access) and gives the partner access. Then:

```bash
git clone https://github.com/GROUP/exercises.git   # get a copy (once)
git pull                                           # fetch the others' state
git add .
git commit -m "Exercise 2: areas in four systems"
git push                                           # upload your own state
```

Always run `git pull` before `git push`. With changes in the same file Git demands a merge. This is a **merge conflict**: Git marks the places with `<<<<<<<` and `>>>>>>>`, you decide which version stays, save, and run `git add` and `git commit`. Divide the work so that you do not both write to the same notebook at the same time.

## 5. Back to an earlier state

```bash
git restore uebung01.ipynb                 # discard unsaved changes
git checkout <identifier> -- uebung01.ipynb   # get a file from an older commit
```

## 6. No passwords and no raw data in Git

A password that has been uploaded once stays in the history even if you delete the file later. Therefore never put credentials in code or notebook. Use placeholders or environment variables (`os.environ["DB_PASSWORT"]`) and list such files in `.gitignore`. Large raw data do not belong in the repository either; note source and hash instead (L11). If a password was uploaded anyway, change it immediately, because deleting it in the next commit is not enough.

## Typical pitfalls

- **"Please tell me who you are":** `user.name` and `user.email` are not set yet (step 1).
- **`git push` is rejected:** somebody has uploaded something in the meantime. First `git pull`, then `git push`.
- **Notebooks produce huge differences:** notebooks contain outputs and counters. Run *Restart Kernel and Run All Cells* before committing so that differences stay small.
- **The folder `.venv` is in the repository:** add it to `.gitignore` and remove it from tracking with `git rm -r --cached .venv`.

**Next:** [Python environment](python-umgebung.html) · [Slides L13](../folien/vl13.html) · [Learning path, exercise 10](../lernpfade/pfad-10.html)
