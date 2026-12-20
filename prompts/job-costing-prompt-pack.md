# Job costing prompt pack

Copy-paste prompts for the office work that sits between the field tickets and the books: a weekly job-cost summary, estimated versus actual by cost code, a short cost-code list, a change-order draft, an end-of-job review, and a monthly status note for the owner or the bookkeeper.

This pack is for East Tennessee contractors, excavation and civil crews, trades, and small businesses. The language is meant for a superintendent or a bookkeeper. The tool organizes the notes you typed. A person still checks every hour, quantity, rate, price, and date.

This is general information from [East Tennessee Boots on the Ground AI Initiative](https://bootsai.org). It is not tax, legal, or accounting advice. A bookkeeper or CPA checks the numbers before they go into the books, a pay application, a bank package, or a tax return.

If you have not used an AI tool on shop work yet, start with the [30-day quick-start playbook](../playbooks/contractor-ai-quickstart.md). The daily-log prompt in Week 3 of that playbook is the field side of this office work.

## Do not paste

Public and unapproved AI tools keep a copy of what you type. Treat every paste as something that can leave the shop.

**Do not paste payroll or employee records, Social Security numbers, bank details, confidential client bids, or anything covered by a nondisclosure agreement.** That includes:

- A payroll register, a timesheet with a person's pay, a W-2, a 1099, or an employee file
- Bank account numbers, routing numbers, cancelled checks, or a pay-app package that shows them
- A live bid, an estimate spreadsheet, a unit-price sheet, or another company's numbers
- A signed contract, a subcontract, or an email marked confidential or covered by an NDA
- Gate codes, passwords, or photos from a government, laboratory, or nuclear site unless the contractor in charge has allowed that specific photo

Safe practice for this pack:

- Practice on the fictional job below first.
- For a real job, retype a short paraphrase. Use a job label, not the client's name. Use crew counts and machine types, not employee names. Leave pay rates out unless the owner has approved the tool for that kind of file.
- Strip notes on your own computer with the [field-notes redactor](../tools/field-notes-redactor/) if the notes still have prices, phones, emails, or addresses. Read the output yourself.
- If the owner has a paid tool and a written agreement that says job-cost files may go there, follow that agreement. These prompts still never require a live bid or a payroll file.
- Save the finished summary in the company folder you already use. An AI chat is not your filing cabinet.

On government, laboratory, and nuclear-related work, the owner's rules win. If you are not sure a document can be shared, leave it out.

## How to use a prompt in this pack

1. Read the "do not paste" list above.
2. Copy the prompt block. Replace every `[BRACKET]` with your own facts, or leave the fictional practice set in place.
3. If a number is not in your notes, leave the placeholder. Do not fill a hole with a guess so the draft "looks finished."
4. Read the draft the way you would read a new hire's draft. Check it against the tickets, the estimate, and the invoices.
5. A bookkeeper or CPA checks any number that will hit the books.

The tool must not invent hours, quantities, rates, prices, or dates. If those facts are missing, the draft leaves a blank and lists the gap.

## The practice job

Every prompt below can be run on this made-up job. It is not a real client, site, company, person, or price. The hours and quantities are practice numbers so you can see the shape of a draft. Do not treat them as production rates for your shop.

> **Ridge Lot Pad** — a fictional equipment-yard pad in Monroe County, Tennessee.
>
> - Job label for these prompts: Ridge Lot Pad. No client name.
> - Work: strip topsoil, cut and fill a pad, place crusher-run, and set a short storm run to an existing ditch. Building is by others.
> - Cost codes this shop is using on the practice job:
>   - `01-MOB` Mobilization
>   - `02-CLR` Clearing and stripping
>   - `03-EW` Earthwork, pad
>   - `04-STM` Storm pipe and structures
>   - `05-AGG` Aggregate / crusher-run
>   - `06-TRK` Trucking
>   - `07-SUB` Subcontract (none on this practice job unless a note says so)
> - Week of the practice tickets: Monday through Friday. The notes name the days. They do not name a calendar date, so a draft that invents a date is wrong.
> - No employee names. No pay rates. No client bid.

Use it as written. Do not "improve" the sample by pasting a real client's job on top of it.

---

## 1. Build a simple cost-code list

**Who this is for:** the owner or the office person who needs a short list the foreman will actually write on a ticket.

**You provide:**

- The kinds of work you self-perform
- Whether you already have codes in the books, or you are starting from a blank sheet
- How short the list needs to be (a small crew usually cannot keep 80 codes straight)

**The draft should look like:** a one-page list with a code, a plain name, and one line on what belongs on that code. A short "do not use this code for" note where two codes are easy to mix up. Any code you already use in the books stays as you typed it.

**The tool must not invent:** hours, quantities, rates, prices, or dates. It also must not invent a code you said you already use. If you typed your current codes, the draft keeps them.

**A person still checks:** that the list matches how you bid and how the bookkeeper already posts costs. A pretty list that does not match the books will make every later comparison useless.

```text
Help a small East Tennessee contractor build a simple job cost-code list. Write it so a superintendent can mark a ticket and a bookkeeper can post the cost. Short names. No accounting lecture.

Rules:
- Use only the work types I list. Do not add trades I did not mention.
- If I already use a code, keep that code. Do not renumber my list.
- If I do not have codes yet, propose short codes I can edit. Mark them "proposed."
- Do not invent hours, quantities, rates, prices, or dates.
- Do not give tax, legal, or accounting advice.
- Keep the list short enough for a field ticket. If I asked for a short list, do not return a long one.

What I do:
[WORK TYPES — example: site grading, storm pipe, gravel drives, trucking with our own trucks, occasional subcontract for seeding]

Codes I already use, or "none yet":
[EXISTING COST CODES]

How many codes I want, at most:
[NUMBER, or "keep it under 12"]

Return:
1. The list: Code | Name | What goes on this code | Easy mix-up to avoid
2. Codes I typed that you kept unchanged
3. Questions I should answer before we print this for the crew
```

**You still have to:** walk the list with the foreman and the bookkeeper. If the crew will not write the code on the ticket, the code does not exist.

---

## 2. Turn daily field reports and tickets into a weekly job-cost summary

**Who this is for:** the office person who gets a stack of daily logs, time tickets, and equipment tickets on Friday or Monday.

**You provide:**

- The job label and the week, using only dates or day names that are on the tickets
- Your cost-code list
- Each day's notes: crew counts, labor hours, machine hours, truck loads or hours, materials received, and the cost code if the ticket has one
- Anything the tickets leave blank

**The draft should look like:** one table for the week, grouped by cost code, with columns for labor hours, equipment hours, trucking, materials, and subcontract. A second list of tickets that were missing, unsigned, or had no cost code. A third list of facts you still have to confirm. No dollar totals unless you typed both the hours and the rate.

**The tool must not invent:** hours, quantities, rates, prices, or dates. If Thursday's truck ticket is missing, Thursday trucking stays blank. The draft does not "fill a normal day."

**A person still checks:** that the hours match the tickets, that the cost codes match the work, and that a missing ticket is chased before anyone treats the week as complete.

```text
Turn these field reports and tickets into a weekly job-cost summary for a small contractor. Use only the facts I typed. Write it so a superintendent and a bookkeeper can both read it.

Rules:
- Do not invent hours, quantities, rates, prices, dates, crew counts, or deliveries.
- If a ticket is missing a number, leave that cell blank and list it under "Missing from the tickets."
- If a line has no cost code, put it under "Needs a cost code." Do not guess the code.
- Do not add employee names. Use the crew counts and machine types I give.
- Do not calculate dollars unless I typed both the hours (or quantity) and the rate. If I did, show the math. If either is missing, leave the dollar cell blank.
- Do not give tax, legal, or accounting advice.

Job label: [JOB LABEL]
Week: [WEEK OR "days named in the notes; no calendar date given"]
Cost codes: [COST CODES]

Tickets and daily notes (practice set, or my notes with names, pay, and client details already removed):
[PASTE STRIPPED NOTES]

Return:
1. Job label and week, using only what I typed
2. Summary table: Cost code | Labor hours | Equipment hours | Trucking | Materials | Subcontract | Notes from the tickets
3. Daily lines that had no cost code
4. Missing tickets or blank numbers
5. Questions for the superintendent before this week is treated as complete
```

**You still have to:** match the draft to the paper tickets. A clean table built from a missing Thursday is a wrong table.

### Short fictional worked example

This example is fictional. It is not a real company, client, person, job, or price. The hours and quantities are practice numbers only.

**What was typed** (stripped notes, Ridge Lot Pad):

```text
Job label: Ridge Lot Pad
Week: Monday through Friday. No calendar date on the tickets.
Cost codes: 01-MOB, 02-CLR, 03-EW, 04-STM, 05-AGG, 06-TRK, 07-SUB

Monday: Mobilize. 01-MOB. Crew: 1 operator, 1 laborer, 1 foreman. Excavator 2 hours on the trailer and setup. Labor: operator 2, laborer 2, foreman 2. No trucking. No materials.
Tuesday: Strip topsoil. 02-CLR. Same crew. Excavator 8 hours. Labor: operator 8, laborer 8, foreman 8. Trucking: our dump truck 6 hours, 02-CLR / 06-TRK not marked on the ticket. Material: none.
Wednesday: Cut and fill pad. 03-EW. Same crew. Excavator 8, dozer 8. Labor: operator 8, laborer 8, foreman 8. Trucking ticket missing.
Thursday: Storm. 04-STM. Same crew. Excavator 7 hours. Labor hours not written on the ticket. Pipe delivered: 40 feet of 15-inch. Quantity used: not written.
Friday: Place crusher-run. 05-AGG. Same crew. Skid steer 6 hours. Labor: operator 6, laborer 6, foreman 6. Crusher-run delivered: 8 loads. Loads placed: not written. Trucking: hired truck, hours blank, 06-TRK.
No subcontract notes. No rates. No prices.
```

**What a usable draft looks like.** Monday labor and excavator hours can go on `01-MOB`. Tuesday labor and excavator hours can go on `02-CLR`. Tuesday trucking stays in a "needs a cost code" list because the ticket did not say `02-CLR` or `06-TRK`. Wednesday labor, excavator, and dozer hours can go on `03-EW`. Wednesday trucking stays blank. Thursday excavator hours can go on `04-STM`. Thursday labor hours stay blank. Thursday pipe used and Friday loads placed stay blank. Friday labor and skid-steer hours can go on `05-AGG`. Friday hired-truck hours stay blank on `06-TRK`. The draft does not invent a Thursday crew-hour total from "same crew," and it does not invent a calendar date. Missing items are listed as questions for the superintendent.

**What a bad draft looks like.** It fills Thursday with 8 labor hours because the other days were 8. It assigns Tuesday's truck to `06-TRK` without saying the ticket was silent. It prices the pipe. It dates the week. Throw that draft out and run the prompt again, or finish the table by hand from the tickets.

---

## 3. Compare estimated versus actual cost by cost code

**Who this is for:** the owner or estimator who wants to see where the job is running long, without asking the tool to explain the job from thin air.

**You provide:**

- The cost-code list
- Estimated hours, quantities, or dollars, copied from your own estimate sheet after you have removed anything you are not allowed to paste
- Actual hours, quantities, or dollars to date, copied from the job-cost summary or the books
- Any field note that already explains a difference, if you have one

If the estimate is a confidential bid, do not paste the bid. Type a stripped comparison sheet: cost code, estimate figure, actual figure. Leave the client name and the bid number off.

**The draft should look like:** one row per cost code, with estimate, actual, and the difference. A variance list that says "over," "under," or "cannot compare" when a number is missing. A question for a person on every over-run. No story about why the crew was slow unless your notes already said why.

**The tool must not invent:** hours, quantities, rates, prices, or dates. It must not invent a cause. "Excavator hours are over the estimate" is a fact from your numbers. "Rock slowed the crew" is a cause, and it belongs in the draft only if you typed it.

**A person still checks:** the arithmetic, the source of each estimate number, and whether the actuals include every ticket and invoice. Then a person decides what to look at on the job: production, weather, a missed quantity, a wrong code, or extra work.

```text
Compare estimated versus actual cost by cost code for one job. I will investigate every variance. You only line the numbers up and list what I need to look at.

Rules:
- Use only the estimate figures and actual figures I typed.
- Do not invent hours, quantities, rates, prices, dates, or percent complete.
- If a code is missing an estimate or an actual, write "cannot compare" and do not fill the hole.
- Show the difference as actual minus estimate. If I typed hours, compare hours. If I typed dollars, compare dollars. Do not convert hours to dollars unless I typed the rate.
- Do not invent a cause. If my notes give a cause, quote it as "notes say." If they do not, write "cause not in the notes."
- Flag a variance for a person to investigate. Do not tell me the job is fine or in trouble.
- Do not give tax, legal, or accounting advice.

Job label: [JOB LABEL]
Cost codes: [COST CODES]
As-of date, or "not given": [DATE OR "not given"]

Estimate figures (stripped):
[ESTIMATE BY COST CODE — hours, quantities, or dollars, as I keep them]

Actual figures to date (stripped):
[ACTUAL BY COST CODE]

Field notes that already explain a difference, or "none":
[NOTES OR "none"]

Return:
1. Comparison table: Cost code | Estimate | Actual | Difference | Hours, quantity, or dollars | Can compare?
2. Variances for a person to investigate, largest difference first, using only codes I could compare
3. Codes that cannot be compared, and which number is missing
4. Causes that were already in my notes, quoted, separate from causes that were not
5. A short list of questions for the superintendent or estimator
```

**You still have to:** check the math with a calculator or the spreadsheet. Then walk the job or the tickets. A variance list is a to-do list, not a finding.

---

## 4. Draft change-order or extra-work documentation from field notes

**Who this is for:** the owner or office person who needs a clean write-up of extra work before anyone prices it or sends it.

**You provide:**

- What the original scope said, in your own words
- What the field notes say happened
- Who asked for the extra work, if the notes say
- Dates, hours, quantities, and equipment time only if they are in the notes
- Photos or ticket numbers as a list of what you have on file, not as uploads of a confidential job file

**The draft should look like:** a one-page extra-work note for internal review: original scope, what changed, what the notes say was done, hours and quantities from the notes, open items, and a blank for price. It is labeled as a draft for review. It is not a signed change order and not a notice letter unless you later turn it into one yourself.

**The tool must not invent:** hours, quantities, rates, prices, or dates. It must not invent a client instruction, a signature, or a contract clause. If the notes do not say who directed the work, the draft says "not stated."

**A person still checks:** the contract or the proposal for how extra work is supposed to be handled, the tickets, and whether this is actually outside the original scope. This prompt is not legal advice. Do not send the draft as a claim.

```text
Draft an internal change-order / extra-work write-up from field notes. A person at my company will review it before anyone prices it or sends it. This is not a legal notice and not a signed change order.

Rules:
- Use only the facts in my notes.
- Do not invent hours, quantities, rates, prices, dates, or who directed the work.
- If a number is missing, write "[from tickets]" or "[estimator to fill]" and list it under Open items.
- Separate: original scope as I described it | what the notes say changed | work the notes say was done | what is still unknown.
- Do not say the owner owes money. Do not cite a contract clause I did not paste.
- Do not give tax, legal, or accounting advice.
- Label the draft: "Internal draft for review. Not sent."

Job label: [JOB LABEL]
Original scope, in my words:
[ORIGINAL SCOPE]

Field notes (stripped):
[EXTRA-WORK NOTES]

Hours, quantities, equipment time, and dates that are actually on the tickets, or "not written":
[TICKET FACTS]

Return:
1. Title and the line "Internal draft for review. Not sent."
2. Original scope
3. What changed, using only the notes
4. Work the notes say was done
5. Hours, quantities, and equipment time from the tickets, with blanks where the tickets are silent
6. Price: leave blank
7. Open items a person must confirm before this goes any further
```

**You still have to:** read the proposal or contract yourself, or have the person who handles contracts read it. Decide whether to price the work, and decide whether and when to send anything. The draft does not make that call.

---

## 5. End-of-job cost review and lessons-learned notes

**Who this is for:** the estimator and the owner, after the work is done and the last tickets are in, before the next similar bid.

**You provide:**

- Estimate versus actual by cost code, after a person has checked the numbers
- Field notes on weather, rock, wet soils, missed tickets, extra work, and production, if you have them
- What you want the next estimate to remember

**The draft should look like:** a short closeout note: where the job beat or missed the estimate, which misses have a cause in the notes, which misses still need a person to explain them, and a lessons-learned list written as notes for the next estimate. No new production rates unless you typed the hours and the quantities and asked for the math.

**The tool must not invent:** hours, quantities, rates, prices, or dates. It must not invent a lesson the notes do not support. "Keep a rock allowance" is a lesson only if rock showed up in your notes or you asked to consider it as a question.

**A person still checks:** that the job is actually closed in the field, that late invoices are in, and that any production rate written down for the next bid came from this job's checked quantities and hours, not from the chat.

```text
Write an end-of-job cost review and lessons-learned notes for a small contractor. The estimator will use this on the next similar bid. Use only the numbers and notes I typed.

Rules:
- Do not invent hours, quantities, rates, prices, dates, or causes.
- If a cost code cannot be compared, say so. Do not fill it.
- A lesson must point to a number or a note I provided. If I did not provide it, write it as a question, not as a finding.
- If I ask for a production rate, calculate it only from hours and quantities I typed, and show the math. If either is missing, leave the rate blank.
- Do not give tax, legal, or accounting advice.
- Do not say the next bid should use a dollar amount. The estimator prices the next job.

Job label: [JOB LABEL]
Estimate versus actual, already checked by a person:
[CHECKED COMPARISON]

Field and office notes:
[CLOSEOUT NOTES]

Quantities installed, if I have them:
[QUANTITIES OR "not given"]

Return:
1. Job label and a one-paragraph closeout summary that uses only my facts
2. Cost codes that finished over, under, or too close to call from the numbers I gave
3. Misses with a cause already in the notes
4. Misses with no cause in the notes, listed for a person to explain
5. Lessons for the next estimate, each tied to a note or a number
6. Questions still open, including any late ticket or invoice I mentioned
```

**You still have to:** wait until the bookkeeper says the job costs are complete enough to review. A closeout written before the last trucking invoice is in will teach the next estimate the wrong lesson.

---

## 6. Monthly WIP-style status summary for the owner or bookkeeper

**Who this is for:** the owner who wants one page per job, or one page for the open jobs, before sitting down with the bookkeeper.

This is a status summary. It is not a work-in-progress schedule for a bank, a bonding company, or a tax return. Those packages come from the books, and a bookkeeper or CPA prepares or checks them.

**You provide:**

- Each open job's label
- Contract amount, approved changes, billed to date, and cost to date, only if you are allowed to type those figures into the tool you are using
- Estimated cost to complete, if the estimator has written one
- Percent complete, only if your shop already uses a method and a person has stated the percent
- Open change orders and missing tickets

If you are on a public tool, do not paste contract amounts from a confidential bid or a pay application. Type a stripped status: job label, percent complete if you have it, and "figures in the job folder" for the dollars. The bookkeeper still works from the books.

**The draft should look like:** a short monthly packet: one block per job, with the figures you typed, blanks where you did not type a figure, open items, and a question list for the bookkeeper. No earned-revenue calculation unless you typed the method and every input and asked for the arithmetic. Even then, the draft is a worksheet for the bookkeeper to check.

**The tool must not invent:** hours, quantities, rates, prices, dates, percent complete, cost to complete, or billings. It must not pick a percent-complete method.

**A person still checks:** every dollar against the books, every percent against the method your shop actually uses, and every job the bookkeeper says is still open. The owner reads the packet. The bookkeeper or CPA checks the numbers.

```text
Build a monthly WIP-style status summary for the owner and the bookkeeper. This is a status note, not a financial statement, not a bank package, and not tax or accounting advice.

Rules:
- Use only the figures and notes I typed.
- Do not invent hours, quantities, rates, prices, dates, contract amounts, billings, cost to date, cost to complete, or percent complete.
- If I did not type a figure, leave it blank and list it under "Bookkeeper to fill from the books."
- Do not choose a percent-complete method. If I did not type a percent, leave it blank.
- Do not calculate earned revenue, overbilling, or underbilling unless I typed the method and every input. If I did, show the math and label it "worksheet only — bookkeeper or CPA checks."
- Do not give tax, legal, or accounting advice.

Month: [MONTH OR "not given"]
Jobs:
[FOR EACH JOB: label, contract amount or "in the job folder", approved changes or blank, billed to date or blank, cost to date or blank, estimated cost to complete or blank, percent complete or blank, open change orders, missing tickets]

Return:
1. Month and a list of jobs, using only what I typed
2. One block per job: figures I typed | blanks | open items
3. A question list for the bookkeeper
4. A question list for the owner or superintendent
5. This line at the bottom, exactly: "Bookkeeper or CPA checks these numbers against the books before anyone uses them."
```

**You still have to:** sit down with the bookkeeper. A status note that looks complete is still a draft until the books agree with it.

---

## Human sign-off before a job-cost number is used

Complete this before a weekly summary, a variance list, a change-order draft, a closeout, or a monthly status note is treated as finished. Initials belong to a person.

- The tickets, logs, and invoices were checked. Hours and quantities were not taken from the chat.
- Missing tickets are listed, and someone is chasing them.
- Cost codes match the work and match the books.
- Estimate figures came from the estimate sheet, not from a guess in the draft.
- No payroll file, Social Security number, bank detail, confidential bid, or NDA document was pasted into a public or unapproved tool.
- Change-order wording was reviewed against the proposal or contract by a person. Nothing was sent as a claim from the draft alone.
- A bookkeeper or CPA checked any number that will hit the books, a pay application, a bank package, or a tax return.

If any line is blank, the number is not ready.

## If you improve this pack

Send a pull request with the tighter prompt or the blank line your office still had to add by hand. Use a fictional job, as this file does. Do not include real client names, bid numbers, prices, payroll, drawings, or employee information.

If a prompt in here invented hours, quantities, rates, prices, or dates when you ran it on the sample, that is a bug in the prompt. Report it.
