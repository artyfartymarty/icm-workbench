# Setup and Start

## Set up a workbench (once)

Two placements. Ask which one the person wants if they haven't said.

**Inside a repo they already work in**, such as their clone of the team wiki. Run this from the skill folder, which is a clone of project-logbook:

```
python scripts/workbench.py install <path to the repo> --dry-run
python scripts/workbench.py install <path to the repo>
```

Show the dry run first. It lists every change. The install then:

- copies the skill to `<repo>/.claude/skills/project-logbook/`
- makes the workbench in `<repo>/workbench/` (`--folder` renames it) as its own git repo
- writes a block into `<repo>/CLAUDE.local.md` that imports the workbench's `AGENTS.md`. Claude Code loads that file beside `CLAUDE.md`, and the tracked `CLAUDE.md` is never edited. If the repo has an `AGENTS.md` and no `CLAUDE.md`, the block imports that `AGENTS.md` too, because Claude Code stops reading it on its own once a `CLAUDE.local.md` exists.
- lists those three paths in `.git/info/exclude`, the repo's local ignore list. It is never pushed, so the host's `git status` stays clean.
- installs a pre-commit guard that refuses to commit them. An existing hook is left alone, and the guard is written beside it with the line that chains it in. If the repo uses a shared hooks folder (`core.hooksPath`), the guard is skipped and the run says so.

Running install again updates the skill, `_tools/` and `_templates/`, updates the rules page unless the person edited it, and keeps every note. `uninstall` reverses all of it except the workbench folder.

**Standalone**, as its own folder, for example beside the team wiki clone:

```
python scripts/workbench.py init <folder> --title "<name>"
```

Then, with the person's OK, run `git init` there: tries and decisions are history worth keeping. If the person isn't there, skip it and say so in your report.

Running `init` on the same folder again updates `_tools/` and `_templates/`, updates the rules page unless the person edited it, and keeps every note.

After either placement:

1. Ask two things together, unless the person has already said: how they look things up in the team wiki and what its ids look like, and what their work areas are, the functions they juggle. Fill `_shared/wiki.md` from the first, or write "none" if there is no team wiki. Write the areas under "My work areas" in the workbench's `AGENTS.md`, one per line. These are the `area:` values projects use.
2. Run `python _tools/workbench.py check` from the workbench. It must pass on the empty workbench. Then save with `python _tools/workbench.py commit "Set up the workbench"`. It commits only when the workbench is its own git repo, and says so when it isn't.
3. Tell them how to start a session. Inside a repo: start the agent in the repo's root as usual. Started in a subfolder, Claude Code may ask once to approve the workbench import; a declined import stays off. Standalone beside the wiki: start in the workbench; with Claude Code, `claude --add-dir <wiki path>` also loads the wiki's skills.

## Start a project

1. Ask in one go, and only what the person has not already said:
   - what the project is for, and what done means
   - which area it is in, when the workbench has more than one
   - what parts the system has. One part is fine to start.

   That is all Start asks. Other people with a stake in the project are written down when the person names them: a project they call their own has them as its one stakeholder. Shape finds what the project has many of, and Distill raises domains.
2. Run `python _tools/workbench.py new project <slug> --area <area>`, then `new part <slug> <part>` for each part. The area is one of the work areas in `AGENTS.md`. Each heading is stamped from its slug: rewrite it in plain words.
3. Fill the project page. Fill each part's page: its `description:`, what it does, its requirements where the person stated any (otherwise "none stated yet"), where it stands ("not started" is a fine answer), and its inputs and outputs. Where the person doesn't know yet, write `unknown`, with an open question only where rule 6 calls for one. Put the first things worth trying into each part's `ideas.md`.
4. Shape the project: follow [shape.md](shape.md) to decide whether what it has many of earns a register. A new project often has none yet.
5. Set `status: active` and a concrete `next:`.
6. Run `index`, then `check`. Check fails a page with template text once the project is past `idea`. Save with `python _tools/workbench.py commit "Start <project>"`, then report the next step.

If the person isn't there, or answered only part of step 1:

- Fill the pages from what they said and from the project's own documents, and cite each source. For what neither gives, write `unknown`, with an open question only where rule 6 calls for one.
- The pages are drafts. Add one open question asking for the review, and put the draft line (rule 11) under the heading of each page you filled. A `decisions.md` with no entry yet takes no line.
- Only a missing area stops the mode, when the workbench has more than one: `new project` needs it, and it is the person's to name.
