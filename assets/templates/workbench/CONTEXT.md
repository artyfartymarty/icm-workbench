# Workbench rules: what each file holds

Two shelves. **Projects** hold applied work: what was tried and decided. **Domains** hold what was learned across projects. Business facts stay in the team wiki ([`_shared/wiki.md`](_shared/wiki.md)).

## Projects

`projects/<project>/`, named with a kebab-case slug.

- `CONTEXT.md`: the project page.
  - Frontmatter: `type: project`, `area` (one of the work areas in [AGENTS.md](AGENTS.md)), `status` (idea, active, paused, done or dropped), `next` (one line), `updated` (YYYY-MM-DD), `description`, `domains` (list of domain slugs that exist in `domains/`), `source` (the main place the code lives; list any others under Sources).
  - Sections: Objective, Stakeholders, Done means, Parts, Business context, Sources, Open questions. Open questions are numbered here, for the whole project; part pages refer to them by number.
  - Status: `active` if worked on in the last 30 days, otherwise `paused`, unless the person says otherwise.
- `decisions.md`: dated entries, newest at the bottom, never rewritten. Each says what was decided, by whom, why, what was rejected, and the evidence. "Decided by" is the person, a named stakeholder, an agent's suggestion the person approved (say when), or `unknown`. An agent's suggestion is never recorded as the person's decision.
- `parts/<part>/`: one piece of the system, such as a pipeline stage, a sub-workflow, a model, a dashboard or an integration. A project has at least one part.
  - `CONTEXT.md` frontmatter: `type: part`, `project`, `status` (active, paused, done or dropped), `description`.
  - `CONTEXT.md` sections: What it does, Where it stands, Inputs and outputs, Open questions.
  - `ideas.md`: things worth trying, one line each with why. A tried idea is ticked and links its try.
  - `tries/YYYY-MM-DD-<slug>.md`: one experiment, test or change. One try tests one change: several variants make several tries, each with its own verdict.
    - Frontmatter: `type: try`, `project`, `part`, `date`, `status` (planned, done or dropped), `verdict` (worked, failed or unclear, once done), `informs` (`domain/topic` ids it is evidence for), `description` (the question it asks, in one line; it is the "What it asked" column of the index).
    - Sections: Question, Plan, Result, Why, Next. For `unclear`, Why says whether the result was never recorded or was recorded but inconclusive.
    - Written before it runs and completed after. Never deleted: a failed try is the point.
- `description` on any page is one plain line: what the page is about, or for a try, its question.
- `check` flags template text such as `{What it does}` left in a project page once it is past `idea`, and in a try once it is `done`.

## Domains

`domains/<domain>/`

- `CONTEXT.md` frontmatter: `type: domain`, `kinds` (the topic kinds this domain uses). It says what the domain covers and where to start reading.
- `<topic>.md`: one concept, method, model, tool or pitfall.
  - Frontmatter: `type: topic`, `kind`, `description`, `updated`.
  - Sections: What it is, How I apply it, Findings, Open questions, Sources.
- Every line under Findings starts with a label:
  - `- **best practice**: ...` held up in two or more projects, and links tries from at least two of them.
  - `- **finding**: ...` held up once, and links the try.
  - `- **speculation**: ...` not tested yet. Says why it's believed and which try would test it.

## Generated, never edited by hand

`projects/_index.md`, `projects/<p>/_index.md`, `parts/<part>/tries/_index.md`, `domains/_index.md` and `domains/<d>/_index.md`. Rebuild them with `python _tools/workbench.py index`.

## Rules

1. **One home per fact.** Link, don't copy. Business facts go by wiki id, method knowledge by domain topic, and each try lives in exactly one part.
2. **Pointers, not data.** Name the table, file, query or commit. Never paste rows, customer lists, credentials or personal data.
3. **History only grows.** Tries and decisions are added, never rewritten. Pages (`CONTEXT.md`) say where things stand now.
4. **Don't guess.** Write `unknown` and add an open question.
5. **Plan before running.** Decide what counts as success before seeing the result.
6. **Domains change only with my OK.**
7. **Check before stopping.** `python _tools/workbench.py check` passes before a session ends.
