# Distill: from a project's record to domain knowledge

Turn what projects found, decided and settled on into domain topics, general enough that a different project or another team could use them. You propose the edits and the person approves each one.

1. **Gather.**
   - Collect the tries with a verdict from the projects in scope: one project after an adopt, every project whose `domains:` lists the domain, or the projects the person names. Use the tries' `informs:` fields and their tries indexes.
   - Read each try's whole page, not the whole project: the Plan holds the bar it was judged against, and Next often holds the lesson.
   - Evidence is what a try ran. An attempt that is only a line under "Older attempts" has to be written up as a try before it can be cited; list those for the person.
   - Then read each project's `decisions.md`, and the Columns section of each of its registers (not the rows).
   - If a project still has pages waiting for review, say so at the top of the proposal: its recovered tries and decisions have not been checked by the person.
2. **Take each source for what it can teach.**
   - A try gives what held or failed, and under which condition.
   - A decision gives the reasoning: what was chosen over what, and what made that right. Its "Rejected" line is a lesson too. A decision with no recorded reason teaches nothing: skip it.
   - A decision that changed a requirement gives a corrected assumption: what was believed, what the try showed, what the requirement became.
   - A register gives what was worth tracking: the kind of thing and the columns that were added for it. A register teaches something only when two projects have one with the same name and columns: that shape is the lesson. A register that exists in one project is left alone.
3. **Generalize.** For each lesson, ask what you would tell someone working on a different project. Strip the specifics (project, customer and table names, and raw numbers) and keep the mechanism and the condition it holds under.
4. **Place it.** There is one topic per concept. For each lesson pick its home: an existing topic (a new Findings line, or a label moved up or down), a new topic, or a new domain. A domain is usually one of the person's work areas, or a field inside one. Don't create any files yet.
5. **Label honestly.** Each Findings line starts with its label:
   - `**finding**`: held up in one project. Link the try. A negative result that held is a finding too: "X did not help, because ...".
   - `**best practice**`: held up in at least two projects. Link a try from each. Several parts of one project are still one project.
   - `**speculation**`: not tested here. Say why it's believed, and add an idea line for the try that would test it to the `ideas.md` of the part it fits, even if that part is done. If no part fits, or no try could sensibly test it, it goes under the topic's Open questions instead.

   The label comes from the tries, whatever the source:

   - A lesson from a decision takes the label its linked try supports, and cites both.
   - A lesson that rests on a decision alone, with no try behind it, is speculation. The decision, linked as its project's `decisions.md` with its date and title, is why it's believed.
   - A claim a try makes in its Why or Next but never ran is speculation too.
   - A register shape goes in a topic's "How I apply it", saying how many projects it rests on. It becomes a Findings line only when tries back it. If no topic fits, stamp a `pattern` topic for it whose Findings say "None yet".

   A result that was tested and came out unclear gets no label: put it under the topic's Open questions. If a later try contradicts a line, keep the line, link the contradicting try, and lower the label. Never delete the earlier evidence.
6. **Propose before writing.** Show the person the proposed edits, grouped by topic: the topic (existing or new) and its kind, then each line with its label, its evidence and the source it came from (try, decision or register). List the idea lines and the `informs:` tags you would add too. Write only what they approve. This is the check. If the person isn't there, stop here and put the proposal in your report (rule 11).
7. **Write what was approved.**
   - **New domain:** run `python _tools/workbench.py new domain <slug>`. Fill `description:` and the opening paragraph, and set `kinds:` to the kinds of topic this field needs. The default list is general (concept, method, tool, pattern, pitfall); add the field's own. Fill "Start here" once it has a few topics.
   - **New topic:** run `new topic <domain> <slug> --kind <kind>`, rewrite the heading in plain words, then fill `description:` and every section. "How I apply it" holds the steps the tries used: say how many projects that rests on, and leave the person's own habits for them to add. Open questions holds what the tries left unanswered, or "None yet." Under Sources, write "none read yet" if nothing was. Stamp a topic only when you have a line to put in it: check fails a topic that still has template text.
   - **Existing topic:** add the line, or move the label.
   - A written line carries its label, the lesson and its links. The links are its source: don't add a separate source note. An approved topic takes no draft line.
8. **Tag the tries and the projects.** Add the topic's `domain/topic` id to each cited try's `informs:`, so the try knows what it taught. It is the one field a finished try gains later: nothing else in the try changes. A try cited only under a topic's Open questions is tagged too. Add the domain to `domains:` on the page of every project whose tries you cited, so sessions on that project read it, and move any open question about domains that Adopt left there to Answered questions. One that was already answered stays as it was written.
9. **Check.** Run `index`, then `check`. Check fails a best practice whose tries come from fewer than two projects, a finding with no try, a Findings line with no label, a topic or domain page left unfilled, and a project whose tries inform a domain it doesn't list. Then save with `python _tools/workbench.py commit "Distill <what>"`.
