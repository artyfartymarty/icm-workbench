# Shape: fit the pages to the project

Parts, tries and decisions suit every project. What differs from one project to the next is what it has many of: one has data inputs, another has integrations, another has datasets. A **register** is the page for that: one table, one row per thing, at `projects/<project>/<slug>.md`. Which registers a project gets, and which columns, is decided here from the project itself. Nothing is fixed in advance.

Run this in Adopt once the pages are drafted (its step 6), in Start once the parts are named, and whenever the person asks ("shape this project", "list the integrations", "this project has outgrown its pages").

## 1. Look for what the project has many of

In Adopt and Start you already hold the inventory. Run on its own, read the project page, each part page's "Inputs and outputs" and each tries index, then open only the source files those point to: config, constants and entry points. Like Adopt's inventory, this reading may take several passes (rule 9).

Look for things that come in sets:

- lists in config, constants or environment files (names only, never secret values)
- the same nouns across several scripts, queries or workflow files
- things the tries keep adding, swapping or dropping
- things the person has to look up again in every session (ask them)

Write the candidate kinds down in the project's own words before you read on. Then use this table to check you missed nothing. It shows what other projects ended up with; it is not a menu, and a kind that is listed here still has to pass the tests below.

| The project is | It may have many | A column that often matters there |
|---|---|---|
| a forecast or model | data inputs | when each value becomes known |
| an automation with workflows and services | integrations with outside systems | what triggers the call, and what happens when it fails |
| a data pipeline | datasets or tables | who owns it and when it refreshes |
| an app or service | environments, endpoints or scheduled jobs | who can reach it |
| a report or dashboard | metrics | where the definition lives, as a wiki id |
| research or analysis | hypotheses, variants or strategies | often no register at all: the tries are already the list |

If the project looks like none of these, ask the same question anyway: what does it have many of?

## 2. Keep only the ones that earn a page

A kind of thing gets a register only if all four hold:

1. There are about five or more of them, or fewer that keep changing.
2. More than one part uses them, or tries keep testing them.
3. Getting one wrong costs something: a wrong join, a value used before it existed, a call that fails silently, a stale number.
4. No list of them exists already. If the project keeps one in a single place and maintains it there (a registry file, a config, a table in its own docs), point to that from the part page. If each one is the subject of its own try, the tries index is the list. The workbench holds what the project doesn't record; it never keeps a second copy of what the project does.

If more than three pass, keep the ones a part has to look up to run correctly ahead of the ones the tries are about. Make at most three registers on the first pass. One is common. None is fine: say so and stop. A kind that fails stays where it is, on its part page or in the project's own list.

## 3. Choose the name and the columns

1. **Reuse before you invent.** If another project in this workbench has a register with the same name, copy its Columns section and its table header. Projects of the same kind then stay comparable, and each new project starts from what the last one taught.
2. Otherwise name it for the kind of thing, in plain general words such as `integrations` or `data-inputs`, never for this project: the next project that needs the same register finds it by that name. Start from the template's columns: Name, What it is, Where it lives, Status, Tries. Those five stay in every register, and `check` looks for them.
3. Add up to four columns for this project. Each must answer a question the person or a try has actually had to ask, such as "could we have known this value on the day we forecast?" or "what happens when this call fails?". A column nobody would act on stays out, and so does one where most cells would say the same thing.
4. In the Columns section, say what each column means, which values it takes, and what counts as one row. Split two things into two rows when any cell would differ; keep them as one row when only the name would.

## 4. Propose, then fill

Propose in two steps, so that a "no" costs little:

1. Show the person the candidate kinds, one line each: the name, about how many there are, and the test it passes or fails.
2. For the kinds they pick, show the columns. Then fill.

If the person isn't there, draft the registers that pass, say on each page that it is a draft waiting for their review, and add an open question asking for it (rule 11). If nothing passes, list the kinds and the test each failed in one open question.

For each register, run `python _tools/workbench.py new register <project> <slug>`, then:

- Write `description:` as one line saying what it lists.
- Add one row per thing that exists in the project today. Something half-built that other work already depends on gets a row whose Status says so. If you can't establish that a thing still exists, give it a row with Status `unknown`. An idea for a new one goes in a part's `ideas.md`.
- Keep a cell to a few words or one short sentence. A register is a table to scan. What needs a paragraph goes on the part page or in a try, and the cell links it.
- Use pointers, not data: the file, table, workflow or wiki id. Never rows, keys or tokens.
- Cite where a row came from when it isn't obvious, the way Adopt cites tries. When a whole column comes from one source, cite it once in the Columns section.
- Write `unknown` in a cell you could not establish, and add a numbered open question to the project page. Cells waiting on the same answer share one question.
- In Tries, link a try when its question was about this row or the row first appeared in it, and a decision as `decisions.md` with its date and title. Write `-` if there is none.
- Put code, paths and expressions in backticks, so braces in them aren't taken for template text.

Then tidy the pages around it:

- On each part page that lists the same things, link the register and drop the duplicate list.
- If filling a register shows that a page is wrong, correct the page and say so in your report: pages say how things are now. A try or a decision is never corrected this way. Add an open question instead.
- Once the person has approved the outcome, record it in `decisions.md`: the registers made and the kinds turned down, each with its reason, so a later Shape doesn't argue them again.

## 5. Keep it true

A register says how things are now. History stays in tries and decisions. When a try adds, changes or drops something a register lists, Iterate updates the row and links the try. If a register starts holding two kinds of thing, split it.

Then run `index` and `check`. The project's `_index.md` lists its registers, which is how later sessions find them. Check fails a register that still has template text, has no rows, has lost one of the five fixed columns, or is missing its description. Save with `python _tools/workbench.py commit "Shape <project>"`.

When Shape ran on its own, report: the registers made, each with its row count and how many cells are `unknown`; the kinds turned down and the test each failed; and any page you corrected.
