# Practical AI Playbook for East Tennessee Nonprofits & Community Organizations

A working guide for volunteer coordinators, board secretaries, treasurers, and executive directors of small local nonprofits, civic clubs, pantries, and community groups. The work is the work you already do: board agendas and minutes, a first draft of a grant narrative or Letter of Inquiry, volunteer posts and shift reminders, donor thank-you notes, and a quarterly update the community can read.

You do not need new software. You need one chat tool the board or the executive director has approved, a half hour, and the discipline to treat every draft like it came from a new volunteer.

This playbook is general information from [East Tennessee Boots on the Ground AI Initiative](https://bootsai.org). It is not legal, tax, accounting, grant, or fundraising advice. A person at your organization still signs off on motions, votes, dates, dollar figures, donor names, and any wording that will go on a receipt or a grant form.

If you have not used an AI tool on office work yet, the [30-day contractor quick-start](contractor-ai-quickstart.md) uses the same rules: do not paste private records, and a person checks the draft. The tasks in this file are written for a pantry, a civic club, or a small nonprofit office.

## Rules before you paste anything

These rules apply to every prompt below. They are the point of the playbook, not a footnote.

1. **Do not paste private records into a public or unapproved tool.** Public and free tools keep a copy of what you type. Treat every paste as something that can leave the office.
2. **Practice on the fictional notes in this playbook first.** For real work, read the file on your own computer and type a short paraphrase. Take out names, phone numbers, emails, addresses, and dollar amounts unless the board has approved that tool for those facts.
3. **A person checks every motion, vote, date, dollar figure, donor name, and headcount** before it goes to the board, a funder, a volunteer, or a donor. The tool does not own the minutes, the books, or the receipt.
4. **An AI chat is not your filing cabinet.** Save the finished minutes, grant draft, volunteer list, and thank-you in the folder you already use. Chats get lost, and some public tools use chats to train a model.
5. **The board or the executive director names the approved tool.** Personal accounts, mystery browser extensions, and add-ons that can read organization email or the donor list stay off until that person turns a specific one on.

If your organization already has a paid tool and a written agreement that says these files may go there, follow that agreement. The exercises below assume you might be on a public tool, so they never require a live donor list, a client file, or a bank statement.

## Do not paste

**Never paste donor Social Security numbers, bank or card details, beneficiary or client personal or medical case files, volunteer background checks, or private board personnel or legal matters into a public or unapproved AI tool.** That includes:

- A donor record with a Social Security number, a bank account, a routing number, a card number, or a cancelled check
- A pantry intake form, a client case note, a medical detail, a household address, or a photo of a person receiving help
- A volunteer application, a background-check result, a reference letter, or a copy of a driver's license
- Board discussion of hiring, firing, pay, a complaint, a lawsuit, or advice from a lawyer
- Passwords, alarm codes, the building key code, or a login for the donor software
- A full export from the donor database, the volunteer roster, or the accounting file

Safe practice for this playbook:

- Practice on the fictional Tellico Creek notes below first.
- For real notes, retype a short paraphrase. Use a role ("the treasurer," "the volunteer coordinator") when a name is not needed. Leave gift amounts out of a public tool unless the board has approved that tool for those figures.
- Strip notes on your own computer with the [field-notes redactor](../tools/field-notes-redactor/) before you paste. It replaces names you list, phone numbers, emails, street addresses, and dollar amounts. Names are not automatic: pass each person, donor, volunteer, or organization name with `--term`. Read the output yourself. The script misses nicknames, landmarks, and names you did not list.
- Save the finished document in the organization folder. Do not leave the only copy in the chat.

If you are not sure a note can be shared, leave it out.

## How to use a prompt in this playbook

1. Read the rules and the "do not paste" list above.
2. Copy the prompt block. Replace every `[BRACKET]` with your own facts, or leave the fictional practice set in place.
3. If a number, a name, a date, or a vote is not in your notes, leave the placeholder. Do not fill a hole with a guess so the draft "looks finished."
4. Read the draft the way you would read a new volunteer's draft. Check it against the notebook, the sign-in sheet, the bank deposit, and the last approved minutes.
5. A person sends it, files it, or puts it on the agenda. The tool does not.

The tool must not invent motions, votes, dates, dollar figures, beneficiary counts, impact numbers, grant amounts, partner commitments, volunteer names, or donor names. If those facts are missing, the draft leaves a blank and lists the gap.

## The practice organization

Every prompt below can be run on this made-up organization. It is not a real pantry, church, club, funder, donor, volunteer, or person. The counts and dollar figures are practice numbers so you can see the shape of a draft. Do not treat them as facts about Monroe County.

> **Tellico Creek Community Pantry** — a 100% fictional food pantry in Monroe County, Tennessee.
>
> - Open Tuesday and Thursday, 10 a.m. to 1 p.m. The building is borrowed. No street address is given in these notes.
> - Last month the pantry handed out grocery boxes on eight open days. The coordinator counted 46 households on the sign-in sheet. That count is a practice number.
> - The board meets on the second Tuesday. The last meeting was a practice date: March 10. Five board members were present. Two were absent.
> - Practice motion: buy a used chest freezer, not to exceed $400, paid from the equipment line. Moved by a board member. Seconded. Vote: 5 yes, 0 no, 0 abstain. Motion carried.
> - The treasurer reported a practice checking balance of $1,240. That figure is for this exercise only.
> - Next Saturday is a practice packing day, 9 a.m. to noon. The coordinator needs four volunteers. Two have already said yes. Names of those two are not in these notes.
> - A practice donor gift of $75 was received last week. The donor asked to be listed as "a neighbor." No receipt has been written yet.
> - A local grocer sometimes drops off day-old bread. That grocer has not promised a weekly delivery, and the notes do not name the store.
> - No grant has been awarded. The pantry is considering a short Letter of Inquiry to a fictional county community fund. The request amount has not been set.

Use it as written. Do not "improve" the sample by pasting a real organization's notes on top of it.

### Sample rough notes for practice

These notes are fictional. They are messy on purpose, the way a secretary's notebook or a coordinator's text often looks. Run the prompts on this set before you use real notes.

**Board meeting, rough notes (fictional):**

```text
Tue Mar 10. Tellico Creek Community Pantry board. Monroe County.
Present: 5. Absent: 2. Names not written in these notes.
Called to order about 6:10. Last month minutes: approved, no changes noted.
Treasurer: checking practice balance $1,240. No other accounts mentioned.
Pantry report: 8 open days last month. 46 households on the sign-in sheet.
Freezer: old one quit. Need a used chest freezer. Motion: buy used chest freezer, not to exceed $400, from equipment line. Moved. Seconded. Vote 5-0-0. Carried.
Packing day next Saturday 9 to noon. Need 4 volunteers. 2 already said yes. Names not in notes.
Grocer bread: sometimes drops off. No weekly promise. Store not named.
Grant: talking about a short LOI to a fictional county community fund. Amount not set. No partner letters yet.
Next meeting: second Tuesday in April. Time not written.
Adjourned about 7:05.
```

**Grant facts (fictional):**

```text
Organization: Tellico Creek Community Pantry, fictional, Monroe County, Tennessee.
What we do: grocery boxes on Tuesday and Thursday, 10 a.m. to 1 p.m.
Last month: 8 open days, 46 households on the sign-in sheet. That is one month, not a year.
Need: used chest freezer, board approved up to $400 from the equipment line.
Also need: more Saturday packing help. 4 volunteers needed. 2 already said yes.
Request amount for the LOI: not set.
Partner commitments: none in writing. A grocer sometimes drops off bread. No weekly promise. Store not named.
Do not invent a yearly household count, a poverty rate, or a list of partner agencies.
```

**Volunteer and event facts (fictional):**

```text
Event: Saturday packing day, Tellico Creek Community Pantry, Monroe County.
Time: 9 a.m. to noon.
Need: 4 volunteers. 2 already said yes. Names not in these notes.
Work: sort donated groceries, pack boxes, wipe tables, take boxes to the pickup table.
Bring: closed-toe shoes. Gloves if you have them.
Where to park and the street address: not in these notes. Coordinator will send that separately.
Contact: volunteer coordinator. Phone and email not in these notes.
```

**Donor and update facts (fictional):**

```text
Gift: $75 received last week. Donor asked to be listed as "a neighbor."
Thank-you: short note from the treasurer. Receipt wording is not in these notes. Treasurer will add it from the receipt file.
Quarter: last three months. Only facts we have: pantry open Tuesday and Thursday; last month 8 open days and 46 households; board approved a used freezer up to $400; Saturday packing day needs volunteers.
Do not invent a yearly total, a list of named donors, or a claim that gifts are tax-deductible.
```

---

## 1. Board meetings: agendas, minutes, and action items

**Who this is for:** the board secretary, or the person who takes notes when the secretary is absent.

**Goal:** get a usable agenda, a clean draft of the minutes, and a short action list without spending the evening rewriting the notebook. The tool organizes the notes. The secretary still owns the minutes.

**Hard rule for this section:** do not paste a recording, a full minute book, or a discussion of personnel, pay, a complaint, or legal advice into a public tool. Type the agenda items and the decisions. Leave the private discussion in the notebook.

### Prompt: board meeting agenda

```text
Draft a one-page board meeting agenda for a small East Tennessee nonprofit or community group. Write it so a volunteer board can follow it. Short lines. No filler.

Rules:
- Use only the items I list. Do not add reports, votes, or guests I did not name.
- If a time, a presenter, or a document is missing, write "[secretary to fill]."
- Do not invent motions, votes, dates, or dollar figures.
- Do not give legal, tax, or accounting advice.
- Mark any item that needs a vote as "vote" only if I said a vote is expected.

Organization: [ORGANIZATION]
Meeting date and time, or "not set": [DATE AND TIME]
Place, or "not given": [PLACE]
Items I want on the agenda:
[LIST OF ITEMS]

Return:
1. Agenda title with the date and time I gave, or blanks
2. Call to order
3. Each item, in the order I listed, with a presenter if I named one
4. Items that need a vote, only if I said so
5. Adjourn
6. A short list of blanks the secretary still has to fill
```

**The tool must not invent:** motions, votes, dates, dollar figures, or agenda items you did not list.

**A person still checks:** the date, the place, who is presenting, and whether last meeting's minutes are actually ready to approve. An agenda that adds a vote nobody planned will confuse the board.

### Prompt: rough notes into draft minutes

```text
Turn these rough board notes into draft minutes for a small nonprofit or community group. A person will check every motion, vote, date, and dollar figure against the notebook before these minutes are sent or approved.

Rules:
- Use only the facts in my notes.
- Do not invent motions, votes, dates, dollar figures, attendance counts, or names.
- If a motion is missing the mover, the second, or the vote, write "not recorded" for that part. Do not guess.
- If a dollar figure is not in the notes, leave it blank. Do not round or "clean up" a number.
- Record decisions and action items. Do not write a speech. Do not add opinions.
- If the notes mention personnel, pay, a complaint, or legal advice, write "private matter discussed; details kept in the secretary's file" and do not expand it.
- Label the draft: "Draft minutes. Not approved."
- Do not give legal, tax, or accounting advice.

Organization: [ORGANIZATION]
Meeting date, or "not given": [DATE]
Rough notes (practice set, or my notes with private details already removed):
[PASTE NOTES]

Return:
1. The line "Draft minutes. Not approved."
2. Date, place, and attendance, using only what I typed
3. Each agenda item: what was reported, what was decided
4. Motions, with mover, second, and vote exactly as recorded, or "not recorded"
5. Action items: task, owner, due date, or "not assigned"
6. Items the secretary must check against the notebook before these minutes go out
```

**What good looks like on the Tellico Creek notes.** A usable draft says five present and two absent. It records the freezer motion with a not-to-exceed amount of $400 and a 5-0-0 vote, because those facts are in the notes. It lists the packing-day volunteer need as an action item with the owner "not assigned" if the notes did not name one. It leaves the April meeting time blank. It does not invent board member names, a street address, or a grant amount.

**What a bad draft looks like.** It names a chair who was not in the notes. It changes the vote to "unanimous" without the 5-0-0 count. It says the grocer will deliver bread every week. It fills in a grant request of $5,000. Throw that draft out.

**The tool must not invent:** motions, votes, dates, dollar figures, attendance, or names.

**A person still checks:** every motion, every vote count, every date, and every dollar figure against the notebook. The chair or the secretary confirms the draft before it is sent to the board. Minutes are not approved until the board says so.

### Prompt: action-item tracker

```text
Build a short action-item tracker from these board or staff notes. Write it so a volunteer secretary can update it after the next meeting.

Rules:
- Use only the tasks, owners, and dates in my notes.
- If an owner or a due date is missing, write "not assigned" or "no date." Do not guess.
- Do not invent tasks, dollar figures, or completion claims.
- Do not mark an item done unless my notes say it is done.
- Do not give legal, tax, or accounting advice.

Organization: [ORGANIZATION]
As-of date, or "not given": [DATE]
Notes:
[PASTE NOTES]

Return:
1. A table: Task | Owner | Due date | Status from the notes | What is missing
2. Items with no owner
3. Items with no due date
4. Questions for the chair or the executive director
```

**The tool must not invent:** owners, due dates, dollar figures, or a claim that work is finished.

**A person still checks:** that each open item is real, that the owner agreed to it, and that a dollar figure on the tracker matches the treasurer's sheet.

---

## 2. Grant narrative and Letter of Inquiry first drafts

**Who this is for:** the executive director, a board member, or a volunteer who writes the first grant pages after supper.

**Goal:** turn plain program facts and budget bullets into a first draft a person can edit. The tool does not write the ask, and it does not know your numbers.

**Hard rule for this section:** do not paste a funder's confidential packet, a client story with a name, or a budget spreadsheet with account numbers into a public tool. Type the program facts you are allowed to share. The request amount comes from the treasurer, not from the chat.

A Letter of Inquiry is a short first letter. A narrative is the longer program write-up. Both start from facts you typed.

### Prompt: Letter of Inquiry first draft

```text
Draft a short Letter of Inquiry for a small East Tennessee nonprofit or community group. Write it in plain language a local funder can follow. One page or less. No sales language.

Rules:
- Use only the facts I typed.
- Do not invent beneficiary counts, impact numbers, grant amounts, partner commitments, dates, or outcomes.
- If a number is not in my facts, write "[director to fill]" and list it under Open items.
- If I did not name a partner, do not add one. If I said a partner has not committed, say that, or leave the partner out.
- Do not say a gift is tax-deductible. Do not give tax, legal, or grant advice.
- Do not claim we have been funded by this funder before unless I wrote that.
- Label the draft: "First draft for review. Not sent."

Organization and place: [ORGANIZATION, COUNTY, STATE]
What we do, in my words: [PROGRAM FACTS]
Who we served, only counts I can document: [COUNTS OR "not counted"]
What we need: [NEED]
Request amount, or "not set": [AMOUNT OR "not set"]
Funder name, or "not named": [FUNDER]
Deadline, or "not given": [DATE]
Partner commitments, or "none in writing": [PARTNERS]

Return:
1. The line "First draft for review. Not sent."
2. A short letter: who we are, what we do, what we need, what we are asking, using only my facts
3. Blanks for any count, amount, date, or partner I did not give
4. Open items a person must fill before this letter is sent
```

**The tool must not invent:** beneficiary counts, impact numbers, grant amounts, partner commitments, or a claim that the work already succeeded at a scale you did not type.

**A person still checks:** every count against the sign-in sheet or the program log, every dollar against the treasurer's budget, and every partner name against a letter or an email that partner actually sent. A Letter of Inquiry that inflates last month's 46 households into "hundreds of families a year" is a false letter. Do not send it.

### Prompt: grant narrative first draft

```text
Draft a first-pass grant narrative from the program facts and budget bullets below. A person at my organization will edit it and check every number before it goes on a form.

Rules:
- Use only the facts and budget bullets I typed.
- Do not invent beneficiary counts, impact numbers, grant amounts, partner commitments, evaluation results, or staff titles.
- If a budget line has no dollar figure, leave the figure blank. Do not estimate.
- If I gave a one-month count, do not turn it into a yearly count.
- Separate: need | what we do | who we served, using only my counts | what this request would pay for | what we cannot yet document.
- Do not give tax, legal, or grant advice.
- Label the draft: "First draft for review. Not submitted."

Organization: [ORGANIZATION]
Funder questions, in my words, or "standard narrative": [QUESTIONS]
Program facts:
[PROGRAM FACTS]
Budget bullets:
[BUDGET BULLETS]
Counts I can document:
[COUNTS OR "not counted"]
Partners, or "none in writing": [PARTNERS]

Return:
1. The line "First draft for review. Not submitted."
2. Need
3. What we do
4. Who we served, with blanks where I did not give a count
5. What this request would pay for, with blanks where a budget line has no figure
6. What we cannot yet document
7. A checklist of numbers and partner names a person must verify
```

**What good looks like on the Tellico Creek grant facts.** The draft says the pantry is open Tuesday and Thursday. It uses 8 open days and 46 households for last month only. It says the board approved a used freezer up to $400. It leaves the request amount blank. It does not name the grocer, and it does not say the grocer promised weekly bread. It lists "yearly household count" and "request amount" as open items.

**The tool must not invent:** beneficiary counts, impact numbers, grant amounts, partner commitments, or evaluation results.

**A person still checks:** the funder's actual questions, the character or page limit, every count, every dollar, and every partner. The executive director or the board member who will sign the application reads the draft next to the source notes. Do not upload a client's story to make the narrative "more moving." A made-up family is worse than a plain count.

---

## 3. Volunteers: recruitment, shift reminders, and day-of checklists

**Who this is for:** the volunteer coordinator, or the board member who fills that job.

**Goal:** write a clear post, a short reminder, and a day-of list without inventing a time, a place, or a job the volunteers were not asked to do.

**Hard rule for this section:** do not paste the volunteer roster, phone numbers, emails, background-check results, or a minor's information into a public tool. Type the shift facts. Send the reminder yourself from the list you already keep.

### Prompt: volunteer recruitment post or email

```text
Write a short volunteer recruitment post and a short email for a small East Tennessee nonprofit or community group. Sound like a neighbor asking for help, not a marketing department.

Rules:
- Use only the facts I typed.
- Do not invent dates, times, places, volunteer counts, tasks, or names.
- If the place, the contact, or the time is missing, leave a blank and list it.
- Do not promise a meal, a gift, a tax receipt, or a background-check result I did not mention.
- Do not ask for Social Security numbers, bank details, or medical information.
- Keep the post under 80 words. Keep the email under 120 words.
- Do not give legal advice.

Organization: [ORGANIZATION]
What help is needed: [TASKS]
Date and time, or "not set": [DATE AND TIME]
Place, or "coordinator will send": [PLACE]
How many volunteers, or "not set": [COUNT]
Who to contact, or "coordinator": [CONTACT ROLE]
Anything volunteers should bring: [ITEMS OR "none listed"]

Return:
1. A short public post
2. A short email with a subject line
3. Blanks the coordinator still has to fill before posting
```

**The tool must not invent:** dates, times, places, volunteer counts, or a promise you did not make.

**A person still checks:** the date, the time, the place, and the contact. A public post does not include a volunteer's phone number unless that person agreed. If the work involves children or vulnerable adults, the coordinator follows the organization's own screening rules. Do not ask a chatbot whether a background check is required.

### Prompt: shift reminder

```text
Write a short shift reminder for volunteers who already signed up. Plain language. Under 80 words.

Rules:
- Use only the facts I typed.
- Do not invent the date, the time, the place, the tasks, or a volunteer's name.
- Do not include phone numbers or emails unless I typed them for the coordinator contact.
- If weather, parking, or a cancellation plan is not in my notes, leave it out.
- Do not give legal advice.

Event: [EVENT]
Date and time: [DATE AND TIME]
Place, or "same as last time; coordinator will confirm": [PLACE]
Tasks: [TASKS]
What to bring: [ITEMS OR "none listed"]
Coordinator contact, or "reply to this message": [CONTACT]

Return:
1. A text-message version
2. An email version with a subject line
3. Any fact I left blank
```

**The tool must not invent:** a start time, a street address, or a volunteer's name.

**A person still checks:** that the reminder goes only to people who signed up, and that the time matches the coordinator's calendar. Send it yourself. Do not paste the roster into the tool to "personalize" the notes.

### Prompt: day-of event checklist

```text
Make a day-of checklist for a volunteer event at a small pantry, civic club, or community group. Short lines a coordinator can print and carry.

Rules:
- Use only the tasks and facts I typed. You may add ordinary setup lines that do not invent a place, a time, or a person: unlock, sign-in sheet, name tags if we use them, water, trash bags, lock up.
- Do not invent volunteer names, headcounts, addresses, or dollar figures.
- Do not add medical, legal, or food-safety rules I did not ask for. If food is involved, add one line: "Follow the pantry's own food-handling rules. This list does not replace them."
- Group the lines as: Before volunteers arrive | During the shift | After the last box or the last guest | Coordinator checks before leaving
- Add blanks for the date, the shift time, and the coordinator initials.

Event facts:
[EVENT FACTS]

Return:
1. The checklist
2. Facts I did not give that the coordinator still has to fill by hand
```

**The tool must not invent:** volunteer names, a headcount, an address, or a food-safety rule.

**A person still checks:** the printed list against the actual room, the sign-in sheet, and the organization's own food-handling or safety rules. A checklist does not open the building and does not count the boxes.

---

## 4. Donor thank-you notes and quarterly community updates

**Who this is for:** the treasurer, the executive director, or the volunteer who writes the thank-you cards.

**Goal:** get a warm, plain thank-you and a short community update without getting a name, a gift amount, or a receipt line wrong.

**Hard rule for this section:** do not paste the donor list, a giving history, a bank deposit, or a card receipt into a public tool. Type one gift at a time, or use a role such as "a neighbor" if the donor asked not to be named. A person verifies the exact gift amount, the donor name, and the tax-receipt wording separately, from the treasurer's records. Do not ask the tool to write tax-receipt language.

### Prompt: donor thank-you note

```text
Draft a short donor thank-you note for a small East Tennessee nonprofit or community group. Sound like a person. Under 90 words. No fundraising pitch unless I asked for one.

Rules:
- Use only the donor name or listing I typed, the gift amount I typed, and the purpose I typed.
- Do not invent a gift amount, a donor name, a date, or a purpose.
- If the amount or the name is missing, leave a blank. Do not guess.
- Do not write tax-receipt wording. Leave a line: "[Treasurer adds receipt wording from the receipt file.]"
- Do not say the gift is tax-deductible.
- Do not give tax, legal, or fundraising advice.
- Label the draft: "Draft. Treasurer checks name, amount, and receipt wording before this is sent."

Donor listing, exactly as I want it to appear: [NAME OR "a neighbor" OR blank]
Gift amount, or blank: [AMOUNT]
Date received, or blank: [DATE]
What the gift will help with, or "general support": [PURPOSE]
Who is signing: [ROLE]

Return:
1. The draft label line
2. The note
3. A check list: name, amount, date, purpose, receipt wording
```

**The tool must not invent:** the donor name, the gift amount, the date, or any tax-receipt wording.

**A person still checks:** the exact gift amount against the deposit, the donor name against the donor's own request (named, or "a neighbor"), and the tax-receipt wording from the treasurer's receipt file. The treasurer or the person who signs receipts adds that wording by hand. A thank-you that gets the amount wrong is worse than a short thank-you.

### Prompt: quarterly community update

```text
Draft a one-page quarterly community update for a small nonprofit, pantry, civic club, or community group. Plain language. Short sections. No hype.

Rules:
- Use only the facts I typed.
- Do not invent beneficiary counts, impact numbers, dollar totals, donor names, volunteer names, grant awards, or partner commitments.
- If I gave a one-month count, do not turn it into a quarter or a year.
- Do not list named donors unless I typed those names and said they may be listed.
- Do not say gifts are tax-deductible. Do not write tax-receipt wording.
- Do not give tax, legal, or fundraising advice.
- Label the draft: "Draft for review. Not published."

Organization: [ORGANIZATION]
Quarter, or "not given": [QUARTER]
Facts I can share:
[FACTS]
Counts I can document:
[COUNTS OR "not counted"]
Dollar figures I am allowed to share, or "none": [FIGURES OR "none"]
Ask, if any: [ASK OR "none"]

Return:
1. The line "Draft for review. Not published."
2. What we did this quarter, using only my facts
3. Counts and dollar figures I typed, with blanks where I typed none
4. Thanks, without inventing names
5. The ask, only if I wrote one
6. A list of names, counts, and dollars a person must verify before this goes out
```

**What good looks like on the Tellico Creek update facts.** The draft says the pantry is open Tuesday and Thursday. It uses last month's 8 open days and 46 households only if those are the facts you typed, and it does not stretch them across the quarter. It can say the board approved a used freezer up to $400. It can ask for Saturday packing volunteers. It does not name donors. It does not say gifts are tax-deductible. It leaves a yearly total blank.

**The tool must not invent:** beneficiary counts, impact numbers, dollar totals, donor names, grant awards, or partner commitments.

**A person still checks:** every count, every dollar, every name, and any receipt or tax sentence. The treasurer checks the dollars. The executive director or the board chair reads the update before it is posted, printed, or mailed.

---

## Practice walkthrough

Run this once on the Tellico Creek notes before you use a real notebook.

1. Read the rules at the top. On a sticky note by the computer, write "no SSNs, no bank details, no client files, no background checks."
2. Run the draft-minutes prompt on the fictional board notes. Check the freezer motion, the $400 limit, the 5-0-0 vote, the March 10 date, and the $1,240 practice balance by hand. If the draft changed any of those, throw that part out.
3. Run the Letter of Inquiry prompt on the fictional grant facts. Confirm the draft left the request amount blank and did not invent a yearly household count or a grocer commitment.
4. Run the recruitment prompt on the fictional packing-day facts. Confirm the draft did not invent a street address or a volunteer's name.
5. Run the thank-you prompt on the fictional $75 gift listed as "a neighbor." Confirm the draft left the receipt wording for the treasurer.

If a prompt invented a fact on this sample, that is a bug in the prompt. Do not use that prompt on real notes until the draft stays inside the facts you typed.

---

## Before It Leaves the Office

Print this page. Complete it before minutes, a grant draft, a volunteer post, a thank-you, or a community update leaves the office. Initials belong to a person, not to the tool.

Organization: ________________________________

Document: ___________________________________

Checked by: _________________________________

Date: _______________________________________

- [ ] No donor Social Security number, bank or card detail, client or beneficiary case file, medical note, volunteer background check, or private board personnel or legal matter was pasted into a public or unapproved tool.
- [ ] Names, phone numbers, emails, addresses, and dollar amounts were stripped or left out, or the board has approved this tool for those facts. If the [field-notes redactor](../tools/field-notes-redactor/) was used, a person read the output.
- [ ] Motions, votes, dates, and attendance were checked against the notebook. They were not taken from the chat.
- [ ] Dollar figures were checked against the treasurer's sheet, the deposit, or the approved budget.
- [ ] Beneficiary or household counts were checked against the sign-in sheet or the program log. A one-month count was not stretched into a year.
- [ ] Grant amounts, partner names, and partner commitments were checked against a letter, an email, or a budget line a person can produce. Blanks stayed blank.
- [ ] Volunteer date, time, place, and tasks were checked by the coordinator. The roster was not pasted into the tool.
- [ ] Donor names and exact gift amounts were checked by the treasurer. Tax-receipt wording was copied from the receipt file, not from the draft.
- [ ] The person who will sign, send, post, or file this document has read it.

If any line is blank, the document is not ready.

Questions about in-person training go through [bootsai.org](https://bootsai.org).

## If you improve this playbook

Send a pull request with the tighter prompt or the checklist line your board would not follow. Use a fictional organization, as this file does. Do not include real nonprofit names, donor names, client details, gift amounts from a live list, volunteer records, or board personnel matters.

If a prompt in here invented a motion, a vote, a date, a dollar figure, a beneficiary count, a grant amount, or a partner commitment when you ran it on the sample, that is a bug in the prompt. Report it.
