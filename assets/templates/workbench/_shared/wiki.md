# Team wiki: where business facts live

Fill this in once per machine. If your team has no wiki, write "none" as the location; write "none" on the next two lines as well; business facts then go in each project's Business context section.

- Location: {{wiki_location}}
- How to look something up: {fill in: the wiki's own skill or command, or "read its README first"}
- Id format: {fill in: how an entity is named, e.g. `<segment>/<slug>`}
- In a session: start your agent where it can see the wiki. With Claude Code, if this workbench sits beside the wiki rather than inside it, run `claude --add-dir <wiki path>`, which also loads that folder's `.claude/skills/`.

Rules:

- Link a wiki id; never copy its facts here.
- The wiki holds current business facts. Project history (what was tried, what failed, why) stays in this workbench.
- A procedure that is short, stable and proven can be offered to the team wiki as a skill. That's the team's call, not this workbench's.
