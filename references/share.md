# Share: a guide for another team

Turn a domain into a self-contained guide that someone working on a different scope can apply. They can't sit with you, so the guide has to carry the reasoning, the evidence and a way to test it against their own setup.

1. **Ask who it's for.** Find out their scope: their data or systems, cadence, tools, and what they do today. If they share their project, read it read-only, as in Adopt step 1, and keep nothing of theirs in the workbench beyond what the person approves. What you don't know about their setup goes into the guide as not known. Don't guess it.
2. **Stamp.** Run `python _tools/workbench.py new guide <domain> <reader>`, where the reader is a slug for who it is for. It makes `exports/<domain>-for-<reader>-<date>.md`.
3. **Fill it from the domain.**
   - Read the domain's index, then the Findings of the topics that bear on the reader's scope. Leave out the topics that don't, and say in one line what was left out.
   - Put best practices first, then findings, then speculation, each labelled. A section with nothing in it says "None yet" and why.
   - Evidence becomes one plain line saying how many projects it held up in. You may say the kind of data and the kind of decision the evidence comes from, so the reader can judge whether it carries over, but never its name or its numbers.
   - Never link into the workbench: the reader can't open it, and project details may not be theirs to see.
4. **Write "Apply this to your scope".** Above the checklist, say what you know about their setup and what you don't. Then one checklist line per practice or finding, phrased as a question about their setup Tick only what you know they already do, and mark what to try first.
5. **Keep it short.** Lead with the few lines that matter most for this reader. A guide read in one sitting gets used, so leave the rest out.
6. **Strip anything not theirs to see.** Remove project names, customer names, internal table or system names, numbers from private data, and personal data, unless the person says this reader may see them.
7. **Check.** `python _tools/workbench.py check` flags any link in `exports/` and any template text left in the guide. Save with `commit`. Then the person reads the guide before sending it. Exports are products: when the domain changes, regenerate the guide instead of editing it.
8. **Suggest promotions.** If a practice is a short, stable procedure, suggest offering it to the team wiki as a skill. That's the team's call.
