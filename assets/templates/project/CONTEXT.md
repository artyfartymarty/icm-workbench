---
type: project
area: {{area}}
status: idea
next: {{next}}
updated: {{now}}
description: {{description}}
domains: []
source: unknown
---

# {{title}}

## Objective

{What question this answers, or what it changes for the people who use it. One or two sentences.}

## Stakeholders

| Who (role or team) | Wants | How they judge it |
|---|---|---|
| {role} | {outcome} | {measure} |

## Done means

{The bar for finished, decided before building: a metric, a behaviour, a decision someone can make.}

## Parts

Each part's status and tries, and this project's registers, are in [_index.md](_index.md), which is generated. Add a part with `python _tools/workbench.py new part {{slug}} <part>`.

## Business context

{Wiki ids this project touches, such as a system, a team or a customer segment. Links, not facts. If there is no team wiki, the business facts this project needs go here instead, each with its source. Write none if nothing applies.}

## Sources

{Where the code, data and documents live: repo and path, table names, document titles. Pointers only.}

## Open questions

Each has an id that is never reused, written as a bullet that starts `Q1:`. An answered one moves, with its id, to an "Answered questions" section at the end of this page.

- {anything unknown}
