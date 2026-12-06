# Changelog

What changed in each version. The version number lives in `scripts/workbench.py`; `python scripts/workbench.py --version` prints it, and `install` says which version it put in and which it replaced.

Numbers follow semantic versioning. Below 1.0 the file shapes and commands may still change between versions.

## 0.1.0 (2026-12-06)

The first numbered version.

- Modes: Setup, Start, Adopt, Shape, Iterate, Distill, Share, Status.
- A workbench with projects (parts, requirements, ideas, tries, decisions, registers) and domains (topics with labelled findings).
- Commands: `init`, `install`, `uninstall`, `new`, `index`, `check`, `status`, `find`, `commit`.
- `check` validates every page and prints notes for untested requirements, pages older than their newest finished try, and active projects with nothing recorded for 30 days.
- `install` puts the workbench inside a repo you already work in without touching its tracked files.
