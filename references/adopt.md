# Adopt an existing project

Bring a project that already exists into the workbench. It may be code, documents or both, with or without git. Adopt reads the project and writes only inside the workbench. The project itself is never run, edited, moved or deleted, and neither is any system it talks to.

Before you start: if the workbench's work areas (in `AGENTS.md`) or its wiki page (`_shared/wiki.md`) are still unfilled, ask the person and fill them ([setup.md](setup.md), "After either placement"). `check` fails on them once a project exists.

## 1. Inventory (read-only)

- **List the tree.** Skip `.git`, virtual environments, `node_modules`, build output, caches, model files and bulk data. Note what each area holds: code, results, data, docs, config or notes. For data the project is about, a look at names, sizes and shape is enough: never copy rows.
- **Leave secrets closed.** Don't open a file whose name says it holds secrets: `.env`, anything named for a login, credential, secret, token or key, and key or certificate files. List them by name. In a file that mixes settings with secrets, search for the lines you need instead of reading it whole.
- **Read the entry points.** That means the README, docs, handoff or notes files, the top of each main script, and the test names. For a long document, list its headings first (`grep -n "^#"`), then read the sections that hold history, results and next steps. For a machine-written file, read its structure and skip the parameter values.
- **Read the history.** With git, start with `git log --reverse --format="%h %ad %s" --date=short` and use `git show --stat <hash>` for the commits that changed direction. Without git, the history is in dated notes and handoffs, changelogs, dated result files, backup or versioned file names, timestamps inside exports, and last of all file dates. Say on the project page which of these you used. Also read any notes elsewhere the person points to.
- **Check the size.** The inventory may span several reads; the budget in rule 9 applies to each page you write, not to the inventory. If the project is too large even so, ask which part to adopt first. If the person isn't there to ask, adopt the parts with the most history first and list the rest as an open question.
- **Read-only git only.** Use `git log`, `git show` and `git ls-files`. Plain `git status` and `git diff` can rewrite the index file, so run them as `git --no-optional-locks status --porcelain` and `git -c diff.autoRefreshIndex=false diff`.
- **Note the state you found**, so step 7 can confirm nothing changed. With git, keep the output of `git --no-optional-locks status --porcelain`: the project may already hold uncommitted work. Without git, write down the newest modified time in the project (bulk folders aside) before you read on.

## 2. Find the parts

Group the files by the job they do in the system. A part may hold several files, and one file may serve two parts. Aim for three to seven parts. A project still at the design stage may have only one or two: make a part for what has been started or planned in detail, and list the rest on the project page. With no code yet, group the jobs the design describes and map each part to its sections of the documents. Name them by job, never by file or tool.

What every part stands on (the runtime, the database, deployment, shared config) can be a part of its own. Work that cuts across the others then has a home.

Create the project with `python _tools/workbench.py new project <slug> --area <area>`, then make each part with `new part <slug> <part>`. Each page's heading is stamped from its slug: rewrite it in plain words. In the project page's Sources section, write a table with one row per part: the part, then its files and folders. That table is the map from the workbench back to the code.

## 3. Recover the tries

A try is anything attempted that had an outcome: an experiment, a variant, a fix, a rewrite or an abandoned approach. Evidence for one:

- commits such as "try X", "revert", "switch to" or "drop"
- result files and printed outputs
- notes or handoffs saying something like "didn't work", "worse than" or "bugs hit"
- versions or backups of the same file
- things still present but switched off or commented out
- rules that were fixed before a run

For each try:

1. Run `python _tools/workbench.py new try <project> <part> <slug> --date <when it happened>`. Use the commit date, or the date the source gives. If two sources disagree, use the better-supported one and note the other in the Result. If nothing dates it, use the latest date it could have happened, and start the Result with "Date not recorded (on or before that date)".
2. Fill `description:` with the question it asked, in one line.
3. Fill the Question, the Plan (what was done) and the Result. For "Success means", cite the bar if one was set before the run; otherwise write "not recorded before the run".
4. Fill Why. Label a guess as a guess.
5. Set `status: done` and a verdict. A fix that held is `worked`. If the outcome was never recorded, or the test could not be run, the verdict is `unclear` and Why starts by saying which. A change that is still in place but whose outcome was never recorded is `unclear` too. A run that changed nothing and only looked is judged like any other: `worked` if what it looked at was right, `failed` if it was not. An approach that did what it tested and was dropped for another reason is `worked`; why it was dropped is a decision.

One try tests one change. A run that tested several variants becomes one try per variant, each with its own verdict; a screen of many candidates is one try whose Result gives the counts.

Cite the source of every claim inline, for example (commit abc1234), (results/summary.csv) or (README, "Phase A"). Without commits, cite the file and the section heading in quotes: line numbers go stale, headings last longer. Never invent numbers, and never round or paraphrase one into a new number.

On the first pass, write up about fifteen tries at most: the ones that changed the project's direction, spread across the parts instead of all from one. A failed attempt and the one that replaced it are two tries only when both taught something. List the rest one line each at the end of the part's `ideas.md`, under a heading you add: `## Older attempts not yet written up`.

Until the person has reviewed them, the tries and decisions you recover are drafts: correct one if you find a mistake in it. After the review they are history, and history only grows.

## 4. Recover decisions and open questions

- **Decisions** are choices that closed off alternatives: an option picked, a source dropped, a rule fixed in advance. Add each to `decisions.md` with its date, evidence and "Decided by". Head an undated one `## Date not recorded (on or before YYYY-MM-DD): <title>`. For "Decided by":
  - If the record shows an agent or tool proposed it, say so.
  - If someone other than the person decided, such as the project's author, name them or their role.
  - If the only evidence that the person decided is a note someone else wrote, an agent included, write "the person, according to" and the file.
  - If you can't tell who decided, write `unknown`. One open question then asks who decided, for all the decisions that say `unknown` or "according to": never one question per decision.
- **Open questions** are for what you could not find and only the person can say, when the answer would change the pages or the next step: the objective, what done means, who decided something. Write `unknown` on the page and add the question to the project page's Open questions, with the next id (`- Q4: ...`); part pages refer to it by that id. One question covers every unknown that one answer would settle. Keep the list short: five at most, the one that asks for the review included. Any other gap stays `unknown` where it stands, with no question. Never fill a gap with a plausible guess.
- **Recovered but unconfirmed.** If the sources suggest an answer, write it with its source and mark it "(unconfirmed)". It gets no question of its own: the review covers it.

## 5. Draft the pages

**The project page**

- Fill the objective, stakeholders, done means and area. A project nobody else has a stake in says so: the stakeholder is the person, and Business context is "none".
- Set `source:` to the project's main path and list other sources under Sources.
- Set `status:` from the last commit or dated note: `active` if within 30 days, otherwise `paused`. Status says whether the project is being worked on, not whether it is running. If the person's own notes say otherwise, keep the 30-day value and say so in your report.
- Set `next:` to "Review adopted pages and answer open questions".
- Quote frontmatter values as the workbench's `CONTEXT.md` says.

**Each part page**

- Fill `description:` and every section: What it does, Requirements, Where it stands, Inputs and outputs, Open questions.
- Give it the status that fits: `active` if it is being worked on, `done` if it does its job and nothing more is planned, `paused` if unfinished work was set aside, `dropped` if the project abandoned it. If the sources don't show which, pick the closest and mark it "(unconfirmed)" under Where it stands.

**Requirements, on each part page**

- Write a requirement only where the project states one, such as a spec, an acceptance test or a bar fixed before a run, and cite it. Never invent one from what the code happens to do.
- Where the project states none, write "none stated yet".
- If the project has its own spec, don't copy it. Take only the bars a try would be judged against (acceptance or exit criteria and hard constraints), about five per part at most, and point to the spec for the rest.
- If the source states a rule but not how to tell it is met, write "Met when: unknown". If the way to tell is evident, write it and mark it "(unconfirmed)".
- A rule that was fixed in advance is a decision and a requirement at once. Write both: the `decisions.md` entry is the history (who fixed it and why), the requirement is the bar in force now, and it cites the entry.
- Then go back to the recovered tries and fill `tests:` on each one that was judged against a requirement that already existed when it ran. A try older than the requirement leaves it empty. One that came in together with it, in the same commit or note, names it.

**The rest**

- **Say what you could not see.** Where the real state lives in a running system you may not touch, write "as recorded on" with the date and the source, and "nothing was run". What has to be checked live is work for a try: list it in the part's `ideas.md`. It is an open question only where the person alone can say it (rule 6).
- **Ideas.** Seed them from TODOs, notes and "next steps" sections you found. A part with none says "None yet."
- **Domains.** `domains:` may only name domains that exist. If the project bears on one the person keeps, list it. If it bears on one that doesn't exist yet, leave `domains: []`: Distill proposes a domain when there are lessons to put in it.

## 6. Shape the project

Follow [shape.md](shape.md): find what this project has many of, and give each kind that earns it a register. This is the step where the workbench fits itself to the project. Don't skip it, and don't force it: a project with nothing that repeats gets no register.

## 7. Mark the drafts, then check

Everything Adopt writes is a draft until the person has reviewed it, whether or not they are there now. Add one open question to the project page asking for that review, and for nothing else. Then put the draft line, worded as rule 11 gives it, under the heading of the project page, each part page, `decisions.md` and each register.

Run `python _tools/workbench.py index`, then `check`, and fix every problem. `check` also flags template text left in the project page, a part page, a register or a done try.

Confirm the project folder is unchanged. With git, `git --no-optional-locks status --porcelain` prints what it printed in step 1. Without git, nothing in it is newer than the time you noted in step 1.

Then save with `python _tools/workbench.py commit "Adopt <project>"`.

Then tell the person. Their review is the check, and [review.md](review.md) is how it runs. If they are there, go straight into it: its summary is your report, so don't give two. If they are not, report in a few lines:

- what was adopted: the parts, the tries by verdict, and each register with what it lists and the kinds you turned down
- the open questions, by id
- what you skipped and why, and where anything that looked like secrets or personal data sits, by location only

The pages hold the detail. Until the review closes, they are drafts. After it, offer Distill: tries with verdicts are evidence for domain topics.
