# Iterate: plan a try, then record it

One try at a time, one part at a time. This is the loop the workbench exists for.

## Plan, before anything runs

1. **Read.**
   - Read the project page, the part's page, its `ideas.md` and `tries/_index.md`, plus the topics of the domains in `domains:` that bear on the idea, and any register the idea touches (the project's `_index.md` lists them).
   - Run `python _tools/workbench.py find <words>` with the idea's key words. It lists every try and decision in any project that mentions them, with its verdict. Open the ones that look like the same idea.
   - If the idea repeats a try that already failed, here or in another project, or contradicts a finding, say so before planning it.
2. **Stamp.** Run `python _tools/workbench.py new try <project> <part> <slug>`. One try tests one change: if the person wants to compare three variants, that is three tries, each with its own verdict. Fill `description:` with the question in one line.
3. **Fill the Question and the Plan.**
   - "Success means" must be a concrete result decided now: a threshold on a metric, a behaviour, or a comparison against the current version or a simple baseline. If the person can't say what success looks like, the try isn't ready, so help them say it.
   - If the try tests a requirement on the part page, put its id in `tests:`, for example `tests: [R2]`, and take the bar from that requirement's "Met when". List a requirement even when the try covers only part of it, and say which part. Only this part's requirements can be listed: if the bar belongs to a requirement on another part, name it in the Plan in words.
   - If the requirement's "Met when" is unknown, set the bar in the try and ask the person whether that bar should become the requirement's.
   - A planned try changes no other page.
4. **Stop and ask.** Show the plan and wait for the person's OK. This is the check, and it is the cheapest point to stop a wasted run. If the person isn't there, the try stays `planned`: the project list shows it as waiting, and nothing runs. Take "Success means" from the requirement's "Met when" where there is one, say in the Plan that the bar is your proposal, and write what step 1 told you to say into the Question.

## Run

Run it the way the project already runs things: its code, its tools, its environment. Outputs stay where the project keeps them. The try note points to them.

## Record, after it runs

1. **Fill the note.** Fill the Result (the numbers that matter, plus a pointer to the full output), Why and Next. Set `status: done` and `verdict:`: `worked` if the result met "Success means", `failed` if it did not, `unclear` if that can't be told. A failed try is complete as it stands; don't soften it. If it ran on a later day than its `date`, start the Result with the day it ran; the date and the file name stay.
2. **Update the pages around it:**
   - the part's "Where it stands", if the state changed, and its `updated:`
   - `ideas.md`: tick the idea, link the try, and add any ideas it raised
   - `decisions.md`, if the try settled a choice
   - a requirement, if the result shows it was wrong, missing or can't be met: ask the person whether to change it. On their yes, add a `decisions.md` entry saying what the requirement was, what it is now and why, with the try as evidence, and only then edit the part page. A requirement never changes silently.
   - a register row, if the try added, changed or dropped something a register lists: update the row and link the try in it
   - the project's `next:` and `updated:`
3. **Flag what it informs.** If the try bears on a domain topic, add `domain/topic` to `informs:` and offer Distill.
4. **Ask whether the project has outgrown its pages.** Look at what this try brought in. If it added a job no part covers, that is a candidate part. If it added one more of a kind of thing that now passes the tests in [shape.md](shape.md), step 2, that is a candidate register. Ask the person in one line that names the kind and how many there are now. Create nothing without their yes. Record the answer in `decisions.md` either way, and don't ask again about a kind they turned down unless something changed.
5. **Check.** Run `index`, then `check`. Check fails a done try that still has template text such as `{What this try should tell us.}`. Then save with `python _tools/workbench.py commit "<what the try found>"`.

If a try is abandoned before it runs, set `status: dropped` and add one line saying why.
