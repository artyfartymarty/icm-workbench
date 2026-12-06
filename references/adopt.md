# Adopt an existing project

Bring a project that already exists into the workbench. It could be a repo, a folder of notebooks, an automation stack with several workflows, or a pile of documents. Adopt reads the project and writes only inside the workbench. The project itself is never run, edited, moved or deleted.

## 1. Inventory (read-only)

- **List the tree.** Skip `.git`, virtual environments, `node_modules`, build output, caches and bulk data. Note what each area holds: code, results, data, docs, config or notes.
- **Read the entry points.** That means the README, docs, handoff or notes files, the top of each main script or workflow file, and the test names. For a long document, list its headings first (`grep -n "^#"`), then read the sections that hold history, results and next steps.
- **Read the history.** Start with `git log --reverse --format="%h %ad %s" --date=short`; use `git show --stat <hash>` for the commits that changed direction. Also read dated result files, changelogs, and any notes elsewhere the person points to, such as a notes app, a ticket or a wiki page.
- **Check the size.** The inventory may span several reads; the budget in rule 9 applies to each page you write, not to the inventory. If the project is too large even so, ask which part to adopt first. If the person isn't there to ask, adopt the parts with the most history first and list the rest as an open question.
- **Read-only git only.** Use `git log`, `git show`, `git diff` and `git ls-files`. Not `git status`: it can rewrite the index file.

## 2. Find the parts

Group the files by the job they do in the system, for example data, features, model, evaluation and delivery for a model, or one part per sub-workflow for an automation. Aim for three to seven parts. Name them by job, never by file.

Create the project with `python _tools/workbench.py new project <slug> --area <area>`, then make each part with `new part <slug> <part>`. In the project page's Sources section, write a table with one row per part: the part, then its files and folders. That table is the map from the workbench back to the code.

## 3. Recover the tries

A try is anything attempted that had an outcome: an experiment, a variant, a rewrite or an abandoned approach. Evidence for one:

- commits such as "try X", "revert", "switch to" or "drop"
- result files and printed outputs
- notes saying something like "didn't work" or "worse than"
- versions of the same script (`step3.py`, `step3b.py`)
- rules that were fixed before a run

For each try:

1. Run `python _tools/workbench.py new try <project> <part> <slug> --date <when it happened>`. Use the commit date from `git log`; if another source gives a different date, note it in the Result.
2. Fill `description:` with the question it asked, in one line.
3. Fill the Question, the Plan (what was done) and the Result. For "Success means", cite the bar if one was set before the run; otherwise write "not recorded before the run".
4. Fill Why. Label a guess as a guess.
5. Set `status: done` and a verdict.

One try tests one change. A run that tested several variants becomes one try per variant, each with its own verdict; a screen of many candidates is one try whose Result gives the counts.

Cite the source of every claim inline, for example (commit abc1234), (results/summary.csv) or (README, Phase A). If the outcome was never recorded, the verdict is `unclear` and Why says so. Never invent numbers, and never round or paraphrase one into a new number.

On the first pass, write up about fifteen tries at most: the ones that changed the project's direction. List the rest one line each at the end of the part's `ideas.md`, under a heading you add: `## Older attempts not yet written up`.

## 4. Recover decisions and open questions

- **Decisions** are choices that closed off alternatives: a model picked, a source dropped, a rule fixed in advance. Add each to `decisions.md` with its date, evidence and "Decided by". If the record shows an agent or tool proposed it, say so; if you can't tell who decided, write `unknown`.
- **Open questions** are anything you could not find, such as the objective, the stakeholders, or why a choice was made. Write `unknown` in the page and add a numbered question to the project page's Open questions; part pages refer to it by number. Merge unknowns that one answer would settle. Never fill a gap with a plausible guess.
- **Recovered but unconfirmed.** If the sources suggest an answer, such as an objective stated in an old README, write it with its source, mark it "(unconfirmed)", and add a question asking the person to confirm it.

## 5. Draft the pages

- **The project page.** Fill the objective, stakeholders, done means and area. Set `source:` to the project's main path and list other sources under Sources. Set `status:` from the last commit or dated note: `active` if within 30 days, otherwise `paused`. If the person's own notes say otherwise, keep the 30-day value and add an open question. Set `next:` to "Review adopted pages and answer open questions".
- **Each part page.** Fill `description:` and every section: What it does, Where it stands (from the latest code and results), Inputs and outputs, Open questions. A part the project abandoned is `dropped`.
- **Ideas.** Seed them from TODOs, notes and "next steps" sections you found.
- **Domains.** `domains:` may only name domains that exist. If the project bears on one the person keeps, list it. If it bears on one that doesn't exist yet, ask before making it with `new domain <slug>` (empty; filling it is Distill), or leave `domains: []` and add an open question.

## 6. Shape the project

Follow [shape.md](shape.md): find what this project has many of, and give each kind that earns it a register. This is the step where the workbench fits itself to the project. Don't skip it, and don't force it: a project with nothing that repeats gets no register.

## 7. Check

Run `python _tools/workbench.py index`, then `check`, and fix every problem. `check` also flags template text left in the project page, a part page, a register or a done try. Confirm the project folder is unchanged: with git, `git diff --stat` is empty and `git ls-files --others --exclude-standard` lists nothing new from you. Then, if the workbench is a git repo, commit: "Adopt <project>".

Then report to the person:

- the registers you made, each with what it lists, its columns and its row count, for them to approve, change or drop
- the parts and the file map, as one table
- the tries recovered per part, with counts by verdict
- the open questions, numbered, for them to answer
- anything that looked like secrets or personal data, by location only

Their review is the check. Until they have answered the open questions, the adopted pages are a draft.

Then offer Distill: tries with verdicts are evidence for domain topics.
