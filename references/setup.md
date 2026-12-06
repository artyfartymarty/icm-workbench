# Setup and Start

## Set up a workbench (once)

Two placements. Ask which one the person wants if they haven't said.

**Inside a repo they already work in**, such as their clone of the team wiki. Run this from the skill folder, which is a clone of icm-workbench:

```
python scripts/workbench.py install <path to the repo> --dry-run
python scripts/workbench.py install <path to the repo>
```

Show the dry run first. It lists every change. The install then:

- copies the skill to `<repo>/.claude/skills/icm-workbench/`
- makes the workbench in `<repo>/workbench/` (`--folder` renames it) as its own git repo
- writes a block into `<repo>/CLAUDE.local.md` that imports the workbench's `AGENTS.md`. Claude Code loads that file beside `CLAUDE.md`, and the tracked `CLAUDE.md` is never edited.
- lists those three paths in `.git/info/exclude`, the repo's local ignore list. It is never pushed, so the host's `git status` stays clean.
- installs a pre-commit guard that refuses to commit them. An existing hook is left alone, and the guard is written beside it with the line that chains it in. If the repo uses a shared hooks folder (`core.hooksPath`), the guard is skipped and the run says so.

Running install again updates the skill and `_tools/workbench.py` and keeps every note. `uninstall` reverses all of it except the workbench folder.

**Standalone**, as its own folder, for example beside the team wiki clone:

```
python scripts/workbench.py init <folder> --title "<name>"
```

Then, with the person's OK, run `git init` there: tries and decisions are history worth keeping.

After either placement:

1. Fill `_shared/wiki.md`. Ask how they look things up in the team wiki and what the ids look like. If there is no team wiki, write "none".
2. Ask for their work areas, the functions they juggle (for example forecasting, automation, reporting). Write them under "My work areas" in the workbench's `AGENTS.md`, one per line. These are the `area:` values projects use.
3. Run `python _tools/workbench.py check` from the workbench. It must pass on the empty workbench. If the workbench is a git repo, make the first commit.
4. Tell them how to start a session. Inside a repo: start the agent in that repo as usual. Standalone beside the wiki: start in the workbench; with Claude Code, `claude --add-dir <wiki path>` also loads the wiki's skills.

## Start a project

1. Ask a few at a time:
   - What is the objective?
   - Who are the stakeholders, what do they want, and how do they judge it?
   - What does done mean?
   - Which area is it in?
   - What parts does the system have: stages, sub-workflows, components? One part is fine to start.
   - What does it have many of, such as integrations, data inputs, datasets or environments?
   - Which domains does it draw on?
2. Run `python _tools/workbench.py new project <slug> --area <area>`, then `new part <slug> <part>` for each part.
3. Fill the project page. Fill each part's page: its `description:`, what it does, where it stands ("not started" is a fine answer), and its inputs and outputs. Where the person doesn't know yet, write `unknown` and add an open question. Put the first things worth trying into each part's `ideas.md`.
4. Shape the project: follow [shape.md](shape.md) to decide whether what it has many of earns a register. A new project often has none yet.
5. Set `status: active` and a concrete `next:`.
6. Run `index`, then `check`. Check fails a page with template text once the project is past `idea`. Report the next step.
