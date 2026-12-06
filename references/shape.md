# Shape: fit the pages to the project

Parts, tries and decisions suit every project. What differs from one project to the next is what it has many of: a forecast has data inputs, an automation has integrations, a pipeline has datasets. A **register** is the page for that: one table, one row per thing, at `projects/<project>/<slug>.md`. Which registers a project gets, and which columns, is decided here from the project itself. Nothing is fixed in advance.

Run this in Adopt once the pages are drafted (its step 6), in Start once the parts are named, and whenever the person asks ("shape this project", "list the integrations", "this project has outgrown its pages").

## 1. Look for what the project has many of

Reuse the inventory you already have: the project page's Sources section says which files belong to which part. Look for things that come in sets:

- lists in config, constants or environment files (names only, never secret values)
- the same nouns across several scripts, queries or workflow files
- things the tries keep adding, swapping or dropping
- things the person has to look up again in every session

What they are depends on the project. These are examples, not a menu:

| The project is | It may have many | A column that often matters there |
|---|---|---|
| a forecast or model | data inputs | when each value becomes known |
| an automation with sub-workflows | integrations with outside systems | what triggers the call, and what happens when it fails |
| a data pipeline | datasets or tables | who owns it and when it refreshes |
| an app or service | environments, endpoints or scheduled jobs | who can reach it |
| a report or dashboard | metrics | where the definition lives, as a wiki id |

If the project looks like none of these, ask the same question anyway: what does it have many of?

## 2. Keep only the ones that earn a page

A kind of thing gets a register only if all three hold:

1. There are about five or more of them, or fewer that keep changing.
2. More than one part uses them, or tries keep testing them.
3. Getting one wrong costs something: a wrong join, a value used before it existed, a call that fails silently, a stale number.

Otherwise the list belongs in a part page's "Inputs and outputs". Make at most three registers on the first pass. One is common. None is fine: say so and stop.

## 3. Choose the columns

1. **Reuse before you invent.** If another project in this workbench has a register with the same name, copy its Columns section and its table header. Projects of the same kind then stay comparable, and each new project starts from what the last one taught.
2. Otherwise start from the template: Name, What it is, Where it lives, Status, Tries.
3. Add up to four columns for this project. Each must answer a question the person or a try has actually had to ask, such as "could we have known this value on the day we forecast?" or "what happens when this call fails?". A column nobody would act on stays out.
4. In the Columns section, say what each column means and which values it takes.

## 4. Propose, then fill

Show the person each proposed register before filling it: its name, what it lists, its columns, and about how many rows. In Adopt, if the person isn't there, draft the registers and put them first in the report for review.

For each one, run `python _tools/workbench.py new register <project> <slug>`, then:

- Write `description:` as one line saying what it lists.
- Add one row per thing that exists in the project today. An idea for a new one goes in a part's `ideas.md`.
- Use pointers, not data: the file, table, workflow or wiki id. Never rows, keys or tokens.
- Cite where a row came from when it isn't obvious, the way Adopt cites tries.
- Write `unknown` in a cell you could not establish, and add a numbered open question to the project page.
- In Tries, link the tries and decisions that added, tested or dropped the row. Write `-` if none did.
- Put code, paths and expressions in backticks, so braces in them aren't taken for template text.

## 5. Keep it true

A register says how things are now. History stays in tries and decisions. When a try adds, changes or drops something a register lists, Iterate updates the row and links the try. If a register starts holding two kinds of thing, split it.

Then run `index` and `check`. The project's `_index.md` lists its registers, which is how later sessions find them. Check fails a register that still has template text, has no rows, or is missing its description.
