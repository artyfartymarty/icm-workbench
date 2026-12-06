# Review: the person checks what was drafted

Adopt, and any mode that ran while the person was away, leaves drafts: pages that carry the line "Draft, waiting for review", open questions on the project page, and planned tries. Review is the person going through them with you. Until it is done, none of it counts as approved.

Run it when the person says "review the drafts", "let's go through the open questions" or "I'm back", and when `python _tools/workbench.py status` lists a project under "Drafts waiting for review".

Review needs the person. If they aren't there, report what is waiting and stop.

## 1. See what is waiting

Run `python _tools/workbench.py status`. For the project in question, read its page, its Open questions and its `_index.md`, which lists the pages still marked as drafts and the planned tries. Tell the person in a few lines what is waiting: how many questions, which pages are drafts, which tries are planned. Ask where they want to start.

A review can stop part-way. What was not reached stays a draft.

## 2. Answer the open questions

Take them a few at a time, the ones that unblock the most first: the objective and what done means, then who decided what, then the rest.

For each answer:

- **Write the fact on its page**, replacing `unknown` or "(unconfirmed)". The page is the home of the fact. The question only pointed at the gap.
- **Move the question** from "Open questions" to "Answered questions" at the end of the project page, keeping its id, and add the date and the answer in one line: `- Q3: <the question> Answered YYYY-MM-DD: <the answer, or where on the page it now lives>`. Add the section if the page has none.
- **If the answer is a choice between alternatives**, it is a decision: add a `decisions.md` entry, decided by the person, dated today.
- **If the person doesn't know either**, the question stays open. Add who might know, if they say.
- **If the answer raises something new**, add that as a new question with the next id.

Write down what they said, not a tidier version of it. If an answer contradicts a page, say so and ask which is right.

An id is never reused: a new question takes the number after the highest in either list. On a page that still numbers its questions `1.`, `2.`, rewrite them as `- Q1:`, `- Q2:` when you first touch the list, keeping the numbers.

## 3. Go through the recovered history

Recovered tries and decisions are drafts until the review closes. Don't ask the person to read every page. Show them the lists: each try with its date, question and verdict (the tries indexes have these), and each decision with its title and "Decided by". Point first at the ones you were least sure of: a verdict of `unclear`, a date not recorded, "(unconfirmed)", "Decided by: unknown".

- Correct in place what they say is wrong. Until the review closes, a draft is yours to correct.
- Where they confirm who decided something, write it: "the person (confirmed YYYY-MM-DD)", or the name or role they give.
- An attempt they remember that is not written up becomes a try, as in Adopt's step 3, or a line under "Older attempts not yet written up". Date it as they say. When they give only a rough day, use it and start the Result with "Around this date, as the person recalls". A decision that comes to light this way goes into `decisions.md` at its date.
- What they can't confirm stays as it is, with its question open.

## 4. Settle what was proposed

- **Parts.** Ask whether the split matches how they think about the system. A heading can be reworded freely. To split, merge or rename a part's folder, move its pages, update `part:` in its tries, and let `check` find the links to fix.
- **Requirements.** Read each part's list to them. One they don't recognise comes off: its bullet stays, marked dropped the way the workbench's `CONTEXT.md` says. One that is missing goes on with the next id. Until the review closes this needs no decision entry. After it, every change does.
- **Registers.** For each one drafted: keep it, change its columns, or drop it. A dropped register's page is deleted, and `decisions.md` records why, together with the kinds that were turned down, so a later Shape doesn't raise them again.
- **Planned tries.** For each: run it, change the plan, or drop it. Running one is Iterate, from "Run".

## 5. Close the review

1. Remove the draft line from every page the person reviewed. A page they did not reach keeps it, and the question it names stays open.
2. When no page of the project carries the line, move the question that asked for the review to "Answered questions". If it asked for anything else that got no answer, open a new question for that first. Then add one `decisions.md` entry headed `## YYYY-MM-DD: Reviewed the drafted pages`, decided by the person, saying what was corrected and what is still open. From this entry on, the project's tries and decisions are history: added to, never rewritten.
3. Ask what the next step is and set `next:`. If they asked you to close and named none, set `next:` to what the pages say comes next and name it in your report, for them to change. Change `status:` if they say the 30-day guess was wrong. Set `updated:` on each page you changed.

## 6. Check

Run `index`, then `check`. Check fails a page that still carries a draft line after its question was answered, and a question id that sits in both lists. Save with `python _tools/workbench.py commit "Review <project>"`.

Report what was answered, what was corrected and what is still open. If the project has tries with verdicts, offer Distill.
