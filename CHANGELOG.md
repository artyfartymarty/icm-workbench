# Changelog

What changed in each version. The version number lives in `scripts/workbench.py`; `python scripts/workbench.py --version` prints it, and `install` says which version it put in and which it replaced.

Numbers follow semantic versioning. Below 1.0 the file shapes and commands may still change between versions.

## 0.2.2 (2026-12-08)

- **Learn**, a tenth mode, and the only one that teaches. Only when the person asks, it explains the ideas behind a project's work from what the logbook holds (tries, decisions and domain topics), each tied to where it came from, and writes nothing. No other mode adds teaching to its report.

## 0.2.1 (2026-12-08)

Fewer questions. A review used to walk the person through every open question, part, requirement and register, and some things were asked twice.

- A new rule holds in every mode: **ask little, and ask once.** Read before asking. Never ask what a page, a source or the conversation already answers, and never ask one matter twice. Say what was found and let the person correct it. One round holds four questions at most.
- **Adopt** opens a question only for what the person alone can say and what changes the pages or the next step: five at most, the one that asks for the review included. Anything else it could not establish is marked where it stands. What has to be checked on a live system becomes an idea for a try. With the person there, Adopt goes straight into Review instead of reporting first.
- **Review** is one summary, short enough to read in a minute, and one round of questions. What the person does not correct stands as drafted.
- **Setup** asks its two things together. **Start** asks three: what the project is for and what done means, which area, and the parts.
- **Shape** drafts its registers inside Adopt and Start instead of proposing them in two steps: the review covers them.

Rehearsed twice: a fresh agent adopted and reviewed a small throwaway project with four questions in one message, and a second one, after the fixes the first run pointed to, with two. Under 0.2.0 the same project had ended with ten.

## 0.2.0 (2026-12-06)

Rehearsed end to end before release: fresh agents took two small throwaway projects through the whole loop (Adopt, Start, Review, tries, a requirement change, and a Distill across both). Where they had to guess, the instructions now say what to do.

- **Review mode.** The person goes through what was drafted: answers are written onto the pages, recovered tries and decisions are corrected, and the draft lines come off. Nothing counts as approved before it.
- Questions carry ids that are never reused (`- Q3: ...`). An answered question moves to "Answered questions" with its date and answer.
- `status` and the project list show the drafts waiting for review beside the tries waiting for an OK.
- Each project's index holds a requirements table (every requirement with the latest try that tested it and that try's verdict) and names the pages still marked as drafts.
- A try can test a requirement on another part of its project, written `<part>/R1`.
- A requirement that is taken off keeps its id: `- R1: dropped YYYY-MM-DD. Was: ...`.
- `check` also fails an `updated:` stamp later than the clock, a draft line whose question was answered, and a question id that sits in both lists.
- `find` matches words inside quotes as one phrase.
- Links are taken out of text copied into an index, where they would point somewhere else.
- A topic whose Open questions say "None yet." is counted as having none.
- `init` on a workbench that exists says it updated it: that is how a standalone workbench is updated.
- Adopt confirms it left the project untouched with git commands that write nothing to the repo (`git --no-optional-locks status --porcelain`). Plain `git status` and `git diff` refresh the index file.
- The instructions for every mode were tidied into shorter steps.

## 0.1.0 (2026-12-06)

The first numbered version.

- Modes: Setup, Start, Adopt, Shape, Iterate, Distill, Share, Status.
- A workbench with projects (parts, requirements, ideas, tries, decisions, registers) and domains (topics with labelled findings).
- Commands: `init`, `install`, `uninstall`, `new`, `index`, `check`, `status`, `find`, `commit`.
- `check` validates every page and prints notes for untested requirements, pages older than their newest finished try, and active projects with nothing recorded for 30 days.
- `install` puts the workbench inside a repo you already work in without touching its tracked files.
