# Review: the person checks what was drafted

Adopt, and any mode that ran while the person was away, leaves drafts: pages that carry the line "Draft, waiting for review", open questions on the project page, and planned tries. Review is the person looking them over with you. Until it is done, none of it counts as approved.

Run it when the person says "review the drafts", "let's go through the open questions" or "I'm back", and when `python _tools/workbench.py status` lists a project under "Drafts waiting for review".

Review needs the person. If they aren't there, report what is waiting and stop.

Keep it short (rule 12). The person reads one summary and corrects it. They are not walked through the pages, and one round of questions is the aim.

## 1. Sum up what is waiting

Run `python _tools/workbench.py status`. For the project in question, read its page, its Open questions and its `_index.md`, which lists the pages still marked as drafts and the planned tries. Then give the person one summary, short enough to read in a minute:

- what the project is for and what done means, as the pages have them
- the parts by name, and each register with what it lists
- how many tries, decisions and requirements were drafted, and by name only the ones you are least sure of: a verdict of `unclear`, a date not recorded, anything marked "(unconfirmed)", a decision whose decider is `unknown` or rests on someone else's note
- each planned try, in one line
- the next step you would set

## 2. Ask once

In the same message, ask:

- What is wrong or missing in the summary. This one question covers the parts, the requirements, the registers, the recovered tries and decisions, and the next step. What the person does not correct stands as drafted.
- At most three of the open questions: the ones whose answer changes the pages or what happens next. The objective and what done means come first where the pages say `unknown`; where the pages hold a reading recovered from the sources, the summary has already put it to them. Who decided comes next: name every decision whose decider is unknown or unconfirmed in a single question.

Leave the other open questions open. They are asked when their answer is needed, and the review closes without them. Don't ask whether to make a domain, which is Distill's to raise, or anything the person has already said in this conversation.

If an answer raises something you need now, ask that, once. A review can also stop part-way: what the person wants to come back to stays a draft.

## 3. Write down what they said

Write what they said, not a tidier version of it. If an answer contradicts a page, say so and ask which is right.

For an answer to an open question:

- **Write the fact on its page**, replacing `unknown` or "(unconfirmed)". The page is the home of the fact. The question only pointed at the gap.
- **Move the question** from "Open questions" to "Answered questions" at the end of the project page, keeping its id, and add the date and the answer in one line: `- Q3: <the question> Answered YYYY-MM-DD: <the answer, or where on the page it now lives>`. Add the section if the page has none. If only part of it was answered, say which part, and open a new question for the rest.
- **If the answer is a choice between alternatives**, it is a decision: add a `decisions.md` entry, decided by the person, dated today.
- **If the person doesn't know either**, the question stays open. Add who might know, if they say.

An id is never reused: a new question takes the number after the highest in either list. On a page that still numbers its questions `1.`, `2.`, rewrite them as `- Q1:`, `- Q2:` when you first touch the list, keeping the numbers.

For a correction:

- **Tries and decisions.** Correct in place what they say is wrong: until the review closes, a draft is yours to correct. Where they confirm who decided something, write "the person (confirmed YYYY-MM-DD)", or the name or role they give. A decider they did not confirm stays as it was written. An attempt they remember that is not written up becomes a try, as in Adopt's step 3, or a line under "Older attempts not yet written up". Date it as they say. When they give only a rough day, use it and start the Result with "Around this date, as the person recalls". A decision that comes to light this way goes into `decisions.md` at its date.
- **Parts.** A heading can be reworded freely. To split, merge or rename a part's folder, move its pages, update `part:` in its tries, and let `check` find the links to fix.
- **Requirements.** One they don't recognise comes off: its bullet stays, marked dropped the way the workbench's `CONTEXT.md` says. One that is missing goes on with the next id. Until the review closes this needs no decision entry. After it, every change does.
- **Registers.** One they want changed gets its columns changed. One they don't want is dropped: its page is deleted, and `decisions.md` records why, together with the kinds that were turned down, so a later Shape doesn't raise them again.
- **Planned tries.** One they say to run is run as Iterate describes, from "Run". One they drop is marked dropped. The others stay planned.

An "(unconfirmed)" mark comes off only where the summary put that very thing in front of the person and they let it stand: they have seen it. Any other keeps its mark until it is confirmed.

## 4. Close the review

1. Remove the draft line from every drafted page of the project: the summary stood for all of them. A page the person wants to come back to keeps it, and the question it names stays open.
2. When no page of the project carries the line, move the question that asked for the review to "Answered questions". If it asked for anything else that got no answer, open a new question for that first. Then add one `decisions.md` entry headed `## YYYY-MM-DD: Reviewed the drafted pages`, decided by the person. It says what they looked over, which is the summary and whatever else they opened, what they corrected, and what is still open. It also lists the registers that stand, as your suggestion, and the kinds that were turned down, so a later Shape doesn't raise them again. From this entry on, the project's tries and decisions are history: added to, never rewritten.
3. Set `next:` to the step they named, or to the one you proposed if they did not change it, and say which in your report. Change `status:` if they say the 30-day guess was wrong. Set `updated:` on each page you changed.

## 5. Check

Run `index`, then `check`. Check fails a page that still carries a draft line after its question was answered, and a question id that sits in both lists. Save with `python _tools/workbench.py commit "Review <project>"`.

Report in a few lines: what was corrected, what was answered and what is still open. If the project has tries with verdicts, offer Distill.
