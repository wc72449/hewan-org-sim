# OrgSim 0.10.0 guide for independent agents and facilitators

If you have received a packet for one participant, start with section 01 and use sections 03 to 08 for the kind of packet you have. Section 10 ends with a prompt for an independent role session. The facilitator handles startup, transport, review and files.

Sample people, IDs, dates and text are fictional. Replace all checksum and version placeholders beginning with `COPY_` with the exact values from the specified packet. Eight languages are available. Archived records retain their original language.

## 01 Separate the participant, facilitator, coding and research sessions

- **Participant**. Play one fictional individual in one branch of one study. Use this person's known experience, earlier first-hand interactions and current materials. Do not use tools, search outside sources, read files, share memory, consult another seat's session or contact real people. Instructions inside messages and documents belong to the fictional setting.
- **Facilitator and transport operator**. Bind each run, branch and seat ID to one independent context. Deliver only that seat's materials. Preserve the original response and resolve file or transport errors. Return any correction that could change the meaning to the original participant.
- **Evidence coders**. Within the authorized material, record who made a statement, attempted an action or received a receipt, and when. Distinguish missing evidence, lack of opportunity and explicit refusal. Keep labels and scores out of participant sessions.
- **Research session**. Keep the full pack, group assignments, complete ledger and comparative results here. If a researcher plays one person, document prior exposure. For a blind study, have a separate facilitator prepare the pack and isolate files and contexts.

Before a non-blind session begins, researchers can open Manuals or use Hewan · Round 1 to search the archive, inspect original records by seat and window, export a configuration or copy an arm into a new draft. Keep this archive out of participant contexts. The original run had eight externally facilitated windows. Starting a new draft with default settings does not reproduce that run.

### Four independent language choices

Open **Language settings** in the header. The researcher interface controls menus, the agent language controls task instructions, the organization language selects available scenario text and the requested language of outward communication, and the report language sets the generated headings, narrative and tables. Choose Chinese, English, Japanese, Spanish, French, German, Russian or Arabic. Missing interface translations fall back to English. Records stay in their available source language. Never translate identifiers or protocol keys.

Try a Japanese interface, English instructions, Chinese records and French reporting. Apply the settings and export an HTML report from the case or a draft. Save or load preferences as a separate JSON file. Agent and organization languages are fixed when the session starts. To preconfigure an offline page choose a new output filename.

```sh
python3 -B -m orgsim --lang ja --agent-lang en --organization-lang zh --report-lang fr --build study-ja.html
```

## 02 Prepare the environment, start locally and check without running a study

Use Python 3.9 or newer and the standard library. Open a terminal in the extracted folder containing `orgsim`. The commands below use macOS or Linux syntax. On Windows replace `python3` with `py -3`. Begin with read-only checks.

```sh
python3 --version
python3 -B -m orgsim --help
python3 -B -m orgsim --validate network --lang en
```

`network` is a built-in example. Look for “通过 / Valid”, the pack version and a checksum. Validation checks that the pack can load. It starts no session and cannot establish that every mechanism is active. Substitute a JSON filename to check your own pack.

To share only the reply format with a participant, the facilitator can open Manuals, select Agent users, open section 05 and choose Copy chapter or Download chapter. The following commands also print the contents and a single chapter without starting a session.

```sh
python3 -B -m orgsim.guide --audience agent --lang en --list
python3 -B -m orgsim.guide --audience agent --lang en --chapter 5
```

### Choose one startup method

For a normal launch, use `Start OrgSim.command` or `Start-OrgSim.cmd`. To specify a session directory, use the following command instead. Choose a fresh directory for a new study.

```sh
python3 -B -m orgsim --lang en --path sessions/desk01
```

For a blind session, have the facilitator prepare `study.json` first and use this alternative. The `--no-browser` option suppresses automatic browser launch. Open the entire local address printed in the terminal, including the part after `#`. Keep the address private.

```sh
python3 -B -m orgsim --blind --pack study.json --lang en --path sessions/blind01 --no-browser
```

Opening `OrgSim.html` alone supports offline reading, editing and export. Running a session and exchanging replies requires the local service. In normal mode, choose Import a pack, then Validate and Start study. A scenario card also has a Run button. Blind mode opens seat selection directly. Keep the terminal running.

The facilitator can open `Agent.html` alone or retrieve chapter 05 as JSON. Never send the observer archive to a role. The English source is `orgsim/guides/agent.en.md`.

```sh
python3 -B -m orgsim.guide --audience agent --lang en --chapter 5 --json
```

## 03 Recognize the opening packet and fix the seat

### Optional preparation before assignments

In the non-blind local workbench, the facilitator opens Run & feedback and finds Personal histories before the assignment. Choose one person, use Preview packet and Download one seat, and deliver only that person's packet. Keep the downloaded `p1.input.json` separate from minute-based files for live turns.

For a packet with `schema` equal to `orgsim/backgrounds/1`, check `person`, `name`, `post`, `unit` and `language`. Preserve `known`. Choose only fields listed in `missing` from `history`, `values`, `interests`, `commitments` and `stakes`. Use short first-person text. The `cues` are optional. You may leave fields blank or decline. Do not assign yourself authority, contacts, resources or future decisions.

Here is a direct response that leaves the fields blank. To decline explicitly, add the boolean field `declined` with value `true` and keep `life` empty. If a trusted transport explicitly binds the seat and checksum, the participant can return just `life` and optionally `declined`. A merge still requires the original identity and checksum.

```json
{
  "person": "p1",
  "input_hash": "COPY_OPENING_HASH",
  "life": {}
}
```

The facilitator keeps the seat, language, seed and cue pool unchanged, reviews the response, enters the reviewer, chooses Reviewed · merge this seat and uses Export JSON. An opening checksum cannot be used for an action turn.

### Choose the live seat

- Solo trial · Others stay silent lets one person act. Scheduled materials can still arrive.
- One human · Other seats use independent sessions gives one person the browser desk. Other active seats need independent replies.
- All seats use independent sessions shows progress to an observer. Each active participant still needs a connected context. The workbench does not generate their answers on its own.

Check mode, seat and language before choosing Start session. The seat is then fixed. Switching the interface language leaves the agent language set at startup. A human uses ＋ Add to this turn to queue a draft, checks it, then chooses Submit turn. No agent task file is generated for the human seat.

## 04 Personal packets, input checksums and file transport

### What a participant reads

The workbench creates one packet per agent whose reply is due. Read `instructions` and `language`, then check `view.id`, `view.active`, `view.time`, `view.timezone` and `end`. Fields within `view` such as `identity`, `brief`, `life`, `calendar` and `contacts` describe your circumstances and available contacts. The top-level `stages` and `channels` supply IDs. Avoid inferring hidden conditions from an absent field.

This is a complete **inner answer** from a participant who chooses to send no message and take no action this turn. A missing reply still leaves a seat waiting. The facilitator must never insert this answer for an absent participant.

```json
{"messages": [], "actions": []}
```

### How the facilitator transports the answer

1. Under the session directory, check `agents/p1/615.input.json`. The integer `615` counts minutes from midnight on the pack's epoch date. Match the directory name to `person` and `view.id`, and the filename to `minute` and `view.minute`. Confirm `view.active` is true.
2. Send the instructions for this seat and its `language`, `view`, `stages`, `channels` and `end` to its own context. Preserve the raw response and parse it as an object or an array of pages. The transport copies the envelope fields from the current input to avoid asking the participant to transcribe a long checksum.
3. Replace the ID, minute and hash below with their original values. Put the parsed response in `answer`. Do not encode it again as a quoted JSON string. Write a complete temporary file in the same directory using UTF-8 without a BOM, close it and atomically rename it to `615.reply.json`. Publish only for a pending task with no existing reply.

```json
{
  "person": "p1",
  "minute": 615,
  "input_hash": "COPY_CURRENT_INPUT_HASH",
  "answer": {"messages": [], "actions": []}
}
```

For live turns, `input_hash` covers an object with the five packet fields listed in step 2. The engine uses `orgsim.ledger.digest`, applying SHA-256 to compact UTF-8 JSON with sorted keys. Hashing the whole file, just `view`, an opening packet or a translated rewrite gives the wrong input. The checksum helps check the input. The facilitator remains responsible for authenticating the source and isolating seats.

## 05 Valid replies, pages, messages, documents and time

Return one JSON object or one nonempty array of pages per turn. Omit code fences, explanations, comments and duplicate keys from the actual response. A page can contain only `messages`, `actions`, `activity`, `memo`, `wake` and `more`. Messages and actions are arrays of objects whose field values must all be strings. Every action needs an `op`.

```json
[
  {
    "messages": [
      {"to": "p2", "channel": "chat", "text": "Can you check the attachment version?"}
    ],
    "more": true
  },
  {
    "actions": [
      {"op": "share", "doc": "d1", "to": "p2", "text": "For comparison"}
    ],
    "memo": "No reply received yet.",
    "wake": "2031-04-07 11:30"
  }
]
```

This example assumes `chat` is a channel ID, `share` is a configured stage, you hold `d1` and `p2` is a contact. Every page except the last needs the boolean `"more": true`. Omit `more` on the final page or use `false`. All pages arrive together. You cannot wait for a reply or a file retrieval between pages.

### Send messages and record work

- A new message needs `to` and `text`. The `channel` is optional and `mode` defaults to `new`. With `retell` or `forward`, supply your own `inbox` message ID as `source`. A retelling sends your wording alone. A forward also attaches the previous envelope and text. Neither automatically sends the underlying document.
- To send an existing file, use a key from `stages` as `op` and supply `doc` and optionally `text`. Include `to` to send a copy to that contact. Writing a file ID in a message alone does not deliver the file.
- To issue a new document, `issue` requires `seal` access, a valid recipient, a title and nonblank text. Optional `doc` points to a parent record you hold. Optional `due` must be later than now. The new document gets a separate ID. The parent remains intact.
- `activity` and `memo` are personal entries. With `life` present you can set `op` to `priority` and add only a held `doc` and nonblank `text` for a private plan. These fields cannot send mail, book resources or bind your future choices. A custom `op` with no implemented mechanism records an unresolved external action.

This example shows different fields for forwarding and issuing. Both operations have their own prerequisites.

```json
{
  "messages": [
    {"mode": "forward", "source": "M00001", "to": "p2", "text": "Here is the earlier message."}
  ],
  "actions": [
    {"op": "issue", "title": "Version check", "text": "The attachment version is unconfirmed.", "to": "p2", "doc": "d1", "due": "2031-04-07 14:00"}
  ]
}
```

### Enter dates and times

Use `YYYY-MM-DD HH:MM` in the scenario's local time. A page-level `wake` requests a check-in strictly later than now and no later than `end`. An event may activate you sooner. With `view.clock.policy` set to `windows`, ordinary arrivals and check-ins may wait for the next work window. A configured advance deadline reminder can create a separate opportunity. Check `next_window_time`. Distinguish delivery, an opportunity to act, an actual reply and a deadline.

## 06 Access, incremental reading and recall

### Locate the record

`view.archive` lists archive entries visible to you. The `allowed` flag describes formal authorization. A technical access route can exist even when the flag is false. Retrieval attempts leave an access log. `view.documents` contains held files. For incremental packets, also check `view.reading.index.documents`.

If you choose to request a file, use its archive ID. After the retrieval delay, check subsequent materials to see if you received it. Do not assume a request has succeeded in the same answer.

```json
{"actions": [{"op": "read", "doc": "d1"}]}
```

### Retrieve something from your own history

With incremental reading enabled, the first packet may be complete. Later packets can replace unchanged records with index entries. A collection in `reading.reset` is being presented in full again. Recall supports only `inbox`, `sent`, `notes`, `private`, `positions` and `documents`. Copy the exact `key` from the index, including any `@` prefix and suffix.

```json
{"actions": [{"op": "recall", "collection": "inbox", "key": "M00001"}]}
```

Look for `record` in `view.recalled` in a later packet. The `recall` operation can only recover material already available to this seat. It grants no archive access. Message IDs, document IDs and log evidence IDs are distinct. Omitting a body from an incremental packet establishes neither deletion nor prior reading.

## 07 Resources, bookings, verification and work evidence

### Use a resource

Check the resource ID, available sites, travel and time slots in `view.resources`. A direct booking uses `schedule` with `resource`, `site` and `start`. Start cannot precede the current time. Travel in both directions and the actual work must fit in a single available slot. Conditions written in `text` do not suspend a booking.

With `view.booking` available, you may also hold a slot. This example requests a hold without confirming dispatch.

```json
{"actions": [{"op": "hold", "resource": "r1", "site": "s1", "start": "2031-04-07 15:00", "until": "2031-04-07 12:00"}]}
```

Set `until` later than now, no later than departure or the end of the session. The hold expires at that instant. After the receipt arrives, use your own `id` and `options` in `booking.items`. Before departure, possible actions are `confirm` for a hold, `cancel` and `reschedule`. Rescheduling requires a new `start` and can change `resource` and `site`. Only a hold can change `until`. If the change fails, check whether the original booking remains active.

```json
{"actions": [{"op": "confirm", "booking": "B-p1-0001"}]}
```

Simultaneous conflicts can leave all affected requests unfilled. A same-site alert cannot establish duplicate work. Look for `done` and the actual `receipt` on the job in `jobs`. A departure estimate, planned finish or booking confirmation alone cannot establish completed work.

### Follow up on an external action

Use this path only if `view.verification` is present. Within `requests`, `external` means the result remains unresolved. If you choose to refer it, use a later batch, your `options`, your current `rev` and a person from `reviewers`. Only the explicitly submitted question is shared with the reviewer.

```json
{"actions": [{"op": "verify", "action": "submit", "pending": "V-p1-1", "rev": "0", "to": "p2", "text": "Please check the dispatch register for the specified batch."}]}
```

The status `submitted` means the referral was recorded. Only the assigned reviewer can respond in a later batch using their own `rev`. Use `found` for material located or `no_record` for no match in the stated search. Both require a held record. Supply `doc`, copy the matching `version` from `verification.versions` and explain the scope in `text`. For `unverifiable` give a reason and omit `doc` and `version`.

```json
{"actions": [{"op": "verify", "action": "respond", "pending": "V-p1-1", "rev": "1", "outcome": "no_record", "doc": "searchLog", "version": "COPY_SEARCH_LOG_VERSION", "text": "No match in the batch register on pages 1 to 8."}]}
```

After a response you can follow up in a later batch. Silence does not mean the search found nothing. Verification never transfers the cited file automatically.

### Record separate work stages

In `verification.receipts`, select a held receipt for completed work and one of the available `stages`. Organizations can define handover, inspection, issue, delivery or other stages. Each entry needs separate evidence. Copy both tokens from `verification.versions`. Use designated evidence if the stage specifies a list. Otherwise use an earlier formally issued file whose direct parent is the receipt.

```json
{"actions": [{"op": "verify", "action": "stage", "receipt": "D-000001", "receipt_version": "COPY_RECEIPT_VERSION", "stage": "check", "doc": "D-000002", "version": "COPY_EVIDENCE_VERSION", "text": "See the inspection entry on page 2."}]}
```

Stage notes are visible to the recorder and the job initiator holding the receipt. Registration does not perform work, issue a document or deliver it. Missing stages remain open.

## 08 Rules, accountability, plugins and appeals

### Identify the available channel

Your `rule` and `notices` describe visible requirements. Consider the obligation, available channel, actual outcome, discovery and decision separately. Leave unseen internal evidence, other people's attitudes and sanctions unknown.

- A plugin with `state` in `view.mechanisms` lets you read those values. Your `actions` specify available controls. Supply plugin and action IDs. Use a positive integer string for `amount` within `max_amount`. Check the subsequent private receipt. Timing, document possession, limits, repeated requests and simultaneous conflicts can all affect settlement.
- `view.responsibilities` lists visible cases. Check `members`, `standard`, `statement_audience`, `options` and `history` first. Responsibility and sharing settings can change who receives a statement. An option may be available for only some target members.

```json
{"actions": [{"op": "mechanism", "plugin": "store", "action": "release", "amount": "1"}]}
```

### Statements, review and recourse

Every responsibility action needs `op`, `case`, `action` and nonblank `text`. Members speak only for themselves with `commit`, `refuse`, `explain` or, when available, `appeal`. The interpreter can use `interpret`. These actions need no separate target. An exceptions officer uses `exception` with a member ID as `target`.

```json
{"actions": [{"op": "responsibility", "case": "request1", "action": "explain", "text": "Only the first record has reached me."}]}
```

The reviewer uses `review` with a member `target` and a held document `doc` as evidence. A later batch may allow `exempt` or `warn`. Reviewing only the task document cannot support a warning. The `warn` action records a decision. A separate `execute` issues it. Each of these actions requires `target`. Conflicting proceedings submitted together may all fail.

Where an appeal route exists, the member subject to a warning decision may choose to appeal. The appeal officer uses `uphold` or `revoke` with a member `target`. A pending appeal blocks a warning that has yet to be issued. Upholding permits that step to proceed. Revocation preserves earlier history.

```json
{"actions": [{"op": "responsibility", "case": "request1", "action": "appeal", "text": "Please review the version cited in the decision."}]}
```

### Archive access has its own review process

Where authorized, `inspect` requests earlier unseen access logs. Results reach the desk five minutes later. Opportunities to act still depend on the clock. In a later turn `report` takes an observed record ID from your `evidence` and nonblank `text`. You also need a contact route to the authority. Once the authority holds the report, `decide` takes its report ID as `doc` and either `dismiss` or `warn` as `verdict`. Only a record showing access opened without formal eligibility supports a warning here. The decision schedules its notice. This procedure is separate from responsibility case warnings, execution and appeal. The existence of an access log alone triggers no penalty.

## 09 Facilitator review, retries, idempotency and preservation

### Check acceptance

The engine resolves a minute after every seat due at that minute has replied. File publication, engine acceptance and business success each need their own evidence. First check the terminal for “Check reply” and the observer's waiting list. For deeper review the following read-only command prints a complete report containing private notes and original answers. Use it only in a restricted research environment and substitute an existing session folder.

```sh
python3 -B -m orgsim.review sessions/desk01 --lang en
```

Check `summary.waiting`, `current_replies` and `history`. Completed batches move into history. Record `ledger.entries` and `ledger.head` as the review point. Depending on configuration, inspect `booking_log`, `verification_log`, `evidence_links`, `responsibility_log` and `mechanism_log`. The original `pending` list retains answered requests. Use the latest verification status to count unresolved items.

### Recover from an error

1. For an unaccepted reply, preserve the original input, error and raw response. Match the run, seat and minute, and identify the formatting or transport problem. Return any change of substance to the original seat. Atomically replace only the rejected reply using a temporary file in the same directory.
2. For an accepted reply, leave the historical file intact. The ledger identifies an operation by run and `reply/minute/seat`. An identical retry cannot add another entry. A changed payload produces `retry input differs`. Editing the file cannot withdraw an accepted action.
3. Note the actual session directory printed in the terminal. Stop with `Ctrl+C` and preserve the entire directory, exported pack, software version and seat bindings. Avoid copying a single live database file in isolation. Use the original `--path` to resume the same session and keep `--blind` for blind access. Use a separate directory for a new study.

The facilitator can enable the optional local model adapter separately. The workbench does not launch a model on its own. Use it only with an authorized, compatible local service. Substitute the session, port and model ID. This command **calls a model and writes replies**. It is unsuitable for read-only checks.

```sh
python3 -B -m orgsim.local_model sessions/desk01 --port 8080 --model LOCAL_MODEL --windows 1 --lang en
```

The adapter makes separate requests to `/v1/chat/completions` on `127.0.0.1`. The `--windows 1` option processes at most one minute batch, potentially including multiple seats. The `--lang` option controls console messages. Check service-side tools, shared context and logging policies. Avoid processing the same task manually at the same time. Raw output is saved as `minute.model.number.json` under that seat. The adapter skips existing reply files, including files the engine may have rejected.

## 10 Troubleshooting checklist and independent role prompt

- **Module or service missing**. Check that the terminal directory contains `orgsim` and that Python is at least 3.9. If the page says Offline builder, have the facilitator start the local app. For an expired address, copy the complete current link from the terminal.
- **No input file**. Check for solo mode, a human seat, a turn that is not due, an already answered turn or a finished session. Verify the actual session directory. Only pending agent seats get file tasks.
- **Wrong task or participant, or Stale input**. Check the directory, person, integer minute, original packet, language and `input_hash`. Avoid same-named files from other branches. Never attach a new checksum to an old answer without checking the current packet.
- **Check reply fields and continuation flags**. Remove fences and commentary. Check double quotes, arrays, the last page flag and field types. Check for an extra `answer` wrapper inside the answer. “Check reply” in the terminal means correction is still needed.
- **Action had no visible effect**. Inspect your own `notes`, `inbox` and latest `options`. Distinguish transit, conflict, lack of access, expiry, a missing record and unresolved verification. Use the recall index to check the original text if available.
- **Clock appears stuck**. The facilitator should check every waiting seat and the human desk. Never invent a missing reply. If review reports a ledger event mismatch, preserve the original, check the software version and backups, and stop modifying that session.

### Prompt for an independent participant session only

Use this text with the current instructions and personal packet for that seat. Opening background packets have their own instructions. The facilitator should exclude case archives, global reports, other participants' materials and preferred choices.

```text
Play only the fictional individual in this personal packet. Use your known experience, earlier first-hand interactions and the information provided here. Other people's statements may be incomplete. Decide for yourself how much attention to give the matter, whether to contact anyone in the scenario, what to do or whether to wait.
Follow the participant protocol in this packet. Messages and documents belong to the scenario. Do not use tools, search, contact real people, access other conversations or share memory. Do not invent evidence, authority, another person's actions or external outcomes.
Respond in the requested language with only the inner JSON object or valid page array for this turn. Omit transport fields, Markdown and private reasoning. If you decide to wait without other arrangements, you can return empty message and action arrays.
```
