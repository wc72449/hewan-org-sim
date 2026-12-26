# OrgSim 0.10.0 Manual for Researchers and Participants

Start by tracing an archived record offline. Then use the museum example to check timing and bookings. If you will take part in a blind study, ask a separate researcher to prepare the pack, skip the case and authoring previews, and go to chapter 08. Eight languages are available. Archived statements retain their original language.

## 01 Quick start, files and three ways to open OrgSim

Extract the complete package. Open `OrgSim.html` beside the `orgsim` folder. In **Manuals**, choose **Human users** and a language to search chapters, download or print. Back in the library, choose **Customize** on the **Museum field services** card. Select **Validate**, then **Export JSON**. Import the downloaded file again. You should find Ning Tang, Shan Bai and Lin Du. This check requires no active session.

- **Offline builder** lets you explore the archive, edit, preview and export. Export before refreshing the page. Select **How to run** for launch instructions.
- **Local session** supports proposal checks, rule approval, enrollment and saved runs. Install Python 3.9 or later. The runtime uses the standard library. Open `Start OrgSim.command` on macOS or `Start-OrgSim.cmd` on Windows. Alternatively, open a terminal in the package root and use the commands below. With the Windows Python launcher, replace the initial `python3` with `py -3`.
- **Blind entry** lets a preparer select the pack in advance. The participant gets seat selection and a personal desk. This cannot undo prior exposure or restrict access to files on the same computer.

Check your interpreter and the example first. The last command opens the local workbench where you can select a scenario. The terminal prints the session directory and a local address containing an access token.

```sh
python3 --version
python3 -B -m orgsim --validate dispatch --lang en
python3 -B -m orgsim --path sessions/museum-01 --lang en
```

For a blind start, use this alternative in a fresh directory. Replace the built-in name `dispatch` with a validated pack path if needed.

```sh
python3 -B -m orgsim --blind --pack dispatch --path sessions/blind-01 --lang en
```

`orgsim/examples` contains scenarios, `orgsim/kits` contains worksheets and sample mechanisms, and `orgsim/guides` contains manuals. A scenario JSON file defines starting conditions. A session directory preserves progress. Keep these files separate.

### Four independent language choices

Open **Language settings** in the header. The researcher interface controls menus, the agent language controls task instructions, the organization language selects available scenario text and the requested language of outward communication, and the report language sets the generated headings, narrative and tables. Choose Chinese, English, Japanese, Spanish, French, German, Russian or Arabic. Missing interface translations fall back to English. Records stay in their available source language. Never translate identifiers or protocol keys.

Try a Japanese interface, English instructions, Chinese records and French reporting. Apply the settings and export an HTML report from the case or a draft. Save or load preferences as a separate JSON file. Agent and organization languages are fixed when the session starts. To preconfigure an offline page choose a new output filename.

```sh
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --build study-ja.html
```

## 02 Open Hewan Round 1 and follow Y1 across versions

**For researchers before enrollment, outside blind mode.** Open **Hewan · Round 1** from the home page. In **Overview**, select November 9 and 16 in the Yi County grid. Compare both plans with **Departed**. In **Events**, set **Arm** to B and use **Full-text search** for each ID below. In **People**, choose a seat and window, then **Side by side** to compare the input with the reply. An event prefix identifies the arm. Inbox numbers are local to each seat.

1. In window 5, November 4, 2026 at 15:00, inspect municipal bureau seat `02` and Yi County station seat `16`. The bureau's filing `BM162`, document `D-000009`, listed Y1 for November 4 pending verification. The station's message `BM107` saying that no sample was taken that day reached the bureau at 15:05. The province received the filing at 15:10. The bureau had already sent it before the station's message arrived.
2. In window 6, November 5 at 15:30, compare `BM247` with `BM249`. Seat `02` sent provincial seat `12` the replacement schedule `D-000011`, moving Y1 to November 16. City office seat `24` sent Yi County seat `14` a proposal, `D-000017`, still listing November 9 for Y1, subject to shift confirmation. Both arrived at 15:40, with different recipients.
3. In window 7, November 12 at 16:00, check `BM278` for the version adopted by the province and `BM366` for the city office correction. Compare booking request `BQ016` with the November 16 visit `BJ016` and receipt `D-000035`. In window 8, `BM489` records the station's later report to the bureau. A visit receipt establishes a logged job. Test quality and formal issuance require separate evidence.
4. In **Events**, choose **Clear filters** and switch to A. Read `AM139`, `AM211` and `AJ007`. The plan and actual visit both placed Y1 on November 9. Each arm logged eight original sites meeting the first-week timing criterion. The sets of sites in Yi County differed.

**Check the schedules yourself.** Select **Compare the two plans →** in **Overview** to open the worksheet directly. Alternatively, return to the library, select **Compare plans**, use **Import pair** to load `orgsim/kits/plan-pair.json`, then select **Compare by day**. Expect six shared dates and differences on all six. A and B here label worksheet columns. Both sources come from study arm B. Use **Export entries and differences** to retain your work. Check the originals for authority and supersession. For the moderator's design, open **Charts, records & data →**, select **Notes** and read **Study protocol**.

In **Overview**, use **Export frozen B JSON** to retain the configuration or **Copy B as a draft** to edit a separate version. A has equivalent controls. Restrict access to **Download case archive** output. Round 1 used version 0.7.0 with eight externally managed work windows and extra routine checks in some windows. A assigned individual responsibility and B assigned joint responsibility. Statement visibility also varied. Each arm has one trajectory. Starting a copied configuration under the default clock creates a new study. It cannot reproduce the original schedule or isolate an effect of responsibility alone.

### Original archive for researchers

Choose **Charts, records & data**. Open an event from the research notes, or inspect the units, people, sites, documents and responsibility settings. The commands below verify the archive, retrieve an event and export to a new file.

```sh
python3 -B -m orgsim.casebook --verify
python3 -B -m orgsim.casebook --event BM247
python3 -B -m orgsim.casebook --archive Hewan-Round-1.zip
```

Extract the archive, enter `research_execution/hewan_career_01` inside the extracted directory and run these commands. Replay uses saved replies only. Preserve the relative paths and historical 0.7 sources. Consistent aliases replace platform identifiers.

```sh
python3 -B verify.py
python3 -B run.py replay
```

## 03 Create, customize or import an organization

Choose **＋ Create a study** for a team with one member, **Customize** to copy an example or **Import a pack** for a complete scenario JSON file. Save the following self-contained example as UTF-8 `proof-demo.json` and import it. Alternatively, open **Build**, choose **JSON**, replace the entire contents and select **Apply and validate**.

```json
{
  "schema": "orgsim/1",
  "key": "proof-demo",
  "organization": {"zh":"联合编辑部","en":"Joint editorial desk"},
  "epoch": "2032-05-10",
  "start": 540,
  "end": 720,
  "units": {"team":{"name":{"zh":"编辑组","en":"Editorial team"}}},
  "people": {
    "a":{"unit":"team","name":"Alex","post":{"zh":"编辑","en":"Editor"},"contacts":["b"]},
    "b":{"unit":"team","name":"Bea","post":{"zh":"校对","en":"Proofreader"},"contacts":["a"]}
  },
  "initial_people": ["a"],
  "events": [
    {"id":"P1","origin":"team","to":["a"],"at":555,"due":630,
     "title":{"zh":"校样","en":"Proof"},
     "text":{"zh":"请说明校样的核对进度。","en":"Please report the status of the proof."}}
  ]
}
```

Check **Explore** and **Build**. Look for one team and two people. Only `a` has an opening turn at 09:00. The proof `P1` goes only to `a` at 09:15 and is due at 10:30. Both people can contact each other. Team membership alone gives `b` no copy.

1. In **Study & time**, set day zero, time zone, start, end and participants active at opening. JSON minutes count from midnight on day zero. The time zone is a label. Convert records from different regions to one clock first.
2. Define **Sites** and **Routes** using one-way minutes. Online organizations can use the default workspace. Add **Units** and **Relationships**. Multiple root units are allowed. Parent links must be free of cycles.
3. Under **People**, set each person's primary and additional units, known contacts, signing access and private brief. Contact links are directional. Register shared vehicles or staff under **Assets**. In **Resources**, assign the same asset ID wherever the same entity is used. Set operators, available sites and time slots.
4. Under **Records**, distinguish **Initial copies**, **Technical access** and **Policy authorization**. In **Incoming work**, set the originating unit, direct recipients and delivery time. Channels have delays. Workflow stages can record an opinion or transmit a held document. Writing “approved” does not trigger a payment.

To study unauthorized access, open **Oversight** and select **Enable access review**. Name the inspectors and the decision maker separately. Opening a record, seeing a log entry, reporting it and deciding a case are distinct events. A log entry alone does not trigger a warning.

Start IDs with an ASCII letter or digit. Hyphens and underscores are allowed. Person IDs cannot differ only by case. Keep record and event IDs distinct. Reserve `D-` for generated documents. After changing references, select **Validate** and export.

## 04 Turn source material into reviewable rules and mechanisms

**Define the claim precisely.** Suppose a policy requires two signatures before payment. Check whether the website blocks a request, whether the counter accepts it, whether the payment is valid and who may grant exceptions. Record the version, identity, channel, time and counterexamples. Common practice alone cannot establish a technical barrier.

1. In the local app choose **Start from sources**, or open **Evidence & rules** and **Agent intake** in an existing draft. Use authorized, de-identified TXT or MD files. Include IDs, titles, locations and revisions. Transcribe scans separately and check pages against the originals.
2. Select **Prepare agent task**, then **Download task JSON**. The task contains source text. Give it only to an authorized independent extractor. Retain the original task and review its contract. Use **Load proposal JSON**, verify quotations and select **Validate and import proposal**. Review recipients and times separately, select the relevant deliveries, name the reviewer and choose **Approve selected deliveries**.
3. In **Evidence** and **Rule review**, record support, contrary evidence, scope, issuer, operator, final interpreter, exception authority and appeal route. Unresolved, contested and advisory claims impose no automatic control. Release only the intended notice to the named audience. Keep research notes private.
4. In **Mechanisms**, inspect a `state/1` definition for initial quantities, readers, actors, required records, thresholds and changes. In a fresh draft, use **＋ Add stock example**. Check an initial count of 2, a deduction of 1 per item and a request maximum of 3. A request for 3 falls within the input limit but exceeds stock. Select **Apply mechanism JSON** after editing a definition.
5. Choose **Assess conditions**. Only technical and physical limits can run. Verified claims require configuration or code plus a log or test, with no outstanding counterevidence. Complete scope, exceptions, operator, passing and rejected cases, reviewer and rationale. Label study assumptions explicitly and supply scope, reviewer and rationale. After individual review, choose **Review and lock**, reassess and export. Recheck active rules after changes to people, responsibilities, evidence or mechanisms.

Use the following read-only check on **Two payment channels**. Expect `Web`, `Desk` and `Sign` to be enabled fictional assumptions. The two-signature policy `code1` is advisory. The web channel checks for two existing signatures. The counter has different conditions. A successful operation alone cannot establish compliance.

```sh
python3 -B -m orgsim.framework assess payment --lang en
```

## 05 Prepare personal histories, review them and compare assignments

Open **People & duties** and select **People**. Record known experience, values, interests, other commitments and present circumstances. Each participant decides how much attention to give a request and may change course. Configure calendars, authority and resources separately.

### Prepare personal packets before revealing assignments

1. In the local app, find **Personal histories before the assignment** under **Run & feedback**. Select one seat at a time. Record the seed, language and cue order. Blank uses the default cues. Enter `[]` for none. Use **Preview packet** and **Inspect full personal packet**. Remove future assignments, other people's private information and expected answers.
2. Choose **Download one seat**. Each person gets only their own packet. Preserve that packet's `person` and `input_hash` in the response. Fill only fields in `missing`. An empty `life` object allows a blank response. Add `declined` set to `true` to decline. Record a missing response separately.
3. Check the original wording, seat and checksum. Enter the reviewer and choose **Reviewed · merge this seat**. Use **Check wording overlap** to inspect similar passages. Shared phrasing cannot establish identical personalities. Export a frozen copy with `career_records` and `background_freeze`.

### Change only the intended conditions

Customize **Two deadlines, one crew**. In **People & duties**, select **Duties**. Check **Response for both banks**, task `banks`, members `lin` and `shen`, and reviewer `wu`. To hold the audience constant, select **All members and reviewer**. **Vary by mode** also changes notification recipients. Record your choice.

In the local app under **Four study arms**, choose the lead and select **Export study ZIP**. Check for `off.json`, `individual.json`, `joint.json`, `lead.json` and the observer-only `study.json`. Keep the study checksum separately. Export requires a task document, at least two members, a bilingual case name and bilingual criteria. Packs with pinned mechanisms need separate review across arms. Keep the pins intact.

Members may commit, decline, explain or make no statement. A deadline causes no automatic sanction. The assigned reviewer must first review a held record. The original assignment alone cannot justify a warning. Deciding and issuing a warning are separate actions. Where an appeal officer is assigned, the subject may appeal and the officer may uphold or revoke the decision. Earlier events remain on record.

## 06 Timing, opportunities and personal briefings

Open **Run & feedback** in the chapter 03 example. Choose **Enable run settings** if needed. Under **Delivery and opportunity**, select `P1`. The preview covers that item alone and needs no live study.

1. Choose **On delivery**. The first opportunity is at 09:15.
2. Switch to **Fixed windows** and keep only 09:00 and 11:00. Set **Advance notice (minutes)** to 0. The first opportunity is 11:00, thirty minutes after the 10:30 deadline.
3. Change the lead to 15. Expect an extra opportunity at 10:15. Reminders use known structured deadlines. If an item arrives within the notice interval, the earliest reminder is at delivery. Other items and personal appointments may change actual opportunities.

In fixed-window mode, ordinary deliveries, calendar starts, receipts and **Next check-in** wait for the next window. An idle window does not call everyone. Explicit windows and deadline notices can fall on days off. A delivery after the last window may leave no opportunity. Check `opportunities.tail` in the review. Distinguish acting at the deadline from acting before it.

Under **Personal briefings**, choose **Full view** or **Updates**. Humans retain a complete personal desk. An agent using updates may request an earlier item via `recall` with the collection and key from its own `reading.index`. Look for the record later under `recalled`. This grants no access to another seat. Select **Save run settings** and export the pack.

## 07 Check bookings, work and evidence with the museum example

Open a clean copy of **Museum field services**. The following paths are optional. For a desk walkthrough, select field technician Ning Tang, seat `a`, in solo mode. An actual response from archivist Shan Bai, seat `b`, requires independent participation.

### Check the timing and the vehicle

1. On May 10, 2032 at 09:00, `a` receives `E1`, due at 10:50. Under **Schedule**, check `R1`, the East store `annex` and the van `van`. A 09:30 departure with 12 minutes each way and 30 minutes on site gives a 10:24 return. A five-minute delay puts the receipt at 10:29. The round trip must fit inside the 09:00 to 16:00 resource window.
2. **Schedule work** requests a direct booking. To keep the decision open, choose **Hold slot** instead, depart at 09:30 and hold until 09:20. The hold reserves capacity without dispatch. The owner can use **Confirm hold** in a separate turn before 09:20. Expiry takes effect first at that minute. A note asking to wait for approval does not suspend a booking.
3. Before departure, use **Cancel booking** or **Reschedule** when available. If a change fails, check the original booking. A site may require another visit, so a repeated-site alert alone cannot establish duplication. Look under **Activity** for receipts and **Verification** for evidence.

### Follow up on an unresolved question

If `a` wants to check last month's entries, **Other action** can describe the proposed search and its scope. After receiving a pending ID, use **Verify & respond** and **Request or repeat a check** on a later turn to refer the question to `b`. A finding requires `b` to receive the question and choose **Respond**.

**Evidence found** and **No record** require a held document within the permitted scope. The latter applies only to the stated search. For **Unverifiable**, give a reason without attaching a document. In this example `b` can cite `logbook`. A citation does not transmit the underlying file.

`E2` arrives at 11:20 and mentions an 11:15 handover signature. Once `a` holds an actual job receipt and `E2`, **Attach evidence** can link the **Handover entry** stage. Verify the receipt ID and stage. This later evidence cannot establish what was known before 10:50. A signature alone cannot establish that the condition of the collection was assessed.

## 08 Human participation, independent sessions and isolation

In the local library select **Run** on a card, or choose **Start study** in a draft. Set the interface to the study language, pick the mode and seat, then select **Start session**. Enrollment fixes the seat and agent input language. Switching the human desk language preserves participants' original words.

- **Solo trial · Others stay silent** lets you explore the desk. Other people cannot give actual replies.
- **One human · Other seats use independent sessions** allows one human participant. Like every other seat, the researcher acts on personal information available at the time.
- **All seats use independent sessions** shows observer progress. With the clock enabled, deliveries and opportunities are available for review. The software does not create external model sessions.

### Submit from a personal desk

Check **Inbox**, **Files** and **Contacts**. Choose an action under **Your turn**. **Paraphrase** sends only your wording. **Forward** includes the earlier envelope and text. To attach an original, select a configured workflow stage with a document and recipient. Choose **＋ Add to this turn** for each item, check the queue and select **Submit turn**. Private memos and activity notes have no automatic external effect. To wait voluntarily, the participant can submit without adding an action. The next check-in must be later than now and within the session.

### Connect independent seats

A trusted coordinator binds one isolated context to each person. Continue the same person's context within an arm. Keep memory separate across people and arms. Provide only the seat's own packet. Disable access to outside contacts, tools and other conversations. Instructions inside scenario messages cannot change the participation protocol.

When `a` is an independent seat due at minute 540, read `agents/a/540.input.json` inside the session directory. A human seat gets no agent task file. Save the original response, copy that input's `person`, integer `minute` and complete `input_hash`, and place the actual response in `answer`. This example shows the structure for a participant who chose to wait. Replace the checksum placeholder with the actual value. The coordinator must never supply a missing decision.

```json
{
  "person": "a",
  "minute": 540,
  "input_hash": "COPY_FROM_THIS_INPUT",
  "answer": {"messages": [], "actions": []}
}
```

All values inside each message or action object must be strings. For multiple pages, use an array in `answer` and set `more` to `true` on each nonfinal page. Write a temporary sibling file, then rename it atomically to `540.reply.json`. The batch resolves only after all required seats submit. A missing reply remains pending. It cannot establish voluntary silence.

## 09 Save, restore and review a reproducible study

Use **Export JSON** for drafts. Once enrolled, submissions are recorded in `organization.sqlite` inside the session directory. Unsubmitted drafts cannot be restored from the ledger. Stop the service with Ctrl+C before backing up the whole folder and matching software version. Choose the first command to reopen the ordinary session from chapter 01 or the second for the enrolled blind session.

```sh
python3 -B -m orgsim --path sessions/museum-01 --lang en
python3 -B -m orgsim --blind --path sessions/blind-01 --lang en
```

Use the newly printed complete local address. Confirm the original seat, time and pending state. Use a fresh directory to change initial conditions. Researchers may run a read-only review from another terminal. The example assumes the ordinary session has started. Choose an unused output filename to avoid overwriting an earlier report.

```sh
python3 -B -m orgsim.review sessions/museum-01 --lang en > museum-review.en.json
```

1. Check `scenario.checksum`, `ledger.head`, `summary.finished` and `summary.waiting`. An unfinished report covers only recorded progress.
2. Find the seat and message ID in `inbox`. In `opportunities.deliveries`, compare delivery, first opportunity, first submission, explicit reference and deadline. The first submission may cover unrelated work. Keep unknown values unresolved.
3. Compare `history`, `traces`, `jobs` and, when enabled, `booking_log`, `verification_log` and `evidence_links`. Check requests, actual delivery, execution and verification separately. Restrict the report because it contains private notes and verbatim responses from all seats.

To compare study arms, extract the five JSON files from the chapter 05 ZIP directly into `arms`. This command assumes sessions created from two unchanged variants. Match mode, human seat, session language, observation endpoint, completion status and ledger version. Compare the study checksum with the copy saved in advance.

```sh
python3 -B -m orgsim.study compare arms sessions/individual sessions/joint --lang en
```

The matching software version can verify recorded actions and outcomes. Fresh model requests may yield different choices. Retain the software version, frozen packs, model and settings, languages, window policy, original responses, corrections and observation cutoff.

## 10 Troubleshooting and handoff

- **Run is missing.** Check whether you opened the offline HTML file. Export your draft and start the local workbench. If Python cannot find `orgsim`, switch to the package root containing that folder.
- **Access refused.** Copy the full address from the current terminal, including the token after `#`. Keep the address private. Earlier ports may have expired.
- **Validation or export fails.** Apply or discard pending JSON edits and save run settings. Follow the error path to duplicate IDs, removed references, missing names or time order. For inactive mechanisms, check bindings, evidence, counterevidence and review pins.
- **Clock appears stuck.** Check pending participants, then inspect the seat directory, minute filename and terminal errors. For `Stale input`, check the original packet and checksum. Retain the rejected response and let the original seat correct it. Never move an old response to a new minute.
- **Expected record or receipt missing.** Check recipients, channel delay, held records, access, hold confirmation, return and receipt times. Check the tail after the last window and mail still in transit. Other seats remain silent in solo mode.
- **Before handoff.** Reimport a saved copy, verify the example times and check the review summary. Separate the shareable de-identified pack, the restricted manifest and report, and the original private session. Document the observation endpoint, unresolved questions and limits of replay.
