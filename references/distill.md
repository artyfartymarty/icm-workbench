# Distill: from tries to domain knowledge

Turn what projects found into domain topics, general enough that a different project or another team could use them. You propose the edits and the person approves each one.

1. **Gather.** Collect the tries with a verdict from the projects in scope: one project after an adopt, or every project whose `domains:` lists the domain. Use the tries' `informs:` fields and their tries indexes. Read each try's Result and Why, not the whole project.
2. **Generalize.** For each lesson, ask what you would tell someone with a different dataset, workflow or system. Strip the specifics (project, customer and table names, and raw numbers) and keep the mechanism and the condition it holds under. For example: "Fix the scoring rules before running a backtest; rules picked after seeing results overstated the gain." Or: "Retry a failed call with a growing wait; a fixed short retry hit the same outage every time."
3. **Place it.** There is one topic per concept. For each lesson pick its home: an existing topic (a new Findings line, or a label moved up or down), a new topic, or a new domain. Don't create any files yet.
4. **Label honestly.** Each Findings line starts with its label:
   - `**finding**`: held up in one project. Link the try.
   - `**best practice**`: held up in at least two projects. Link a try from each. A lab project counts as a project.
   - `**speculation**`: not tested here. Say why it's believed, and add the try that would test it to an `ideas.md`, the lab project's if no project fits.

   If a later try contradicts a line, keep the line, link the contradicting try, and lower the label. Never delete the earlier evidence.
5. **Propose before writing.** Show the person a list of proposed edits: topic (existing or new), label, the line, its evidence. Write only what they approve. This is the check.
6. **Write what was approved.**
   - **New domain:** run `python _tools/workbench.py new domain <slug>`. Set its `kinds:` to the kinds of topic this field needs. The default list is general (concept, method, tool, pattern, pitfall); add the field's own, such as data, model and evaluation for forecasting, or integration and failure mode for automation. Fill its "Start here" once it has a few topics.
   - **New topic:** run `new topic <domain> <slug> --kind <kind>`, then fill `description:` and every section. Stamp a topic only when you have a line to put in it: check fails a topic that still has template text.
   - **Existing topic:** add the line, or move the label.
7. **Tag the tries.** Add the topic's `domain/topic` id to each cited try's `informs:`, so the try knows what it taught.
8. **Check.** Run `index`, then `check`. Check fails a best practice whose tries come from fewer than two projects, a finding with no try, and a topic left unfilled. Fill each domain's open questions with what the tries left unanswered. Then commit the workbench if it is a git repo.
