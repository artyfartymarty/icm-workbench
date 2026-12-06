# Share: a guide for another team

Turn a domain into a self-contained guide that someone working on a different scope can apply, for example a teammate who forecasts a different product line. They can't sit with you, so the guide has to carry the reasoning, the evidence and a way to test it against their own setup.

1. **Ask who it's for.** Find out their scope: their data or systems, cadence, tools, and what they do today. If they share their project, read it read-only, as in Adopt step 1, and keep nothing of theirs in the workbench beyond what the person approves.
2. **Stamp.** Copy `_templates/guide.md` to `exports/<domain>-guide-<YYYY-MM-DD>.md`.
3. **Fill it from the domain's topics.** Put best practices first, then findings, then speculation, each labelled. Evidence becomes one plain line, such as "held up in two projects, one weekly and one monthly". Never link into the workbench: the reader can't open it, and project details may not be theirs to see.
4. **Write "Apply this to your scope".** One checklist line per practice, phrased as a question about their setup, for example "Are your backtest folds cut at the date the data actually became available?" If you know their scope, mark which they already do and which to try first.
5. **Strip anything not theirs to see.** Remove project names, customer names, internal table or system names, numbers from private data, and personal data, unless the person says this reader may see them.
6. **Check.** `python _tools/workbench.py check` flags any link in `exports/`. Then the person reads the guide before sending it. Exports are products: when the domain changes, regenerate the guide instead of editing it.
7. **Suggest promotions.** If a practice is a short, stable procedure, suggest offering it to the team wiki as a skill. That's the team's call.
