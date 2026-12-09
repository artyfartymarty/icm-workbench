# Project Logbook

An agent skill that keeps a logbook of your project work in a **workbench**: your own local project wiki, where every project keeps its parts, its requirements, what you tried and why it worked or failed, and the decisions you made. Lessons from those tries distill into domain knowledge you can hand to other teams. It follows the open [Agent Skills](https://agentskills.io) format, so it works in any agent that reads `SKILL.md` (Claude Code, Codex, Gemini CLI, Cursor, GitHub Copilot and others).

A team wiki tells an agent about the business. It doesn't remember what you tried last month and why it failed, which part of the system is done, or what the next project should reuse. The workbench does. It is built on ICM (Interpretable Context Methodology): folders carry the structure, plain markdown carries the state, and an agent reads only the files the current step needs.

- Paper: [Interpretable Context Methodology: Folder Structure as Agent Architecture](https://arxiv.org/abs/2603.16021) (Van Clief & McDermott)
- Related skill: [icm-architect](https://github.com/RinDig/icm-architect), which designs any process into an ICM workspace

## The problem it solves

It is Thursday afternoon and an approach looks promising. You and your agent spend three hours on it, and it fails. Something about the failure feels familiar. It should: you tried the same thing in the spring, on another project, and it failed for the same reason. The commit said "revert". Nobody wrote down why.

An AI assistant makes this worse, not better. Every session starts from nothing. It doesn't know what was tried last month, which option you ruled out, or which requirement turned out to be wrong. So it proposes the approach that already failed, with full confidence, and either you catch it from memory or you pay for it again.

The same gap shows up in other places:

- You come back to a project after a month and can't tell where it stands or what was next.
- Someone asks why the system works the way it does, and the reason left with whoever decided.
- You join another team's project, and what you learned on the last one is in your head, where no agent can read it.

Here is the same week with a workbench:

| The moment | Without it | With it |
|---|---|---|
| You are about to try something | You find out it was tried before when it fails again | `find` shows the earlier try, in whichever project it happened, with its verdict and why it failed |
| A try finishes | The result lives in a chat that is gone tomorrow | The try is a dated page: the question, what counted as success before it ran, the result, the reason |
| You return after a month | You reread code and old messages to rebuild the picture | The project page says where each part stands and what is next, and `check` tells you if that page fell behind |
| Someone asks "why is it built this way?" | "I think we had a reason" | The decision is logged with who made it, what was rejected, and the try that is the evidence |
| You start the next project | You begin from zero, or from what you happen to remember | Lessons from earlier projects are already written down, each marked as proven twice, seen once, or still a guess |

What you learn stops leaving with the session. That is the difference between an agent that makes you faster at the work you already know and one that makes the next project start ahead of the last.

## What it does

Ten modes:

- **Setup**: makes the workbench, standalone or inside a repo you already work in.
- **Start**: asks what a new project is for, what done means and what its parts are, then stamps the pages.
- **Adopt**: reads an existing project read-only, finds its parts, recovers past tries and decisions from its history (each one cited; git is not required), and drafts the pages.
- **Review**: you read a one-minute summary of what was drafted and say what is wrong. It asks a handful of questions at most, writes your answers and corrections onto the pages, and clears the draft marks. Nothing counts as approved before it.
- **Shape**: looks for any kind of thing the project has many of and that several parts depend on. If keeping track of them is worth a page, it makes a **register**: one table with one row per thing, and columns chosen for that project. If the project already keeps such a list, it points to it instead.
- **Iterate**: searches every project for the same idea already tried, writes what counts as success before anything runs, waits for your OK, then records the result, the why and the next step.
- **Distill**: reads a project's tries, decisions and registers and proposes general lessons as domain topics. Each lesson has a fixed shape and a label that comes from the tries behind it; you approve each line.
- **Share**: turns a domain into a short, self-contained guide for one reader, with nothing private in it.
- **Status**: lists projects by work area with their next step and open questions, the tries waiting for an OK, and the drafts waiting for review.
- **Learn**: only when you ask, explains the ideas behind a project's work from what its logbook holds: its tries, its decisions and the domain topics it draws on, each tied to where it came from. It writes nothing.

A workbench has three layers. The **team wiki** holds business facts and stays in your team's repo; the workbench links them by id and never copies them. **Projects** hold applied work: each project has parts, each part has requirements, ideas and tries, and the project keeps its decisions and registers. **Domains** hold what you learned across projects, one note per topic.

No project type is built in. The parts and registers a project gets are decided from the project itself, and a list the project already keeps gets a pointer, not a second copy.

Each part carries a short list of requirements. A try names the requirement it tests, and a requirement changes only through a logged decision with the try as evidence, so the spec stays current and its history stays readable. Each project's index shows every requirement next to the latest try that tested it and that try's verdict.

Every finding in a domain is labelled and backed by tries: **best practice** held up in two or more projects, **finding** held up in one, **speculation** is not tested yet. The checker enforces the labels.

Every mode ends at a **check**: the script rebuilds the indexes and validates the files, then you review what the mode lists for you. When you aren't there, the agent drafts, marks the pages as waiting for your review, and runs nothing.

## Install

Keep the folder named `project-logbook`: a skill's name must match its folder.

| Agent | Put the `project-logbook/` folder in |
|---|---|
| Claude Code | `~/.claude/skills/` (all projects) or `.claude/skills/` in a project, or use the install command below |
| Codex | `~/.agents/skills/` or `.agents/skills/` in a repo |
| Gemini CLI | `~/.gemini/skills/` or `~/.agents/skills/`, or install it with `gemini skills install` and this repo's Git URL |
| Hermes Agent | `~/.hermes/skills/`, or list `~/.agents/skills` under `skills.external_dirs` in its config |
| Claude apps | zip the folder (the folder itself is the zip root) and upload it under Customize → Skills |
| Cursor, GitHub Copilot and other Agent Skills clients | that client's skills folder |
| Any other agent or model | give it the folder and say "use this skill", or paste `SKILL.md` and then each file it points you to |

To put the workbench inside a repo you already work in, such as your clone of a team wiki (needs Python 3 and git):

```
git clone https://github.com/artyfartymarty/project-logbook
python project-logbook/scripts/workbench.py install path/to/repo --dry-run
python project-logbook/scripts/workbench.py install path/to/repo
```

The dry run lists every change first. The install copies the skill to `.claude/skills/project-logbook/`, makes `workbench/` as its own git repo, and imports it through `CLAUDE.local.md` so Claude Code loads it in every session there. It never edits the repo's tracked files: the three paths go in `.git/info/exclude`, and a pre-commit guard refuses any commit that stages them. Run `install` again to update and `uninstall` to remove it; your `workbench/` folder is always kept.

To keep the workbench standalone instead:

```
python project-logbook/scripts/workbench.py init path/to/workbench
```

Run `init` on the same folder again to update it; your notes are kept.

Then ask your agent to "adopt this project", "start a project", or "what's on my plate".

## What's inside

- `SKILL.md`: the method. Load it first; it routes to the rest.
- `references/`: one file per mode, read only when that mode runs.
- `assets/templates/`: the blank pages a workbench copies, and its own `AGENTS.md` and `CONTEXT.md` (the schema).
- `scripts/workbench.py`: standard-library Python 3 that a workbench copies into `_tools/`. It stamps new pages, rebuilds the indexes, checks the files, searches past tries and decisions across projects, and commits. An agent without a shell can skip it.
- `CHANGELOG.md`: what each version changed. `python scripts/workbench.py --version` prints the one you have.
- `scripts/test_workbench.py`: the script's tests. Run `python -m unittest discover -s scripts`.

Built on ICM and on the invariants of icm-architect (MIT). Not affiliated with either. MIT licensed.
