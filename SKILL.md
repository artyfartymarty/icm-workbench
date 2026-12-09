---
name: project-logbook
description: Keep a project logbook: a workbench that is your own local project wiki (beside or inside your team's wiki repo) where every project keeps its parts, what you tried and why it worked or failed, and its decisions, and where lessons distill into domain knowledge you can hand to other teams. It fits itself to each project, so the parts and pages it builds come from what that project is. Use for "workbench this", "adopt this project", "bring this project into my workbench", "ICM this project", "start a project", "shape this project", "plan a try", "log what I tried", "that didn't work", "review the drafts", "what's on my plate", "what should I learn from this project", "distill what we learned", "write a guide for another team". Works for any project that has parts.
license: MIT
---

# Project Logbook

A workbench is one local folder holding every project you work on and what you learn across them: your own project wiki, separate from the team's, with a small wiki inside it for each project. It runs on ICM (Interpretable Context Methodology): folders carry the structure, plain markdown carries the state, and an agent reads only the files the current step needs. A person can open any folder and see where things stand.

## Three layers, three homes

- **Team wiki** (optional, outside the workbench): current business facts. The workbench links them by id and never copies them.
- **Projects**: applied work. Each project has **parts**, one per job its system does. Each part has its **requirements** (a short spec that changes as the project learns), **ideas** and **tries** (experiments, tests or changes). Each project keeps its **decisions**, and may keep **registers**: table pages for whatever it has many of.
- **Domains**: what you learned across projects, with one note per **topic**. Every finding is labelled best practice, finding or speculation, and backed by linked tries.

**The project decides the structure.** No part or register is fixed in advance. Adopt and Start read what the project is and build the pages it needs, so two projects of different kinds end up with different pages. Each new project reuses the shapes that earlier projects of its kind settled on.

Knowledge moves one way. A project's tries, decisions and registers are **distilled** into domain topics. A domain is **shared** as a guide for another team. A short, proven procedure can be offered to the team wiki as a skill.

```
<workbench>/
├─ AGENTS.md            entry: where things live, routing, session routine
├─ CONTEXT.md           the file shapes, status values and rules: the schema
├─ _shared/wiki.md      how to reach the team wiki
├─ _templates/  _tools/workbench.py
├─ projects/_index.md   generated: every project by work area, status, next step, what is waiting
├─ projects/<project>/  CONTEXT.md, decisions.md, _index.md, <register>.md, parts/<part>/{CONTEXT.md, ideas.md, tries/}
├─ domains/<domain>/    CONTEXT.md, _index.md, <topic>.md
└─ exports/             guides for other teams (products, regenerated)
```

The file shapes live in one place: the workbench's own `CONTEXT.md`, which Setup copies from [assets/templates/workbench/CONTEXT.md](assets/templates/workbench/CONTEXT.md). Inside a workbench, its copy is the one in force. Read it before writing any workbench file.

## Find the workbench, then pick the mode

A workbench is a folder holding `AGENTS.md`, `projects/` and `_tools/workbench.py`. If one was installed into the repo you are in, `CLAUDE.local.md` names its folder. A standalone one is the folder you were started in, or the one the person names. If there is none, run Setup. If its work areas (in `AGENTS.md`) or its wiki page (`_shared/wiki.md`) are still unfilled, finish Setup's last steps before any other mode.

| The person says | Mode | Read |
|---|---|---|
| "set up my workbench", "install it into this repo", no workbench yet | Setup | [references/setup.md](references/setup.md) |
| "start a project", "new project X" | Start | [references/setup.md](references/setup.md), section Start a project |
| "workbench this", "adopt this project", "ICM this project", pointing at an existing repo or folder | Adopt | [references/adopt.md](references/adopt.md) |
| "review the drafts", "go through the open questions", "I'm back", a project listed under drafts waiting for review | Review | [references/review.md](references/review.md) |
| "shape this project", "list what this project has many of", "what does this project need", a project that has outgrown its pages | Shape | [references/shape.md](references/shape.md). Adopt and Start also run it as a step. |
| "plan a try", "let's test X", "log what I tried", "that didn't work" | Iterate | [references/iterate.md](references/iterate.md) |
| "distill", "what did we learn", a project milestone or ending | Distill | [references/distill.md](references/distill.md) |
| "write this up for another team", "guide for X" | Share | [references/share.md](references/share.md) |
| "what's on my plate", "where was I" | Status | run `python _tools/workbench.py status`, then summarize by area: active projects with their next step, tries waiting for an OK, and drafts and open questions waiting for review |
| "what should I learn from this", "explain the ideas behind this project" | Learn | only when the person asks; no other mode adds teaching to its report. Read the project page, its `_index.md` and `decisions.md`, the tries they point to, and the topics of the domains in its `domains:`. In the chat, explain the few ideas the person needs to follow that work, each tied to the try, decision or topic it comes from, and say where the logbook holds nothing on it. Write nothing: a lesson worth keeping goes through Distill. |

## Rules in every mode

1. **Write only inside the workbench.** A project you adopt, the team wiki, and every other folder are read-only unless the person says otherwise in this conversation. Never run, move, rename or delete their files. A scratch file you need while working goes in the system's temp folder, never in a project or a team repo.
2. **One home per fact.** A business fact goes by wiki id, method knowledge by domain topic, and each try lives in exactly one part. Link instead of copying.
3. **Pointers, not data.** Name the table, file, query or commit. Never copy rows, customer lists, credentials or personal data into the workbench. Leave closed any file whose name says it holds secrets, such as `.env` or a login, key or token file. If you meet secrets anyway, say where they are, not what they are.
4. **Plan before running.** A try states what counts as success before it runs, and the person OKs the plan.
5. **History only grows.** Tries and decisions are added, never rewritten. A failed try stays: it is the most useful record. A page you drafted yourself is yours to correct until the person has reviewed it.
6. **Don't guess.** Write `unknown`, and cite where every recovered fact came from. Open a question only for a gap that the person alone can fill and whose answer changes the pages or the next step. One question covers every gap that one answer would settle.
7. **Domains change only with the person's OK.** You draft the edits; they approve.
8. **Every mode ends at a check.** Run `python _tools/workbench.py index`, then `check`, and fix what it reports. Save with `python _tools/workbench.py commit "<what changed>"`, which commits only when the workbench is its own git repo. Never run `git add` or `git commit` for the workbench yourself: it may sit inside a repo that isn't yours to write to. Then the person reviews what the mode lists for them. If `commit` prints "not committed", the mode is still finished: tell the person nothing was saved and why.
9. **Load only what the step needs.** Keep a step to its pages, its part, and the topics it cites, under about 8,000 tokens. Never read every project. The modes that survey are the exception: Adopt's inventory, Shape run on its own, Distill gathering tries, and Share reading one domain. They read in several passes, indexes and headings first, then only the sections they need.
10. **Record who decided.** A decision says who made it. An agent's suggestion, yours included, is never written down as the person's decision.
11. **If the person isn't there, draft and say so.** Where a mode says to propose and wait:
    - Write the draft, and add one open question to the project page asking for the review. It asks for the review and nothing else. What was recovered but not confirmed is marked where it stands and is covered by the review: it gets no question of its own.
    - Mark each page you drafted, `decisions.md` included, with one line under its heading: "Draft, waiting for review (open question Q<n>)." Tries and `ideas.md` don't take the line: a recovered try is covered by its project's question, and a planned try is marked by its status alone.
    - Where a step needs something only the person knows, such as their work areas, and no answer is on file, stop that step and report it.
    - A draft is never recorded as approved, and a planned try is never run.
    - Domains are the exception: nothing is written there without the person's OK (rule 7), so put the proposed lines in your report.

    Drafts are cleared in Review, with the person.
12. **Ask little, and ask once.** Read before you ask: never ask what a page, a source or this conversation already answers, and never ask one matter twice in other words. Say what you found or what you would do, and let the person correct it, instead of asking for a yes on each item. What only the person knows goes into one short round: four questions at most, in plain words. A second round is only for something an answer newly raised. What can wait stays an open question on its page and is asked when its answer is needed.

## Scripts

`scripts/workbench.py` is standard-library Python 3 (tested on 3.11 and 3.14). Setup copies it into the workbench as `_tools/workbench.py`, and every command runs from the workbench root:

- `index`: rebuild every generated `_index.md`. A project's index lists its parts, each requirement with the latest try that tested it, its registers, its latest tries and the pages still marked as drafts.
- `check`: frontmatter, status values, work areas, register columns, finding labels and evidence, requirement and question ids, try dates, an `updated:` stamp later than the clock, draft lines left on a reviewed page, template text left in a page that should be filled, and links that must resolve. It also prints notes that don't fail it: requirements nothing has tested, pages older than their newest finished try, and active projects with nothing recorded for 30 days.
- `status`: what's on your plate: each project's next step and open questions, tries waiting for an OK, and drafts waiting for review.
- `find <words>`: every try and decision, in any project, that mentions all the words, with its verdict. Words inside quotes are matched as one phrase. Run it before planning a try.
- `new project|part|try|register|domain|topic|guide`: stamps a template and never overwrites.
- `commit "<message>"`: rebuilds the indexes, runs the check and commits, only if the check passes and the workbench is its own git repo.

From the skill folder itself, `init` makes a standalone workbench and `install` injects one into a git repo. Running either again updates the workbench it made and keeps every note. An agent without a shell copies templates by hand and checks links by reading them.

## Where it doesn't fit

Shared team writing belongs in the team wiki. Real-time collaboration needs other tools. Comparing metrics across hundreds of runs belongs in an experiment tracker; link its runs from tries. This workbench is for one person's projects and the reasoning behind them.

Built on ICM: Van Clief and McDermott, *Interpretable Context Methodology: Folder Structure as Agent Architecture*, arXiv:2603.16021.
