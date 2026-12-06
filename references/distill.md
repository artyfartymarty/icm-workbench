# Distill: from tries to domain knowledge

Turn what projects found into domain topics, general enough that a different project or another team could use them. You propose the edits and the person approves each one.

1. **Gather.** Collect the tries with a verdict from the projects in scope: one project after an adopt, or every project whose `domains:` lists the domain. Use the tries' `informs:` fields and their tries indexes. Read each try's Result and Why, not the whole project.
2. **Generalize.** For each lesson, ask what you would tell someone with a different dataset, workflow or system. Strip the specifics (project, customer and table names, and raw numbers) and keep the mechanism and the condition it holds under. For example: "Fix the scoring rules before running a backtest; rules picked after seeing results overstated the gain."
3. **Place it.** There is one topic per concept.
   - **Existing topic:** add a Findings line, or move a label up or down.
   - **New topic:** run `python _tools/workbench.py new topic <domain> <slug> --kind <kind>`.
   - **New domain:** run `new domain <slug>` first. Fill its "Start here" once it has a few topics.
4. **Label honestly.** Each Findings line starts with its label:
   - `**finding**`: held up in one project. Link the try.
   - `**best practice**`: held up in at least two projects. Link a try from each. A lab project counts as a project.
   - `**speculation**`: not tested here. Say why it's believed, and add the try that would test it to an `ideas.md`, the lab project's if no project fits.

   If a later try contradicts a line, keep the line, link the contradicting try, and lower the label. Never delete the earlier evidence.
5. **Tag the tries.** Add the topic's `domain/topic` id to each cited try's `informs:`, so the try knows what it taught.
6. **Propose before writing.** Show the person a list of proposed edits: topic, label, the line, its evidence. Write only what they approve. This is the check.
7. **Check.** Run `index`, then `check`. Check fails a best practice whose tries come from fewer than two projects, and a finding with no try. Fill each domain's open questions with what the tries left unanswered.
