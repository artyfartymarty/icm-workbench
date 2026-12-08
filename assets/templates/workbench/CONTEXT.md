# Workbench rules: what each file holds

Two shelves. **Projects** hold applied work: what was tried and decided. **Domains** hold what was learned across projects. Business facts stay in the team wiki ([`_shared/wiki.md`](_shared/wiki.md)).

## Projects

`projects/<project>/`, named with a kebab-case slug. Each project folder is that project's own small wiki. Its parts and registers are chosen for the project when it is adopted or started; none is fixed in advance.

- `CONTEXT.md`: the project page.
  - Frontmatter: `type: project`, `area` (one of the work areas in [AGENTS.md](AGENTS.md)), `status` (idea, active, paused, done or dropped), `next` (one line), `updated` (YYYY-MM-DD HH:MM, when the page last changed; the time may be left off), `description`, `domains` (the domain slugs it draws on; each exists in `domains/`, and every domain its tries inform is listed), `source` (the main place the code lives; list any others under Sources).
  - Sections: Objective, Stakeholders, Done means, Parts, Business context, Sources, Open questions, and Answered questions once there is one.
  - Questions are kept here for the whole project, each with an id that is never reused: `- Q1: ...`. Part pages refer to a question by its id. An answered question moves to Answered questions with its id, the date and the answer; the fact itself goes on the page it belongs to.
  - Status says whether the project is being worked on, not whether it is running: `active` if worked on in the last 30 days, otherwise `paused`, unless the person says otherwise.
- `decisions.md`: dated entries in date order, newest at the bottom, never rewritten. One that comes to light later goes in at its date. Each says what was decided, by whom, why, what was rejected, and the evidence. "Decided by" is the person, a named stakeholder, the project's author by name or role, an agent's suggestion the person approved (say when), or `unknown`. An agent's suggestion is never recorded as the person's decision. An entry whose date was never recorded is headed `## Date not recorded (on or before YYYY-MM-DD): <title>`.
- `<register>.md`: a register, one table page for one kind of thing the project has many of. A project has none, one or a few. Any page in a project folder besides `CONTEXT.md` and `decisions.md` must be a register.
  - Frontmatter: `type: register`, `project`, `description` (what it lists, in one line), `updated`.
  - Sections: What this lists, Columns (what each column means, the values it takes, and what counts as one row), Rows (the table, one row per thing that exists today).
  - Every table has Name, What it is, Where it lives (a pointer or a wiki id), Status, and Tries (links to the tries and decisions that touched the row). `check` looks for those five. The other columns are chosen for the project. A register with the same name in another project uses the same columns; the values a column takes may be the project's own.
  - A cell holds a few words or one short sentence. It says how things are now. History stays in tries and decisions.
- `parts/<part>/`: one piece of the system, named for the job it does. What every other part runs on can be a part too. A project has at least one part.
  - `CONTEXT.md` frontmatter: `type: part`, `project`, `status`, `updated` (YYYY-MM-DD HH:MM, set whenever the page changes), `description`.
  - Status: `active` while the part is being worked on, or about to be (Where it stands may say "not started"); `done` when it does its job and nothing more is planned; `paused` when unfinished work was set aside, or when it is designed and no work on it is planned next (say so in Where it stands); `dropped` when it was abandoned.
  - `CONTEXT.md` sections: What it does, Requirements, Where it stands, Inputs and outputs (what it reads and writes, and where, when and with what it is run, as far as that is known), Open questions.
  - Requirements are the part's spec: a list of `- R1: ...` bullets, each saying what must be true and how you would know it is met.
    - Ids are never reused. A requirement that is taken off keeps its bullet, rewritten as `- R1: dropped YYYY-MM-DD. Was: <the old wording>`. The id stays taken, and the tries that tested it still point at something.
    - The list is rewritten as the project learns. Every change goes through a `decisions.md` entry that links the try behind it, so the spec stays current and its history stays readable. A page still marked as a draft is the exception: until its review closes, a requirement on it is corrected in place.
    - "None stated yet" is a fine start. A rule with no known way to tell it is met says "Met when: unknown".
    - When the project has its own spec, list only the bars a try would be judged against and point to the spec for the rest.
  - `ideas.md`: things worth trying, one line each with why. A tried idea is ticked and links its try.
  - `tries/YYYY-MM-DD-<slug>.md`: one experiment, test, fix or change. One try tests one change: several variants make several tries, each with its own verdict.
    - Frontmatter: `type: try`, `project`, `part`, `date` (the day it was planned, which is in its file name too and stays when it runs later; for a try recovered from history, the day it happened, or if that was never recorded, the latest date it could have been, and the Result says so), `status` (planned, done or dropped), `verdict` (once done: `worked` if the result met what "Success means" said, `failed` if it did not, `unclear` if that can't be told), `tests` (the ids of the requirements it tests, if any: `R1` for one on its own part, `<part>/R1` for one on another part of the project), `informs` (`domain/topic` ids it is evidence for; Distill adds them, and it is the one field a finished try gains later), `description` (the question it asks, in one line; it is the "What it asked" column of the index).
    - Sections: Question, Plan, Result, Why, Next. For `unclear`, Why says which it was: the result was never recorded, it was recorded but inconclusive, or the test could not be run.
    - Written before it runs and completed after. Never deleted: a failed try is the point.
- A page that carries the line `Draft, waiting for review (open question Q<n>).` under its heading has not been reviewed by the person yet. The line names the open question that asks for the review. Review removes it, and `check` fails a draft line whose question has been answered.
- `updated` on any page is the time on the clock when the page last changed. Read the clock each time you set it and never estimate it. If you can't read the clock, write the date alone. `check` fails a stamp that is later than the clock.
- `description` on any page is one plain line: what the page is about, or for a try, its question. Put a frontmatter value in double quotes when it contains a colon followed by a space, contains ` #`, or starts with a symbol. Other tools read those as YAML structure, and `check` flags them.
- A page's `# heading` is stamped from its slug. Rewrite it in plain words: the indexes show it.
- `check` flags template text such as `{What it does}` left in a page that should be filled: the project page and its part pages once the project is past `idea`, a register, a topic, a domain page once it has a topic, a guide in `exports/`, and a try once it is `done`. Fill it, or write `unknown` and add an open question. Literal braces go in backticks.

## Domains

`domains/<domain>/`. A domain is usually one of the work areas, or a field inside one.

- `CONTEXT.md` frontmatter: `type: domain`, `description`, `kinds` (the topic kinds this domain uses; the list is set per domain, so add the kinds its field needs). The page says what the domain covers and where to start reading. It may stay blank until the domain has its first topic.
- `<topic>.md`: one concept, method, tool, pattern or pitfall.
  - Frontmatter: `type: topic`, `kind` (one of the domain's `kinds`), `description`, `updated`.
  - Sections: What it is, How I apply it, Findings, Open questions, Sources. A topic is made only when there is something to put in it.
  - The default kinds: a `concept` is an idea to understand, a `method` is a way of doing something, a `tool` is a library, model or service, a `pattern` is a design that keeps recurring, and a `pitfall` is a mistake to avoid.
- Every line under Findings starts with a label:
  - `- **best practice**: ...` held up in two or more projects, and links tries from at least two of them.
  - `- **finding**: ...` held up once, and links the try. A negative result that held is a finding too.
  - `- **speculation**: ...` not tested yet. Says why it's believed and which try would test it.
- A result that came out unclear gets no label. It goes under Open questions.
- Lessons come from a project's tries, its decisions and its registers. The label always comes from the tries: a lesson that rests on a decision alone is speculation and cites the decision. A register shape that recurred goes under "How I apply it".

## Generated, never edited by hand

`projects/_index.md` (every project with its next step and open questions, the planned tries waiting for an OK, and the drafts waiting for review), `projects/<p>/_index.md` (its parts, each requirement with the latest try that tested it, its registers, its latest tries and the pages still marked as drafts), `parts/<part>/tries/_index.md`, `domains/_index.md` and `domains/<d>/_index.md`. Rebuild them with `python _tools/workbench.py index`.

`check` also prints notes that don't fail it: a requirement on an active part that no finished try has tested yet, a project or part page last updated before its newest finished try, and a project marked active with nothing recorded for 30 days. Act on a note or leave it; a note about a stale page usually means the page needs a look.

`python _tools/workbench.py find <words>` lists every try and decision, in any project, whose text holds all the words.

This page itself follows the skill: installing a newer version replaces it unless it was edited here. Put rules of your own in `AGENTS.md`.

## Rules

1. **One home per fact.** Link, don't copy. Business facts go by wiki id, method knowledge by domain topic, and each try lives in exactly one part. What a project already records in one place gets a pointer, not a second copy.
2. **Pointers, not data.** Name the table, file, query or commit. Never paste rows, customer lists, credentials or personal data.
3. **History only grows.** Tries and decisions are added, never rewritten. Pages (`CONTEXT.md`) say where things stand now. A draft may still be corrected until I have reviewed it.
4. **Don't guess.** Write `unknown`. Open a question only for what I alone can answer and what changes the next step.
5. **Plan before running.** Decide what counts as success before seeing the result.
6. **Domains change only with my OK.**
7. **Check before stopping.** `python _tools/workbench.py check` passes before a session ends. Save with `python _tools/workbench.py commit "<what changed>"`, never with `git` directly: it commits only when this workbench is its own git repo.
8. **Ask me little, and once.** Read before you ask. Tell me what you found and let me correct it. Four questions at most in one go, and never the same matter twice.
