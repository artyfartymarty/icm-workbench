# {{title}}

My workbench: every project I work on, what I tried in each and why it worked or failed, and what I learned across them. Business facts live in the team wiki, not here ([how to reach it](_shared/wiki.md)).

## Where things live

| Folder | What it holds |
|---|---|
| `projects/` | one folder per project. [The list](projects/_index.md) shows status and next step, grouped by work area. |
| `projects/<p>/parts/<part>/` | one part of a project's system: its page, `ideas.md` and `tries/` |
| `projects/<p>/<register>.md` | a register: one table of something that project has many of. The project's `_index.md` lists them. |
| `domains/` | what I learned across projects: one folder per domain, one note per topic. [The list](domains/_index.md). |
| `exports/` | guides made from a domain for other teams. Regenerated, never the source. |
| `_shared/wiki.md` | how to reach the team wiki for business facts |
| `_templates/`, `_tools/` | blank starters, and `workbench.py` (index, check, find, new, status) |

File shapes, status values and rules: [CONTEXT.md](CONTEXT.md).

## My work areas

The functions I juggle. They are the `area:` values projects use, and the project list is grouped by them.

- unknown: ask me at setup, then replace this line with one area per line

## Route by task

| If | Read first | Then |
|---|---|---|
| "what's on my plate", switching projects | `projects/_index.md`: next steps, open questions, tries waiting for an OK, drafts waiting for review | open that project's `CONTEXT.md` and `_index.md` |
| working on project X, part Y | `projects/X/CONTEXT.md` and `_index.md`, then `parts/Y/CONTEXT.md`, `ideas.md`, `tries/_index.md`, and any register the work touches | plan a try |
| a business fact (customer, system, team) | `_shared/wiki.md` | look it up there; link its id, never copy it |
| method knowledge | the topics of the domains in the project's `domains:` | cite the topic |
| adopt a project, review its drafts, shape it, plan or record a try, distill, share, or explain what a project teaches when I ask | the project-logbook skill | follow its mode |

Load only what the step needs. Never read a whole domain or every project.

## Session routine

1. Name the project and part. Read their pages, the ideas and the tries index. Before planning something, run `python _tools/workbench.py find <words>` to see whether any project already tried it.
2. Before running anything, write the try with `status: planned`: question, plan, what success means. Wait for my OK. If I'm not there, it stays planned and nothing runs.
3. After it runs, fill the result, verdict, why and next. Update the part's "Where it stands" and `updated:`, `ideas.md`, and the project's `next:` and `updated:`.
4. Run `python _tools/workbench.py index`, then `python _tools/workbench.py check`, and fix what check reports. Save with `python _tools/workbench.py commit "<what changed>"`. Never use `git add` or `git commit` here directly: `commit` checks that this workbench is its own git repo first.
5. If a result says something general, propose a domain edit. Domains change only with my OK.
