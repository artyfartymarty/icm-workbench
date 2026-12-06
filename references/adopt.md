# Adopt an existing project

Bring a project that already exists into the workbench. It could be a repo, a folder of notebooks, an automation stack with several workflows, or a pile of documents. Adopt reads the project and writes only inside the workbench. The project itself is never run, edited, moved or deleted.

## 1. Inventory (read-only)

- **List the tree.** Skip `.git`, virtual environments, `node_modules`, build output, caches and bulk data. Note what each area holds: code, results, data, docs, config or notes.
- **Read the entry points.** That means the README, docs, handoff or notes files, the top of each main script or workflow file, and the test names.
- **Read the history.** Start with `git log --reverse --format="%h %ad %s" --date=short`; use `git show --stat <hash>` for the commits that changed direction. Also read dated result files, changelogs, and any notes elsewhere the person points to, such as a notes app, a ticket or a wiki page.
- **Check the size.** If the project is too large to read within budget, ask which part to adopt first.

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

1. Run `python _tools/workbench.py new try <project> <part> <slug> --date <when it happened>`.
2. Fill the Question, the Plan (what was done) and the Result.
3. Fill Why. Label a guess as a guess.
4. Set `status: done` and a verdict.

Cite the source of every claim inline, for example (commit abc1234), (results/summary.csv) or (README, Phase A). If the outcome was never recorded, the verdict is `unclear` and Why says so. Never invent numbers.

On the first pass, write up about fifteen tries at most: the ones that changed the project's direction. List the rest one line each in the part's `ideas.md`, under the heading "Older attempts not yet written up".

## 4. Recover decisions and open questions

- **Decisions** are choices that closed off alternatives: a model picked, a source dropped, a rule fixed in advance. Add each to `decisions.md` with its date and evidence.
- **Open questions** are anything you could not find, such as the objective, the stakeholders, or why a choice was made. Write `unknown` in the page and add a numbered question. Never fill a gap with a plausible guess.

## 5. Draft the pages

- **The project page.** Fill the objective, stakeholders, done means, area and domains. Set `source:` to the project's path. Set `status:` from what is on disk: active if it was worked on in the last month or so, otherwise paused. Set `next:` to "Review adopted pages and answer open questions".
- **Each part page.** Fill What it does, Where it stands (from the latest code and results) and Inputs and outputs.
- **Ideas.** Seed them from TODOs, notes and "next steps" sections you found.

If the project bears on a domain the person keeps, list it in `domains:`. Don't edit domains yet; that is Distill.

## 6. Check

Run `python _tools/workbench.py index`, then `check`, and fix every problem. Confirm the project folder is unchanged; with git, `git status` there shows nothing new from you.

Then report to the person:

- the parts and the file map, as one table
- the tries recovered per part, with counts by verdict
- the open questions, numbered, for them to answer
- anything that looked like secrets or personal data, by location only

Their review is the check. Until they have answered the open questions, the adopted pages are a draft.

Then offer Distill: tries with verdicts are evidence for domain topics.
