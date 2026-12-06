# icm-workbench

An agent skill that runs your project work as an **ICM workbench**: your own local project wiki, where every project keeps its parts, what you tried and why it worked or failed, and the decisions you made, and where those lessons distill into domain knowledge you can hand to other teams. It fits itself to each project: point it at one and it builds the pages that project needs. It follows the open [Agent Skills](https://agentskills.io) format, so it works in any agent that reads `SKILL.md` (Claude Code, Codex, Gemini CLI, Cursor, GitHub Copilot and others).

It is built for the person who juggles several projects across several kinds of work (automation workflows, forecasting models, data pipelines, dashboards) and whose team already keeps a wiki of business facts. The wiki tells an agent about the business. It doesn't remember that you tried a change last month and why it failed, who the project is for, which part of the system is done, or what you learned that the next project should reuse. The workbench does.

- Method: [Interpretable Context Methodology: Folder Structure as Agent Architecture](https://arxiv.org/abs/2603.16021) (Van Clief & McDermott). Folders carry the structure, plain markdown carries the state, and an agent reads only the files the current step needs.
- Sibling skill: [icm-architect](https://github.com/RinDig/icm-architect), which designs any process into an ICM workspace. icm-workbench is one such workspace, made reusable.

## Three layers, three homes

| Layer | Holds | Lives in |
|---|---|---|
| Team wiki (optional) | current business facts: customers, systems, teams, metrics | your team's repo. The workbench links them by id and never copies them. |
| Projects | applied work, one small wiki per project. Each project has **parts** (a pipeline stage, a sub-workflow, a model, a dashboard). Each part has **ideas** and **tries**. Each project keeps its **decisions**, and **registers** for whatever it has many of. | `projects/` |
| Domains | what you learned across projects, one note per **topic** (a method, a model, a pitfall). Every line is labelled and backed by tries. | `domains/` |

Knowledge moves one way:

```mermaid
flowchart LR
  W[Team wiki<br/>business facts] -. linked by id .-> P[Project<br/>parts, registers, tries, decisions]
  P -- distill --> D[Domain<br/>topics with labelled findings]
  D -- share --> G[Guide for another team]
  D -. offer, if short and proven .-> S[Skill in the team wiki]
```

Every line in a domain topic carries a label that the checker enforces:

- **best practice**: held up in at least two projects, with a linked try from each.
- **finding**: held up in one project, with the try linked.
- **speculation**: not tested yet. Says why it's believed and names the try that would test it.

That is what makes a guide for a teammate on another scope trustworthy: they can see which advice is proven, which is one result, and which is a hunch.

## It fits itself to each project

No project type is built in. When you point the skill at a project, it reads what is there and decides two things from it:

- **The parts.** One per job the system does: intake, routing and notification for an automation, or data, model and evaluation for a forecast.
- **The registers.** A register is one table page for one kind of thing the project has many of, with one row per thing. The skill looks for what repeats across the parts, proposes a register for each kind that earns one, and picks columns that matter for that project.

| Point it at | It may propose | With a column such as |
|---|---|---|
| an automation with workflows and services | `integrations.md`: the outside systems it calls | what happens when the call fails |
| a forecast or model | `inputs.md`: every data input | when each value becomes known |
| a data pipeline | `datasets.md` | who owns it and when it refreshes |
| an app or service | `environments.md` | who can reach it |

These are examples, not a menu: the project decides. When a second project needs the same register, it reuses the first one's columns, so the workbench fits your kinds of work a little better with every project you add.

It also says no. A list the project already keeps in one place gets a pointer, not a second copy, and many projects end up with one register or none.

Two test projects, each adopted by an agent that had only this skill to go on:

| The project | Parts | Registers it built | Columns it chose for them |
|---|---|---|---|
| a forecasting research repo with git history | 7 | data inputs (21 rows) | known from, covers, used as |
| a self-hosted assistant stack with no git, 19 workflows and 15 services | 7 | workflows, services, integrations | trigger, calls, file matches the running copy; port, starts with, memory; used by, signs in with, fails how |

In the first it turned down ten other candidate lists, mostly because the project or its tries already held them.

## What it does

| You say | Mode | What happens |
|---|---|---|
| "set up my workbench", "install it into this repo" | Setup | makes the workbench, standalone or inside a repo you already work in |
| "start a project" | Start | asks objective, stakeholders, done-means and parts, then stamps the pages |
| "workbench this", "adopt this project", "ICM this project" | Adopt | reads an existing repo or folder **read-only**, finds its parts, recovers past tries and decisions from commits, notes, handoffs and dated files (each one cited; git is not required), drafts the project pages, and builds the registers that project needs |
| "shape this project", "list its integrations" | Shape | finds what a project has many of and gives each kind that earns it a register. Adopt and Start run it as a step. |
| "plan a try", "let's test X", "that didn't work" | Iterate | writes what counts as success *before* anything runs, waits for your OK, then records the result, the why and the next step |
| "distill what we learned" | Distill | proposes general lessons from the tries into domain topics, labelled honestly; you approve each line |
| "write a guide for another team" | Share | turns a domain into a short, self-contained guide for one reader, with an "apply this to your scope" checklist and nothing private in it |
| "what's on my plate", "where was I" | Status | active projects by work area, their next step, and tries waiting for an OK |

It works with spec-driven development without freezing the spec. Each part page carries a short numbered list of requirements, each with how you would know it is met. A try names the requirement it tests. When a result shows a requirement was wrong, the agent asks before changing it and logs the change with the try as evidence, so the spec stays current and you can still read how it got there. `check` notes any requirement on an active part that nothing has tested yet.

Every mode ends at a check: the script rebuilds the indexes and validates the files, then you review what the mode lists for you. When you aren't there, the agent drafts, marks the pages as waiting for your review, and runs nothing.

## The workbench it builds

```
workbench/
├─ AGENTS.md            entry: where things live, routing, session routine
├─ CONTEXT.md           the schema: file shapes, status values, labels, rules
├─ _shared/wiki.md      how to reach the team wiki (or "none")
├─ _templates/          blank pages the script stamps
├─ _tools/workbench.py  index, check, status, new, commit
├─ projects/
│  ├─ _index.md         generated: every project by area, its status and next step, tries waiting
│  ├─ order-intake/     an automation: one part per job it does
│  │  ├─ CONTEXT.md     objective, stakeholders, done means, business context, sources
│  │  ├─ decisions.md   append-only: what was decided, by whom, why, what was rejected
│  │  ├─ integrations.md   a register: each outside system it calls, the trigger, what happens on failure
│  │  └─ parts/
│  │     └─ validate-order/
│  │        ├─ CONTEXT.md   what this part does and where it stands
│  │        ├─ ideas.md     things worth trying, ticked off as tries happen
│  │        └─ tries/2026-03-04-retry-with-backoff.md   question, plan, result, why, next
│  └─ demand-forecast/  a model: parts for data, features, training and backtesting
│     ├─ inputs.md      a different register: each data input and when its values become known
│     └─ ...
├─ domains/
│  └─ forecasting/
│     ├─ CONTEXT.md     scope, the kinds of topic it holds, start here
│     └─ evaluation-folds.md   what it is, how I apply it, findings (labelled), open questions
└─ exports/             guides for other teams: products, regenerated, never linked into the workbench
```

A project can be anything with parts: an n8n system with several sub-workflows, a model with data prep, features, training and evaluation stages, a pipeline, an app. The two projects above have different pages because they are different kinds of work. Neither layout was built in.

## Install

Keep the folder named `icm-workbench`: a skill's name must match its folder.

| Agent | Put the `icm-workbench/` folder in |
|---|---|
| Claude Code | `~/.claude/skills/` (all projects) or `.claude/skills/` in a project, or use the install command below |
| Codex | `~/.agents/skills/` or `.agents/skills/` in a repo |
| Gemini CLI | `~/.gemini/skills/` or `~/.agents/skills/`, or install it with `gemini skills install` and this repo's Git URL |
| Hermes Agent | `~/.hermes/skills/`, or list `~/.agents/skills` under `skills.external_dirs` in its config |
| Claude apps | zip the folder (the folder itself is the zip root) and upload it under Customize → Skills |
| Cursor, GitHub Copilot and other Agent Skills clients | that client's skills folder |
| Any other agent or model | give it the folder and say "use this skill", or paste `SKILL.md` and then each file it points you to |

### Inject it into a repo you already work in

If your team has you clone a wiki repo and start your agent there, install the workbench *inside* that clone so every session gets both the business context and your own. The only requirements are Python 3 (standard library only; tested on 3.11 and 3.14) and git.

```
git clone https://github.com/artyfartymarty/icm-workbench
python icm-workbench/scripts/workbench.py install path/to/team-wiki --dry-run
python icm-workbench/scripts/workbench.py install path/to/team-wiki
```

The dry run lists every change before anything is written. The install:

| Change | Why |
|---|---|
| copies the skill to `.claude/skills/icm-workbench/` | Claude Code finds project skills there |
| makes `workbench/` as its own git repo | your tries and decisions keep their own history, separate from the team's |
| writes a marked block into `CLAUDE.local.md` that imports `@workbench/AGENTS.md` | Claude Code loads `CLAUDE.local.md` beside `CLAUDE.md`, so every session there sees your workbench. If the repo has an `AGENTS.md` and no `CLAUDE.md`, the block imports that too, because Claude Code stops reading `AGENTS.md` on its own once a `CLAUDE.local.md` exists. |
| lists those three paths in `.git/info/exclude` | a local ignore list that is never pushed: the team repo's `git status` stays clean |
| installs a pre-commit guard | refuses any commit that stages your workbench, `CLAUDE.local.md` or the skill. An existing hook is left alone and the guard is written beside it with the one line that chains it in. A shared hooks folder (`core.hooksPath`) is skipped and reported. |

**It never edits the team's tracked `CLAUDE.md`.** A changed tracked file shows up in every `git status`, gets in the way of `git pull --rebase` and the team's own publish scripts, and one careless `git add -A` would push your private notes to everyone. `CLAUDE.local.md` gives the same loading with none of that risk. The tradeoff: other agents (Codex, Cursor) don't read `CLAUDE.local.md`, so outside Claude Code you point them at `workbench/AGENTS.md` yourself.

Start Claude Code in the repo's root. Started in a subfolder, it may ask once to approve the workbench import; approve it, because a declined import stays off.

To update, pull your clone and run `install` again. The skill, `_tools/` and `_templates/` are refreshed, the rules page (`workbench/CONTEXT.md`) is updated unless you edited it, and every note is kept. To remove it, run `uninstall`: it reverses everything except the `workbench/` folder, which is yours.

### Or keep it standalone

```
python icm-workbench/scripts/workbench.py init path/to/workbench --title "My workbench"
```

Start your agent in that folder. With Claude Code, `claude --add-dir path/to/team-wiki` also loads the wiki's skills.

Then ask your agent to "adopt this project" with a path, "start a project", or "what's on my plate".

## Commands

From a workbench (`python _tools/workbench.py ...`):

| Command | Does |
|---|---|
| `new project <slug> --area <area>` | stamps a project page and its decisions log |
| `new part <project> <part>` | stamps a part with its ideas list and tries folder |
| `new try <project> <part> <slug> [--date YYYY-MM-DD]` | stamps a dated try (use `--date` when recording past work) |
| `new register <project> <slug>` | stamps a register: a table page for one kind of thing the project has many of |
| `new domain <slug>` / `new topic <domain> <slug> --kind <kind>` | stamps a domain or a topic |
| `new guide <domain> <reader>` | stamps a guide for another team in `exports/` |
| `index` | rebuilds every generated `_index.md` |
| `check` | frontmatter, status values, work areas, verdicts, try dates, register columns, finding labels and evidence, template text left in a page that should be filled, broken links, self-contained exports; exits 1 on any problem |
| `commit "<message>"` | rebuilds the indexes, runs the check, then commits. It refuses while the check fails, and it commits only when the workbench is its own git repo, never into a repo it merely sits inside. |
| `status` | what's on your plate |

From the skill folder: `init`, `install`, `uninstall` (with `--folder`, `--title`, `--dry-run`, `--no-git`, `--no-hook`).

## What's inside

- `SKILL.md`: the method. Load it first; it routes to the rest.
- `references/`: one file per mode (setup, adopt, shape, iterate, distill, share), read only when that mode runs.
- `assets/templates/`: the blank pages and the workbench's own `AGENTS.md` and `CONTEXT.md` (the schema).
- `scripts/workbench.py`: standard-library Python, copied into each workbench as `_tools/workbench.py`. An agent without a shell can skip it and copy templates by hand.
- `scripts/test_workbench.py`: run `python -m unittest discover -s scripts` from this folder (the install tests need git).

## Where it doesn't fit

Shared team writing belongs in the team wiki. Comparing metrics across hundreds of runs belongs in an experiment tracker: link its runs from tries. This is one person's working memory for their projects and the reasoning behind them.

## Credits

Built on ICM (Van Clief and McDermott), and on the invariants of [icm-architect](https://github.com/RinDig/icm-architect) (MIT): `AGENTS.md` as the entry, `CONTEXT.md` as the contract, one home per fact, generated indexes, every step ending at a check. Not affiliated with either.

MIT licensed.
