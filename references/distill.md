# Distill: from tries to domain knowledge

Turn what projects found into domain topics, general enough that a different project or another team could use them. You propose the edits and the person approves each one.

1. **Gather.** Collect the tries with a verdict from the projects in scope: one project after an adopt, or every project whose `domains:` lists the domain. Use the tries' `informs:` fields and their tries indexes. Read each try's whole page, not the whole project: the Plan holds the bar it was judged against, and Next often holds the lesson. Evidence is what a try ran. An attempt that is only a line under "Older attempts" has to be written up as a try before it can be cited; list those for the person.
2. **Generalize.** For each lesson, ask what you would tell someone working on a different project. Strip the specifics (project, customer and table names, and raw numbers) and keep the mechanism and the condition it holds under.
3. **Place it.** There is one topic per concept. For each lesson pick its home: an existing topic (a new Findings line, or a label moved up or down), a new topic, or a new domain. A domain is usually one of the person's work areas, or a field inside one. Don't create any files yet.
4. **Label honestly.** Each Findings line starts with its label:
   - `**finding**`: held up in one project. Link the try. A negative result that held is a finding too: "X did not help, because ...".
   - `**best practice**`: held up in at least two projects. Link a try from each. Several parts of one project are still one project.
   - `**speculation**`: not tested here. Say why it's believed, and add an idea line for the try that would test it to the `ideas.md` of the part it fits, even if that part is done. If no part fits, it goes under the topic's Open questions.

   A result that was tested and came out unclear gets no label: put it under the topic's Open questions. If a later try contradicts a line, keep the line, link the contradicting try, and lower the label. Never delete the earlier evidence.
5. **Propose before writing.** Show the person the proposed edits, grouped by topic: the topic (existing or new) and its kind, then each line with its label and its evidence. List the idea lines and the `informs:` tags you would add too. Write only what they approve. This is the check. If the person isn't there, stop here and put the proposal in your report (rule 11).
6. **Write what was approved.**
   - **New domain:** run `python _tools/workbench.py new domain <slug>`. Fill `description:` and the opening paragraph, and set `kinds:` to the kinds of topic this field needs. The default list is general (concept, method, tool, pattern, pitfall); add the field's own. Fill "Start here" once it has a few topics.
   - **New topic:** run `new topic <domain> <slug> --kind <kind>`, rewrite the heading in plain words, then fill `description:` and every section. "How I apply it" holds the steps the tries used: say how many projects that rests on, and leave the person's own habits for them to add. Open questions holds what the tries left unanswered. Under Sources, write "none read yet" if nothing was. Stamp a topic only when you have a line to put in it: check fails a topic that still has template text.
   - **Existing topic:** add the line, or move the label.
7. **Tag the tries and the projects.** Add the topic's `domain/topic` id to each cited try's `informs:`, so the try knows what it taught. Add the domain to `domains:` on the page of every project whose tries you cited, so sessions on that project read it, and answer any open question about domains that Adopt left there.
8. **Check.** Run `index`, then `check`. Check fails a best practice whose tries come from fewer than two projects, a finding with no try, a Findings line with no label, a topic or domain page left unfilled, and a project whose tries inform a domain it doesn't list. Then save with `python _tools/workbench.py commit "Distill <what>"`.
