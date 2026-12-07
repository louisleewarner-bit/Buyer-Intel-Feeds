# Hub wave 3 build notes (G2: bid plan, calendar file, dated reminders)

Local only. Nothing published, no database read or written, no scheduled task or git change, ArtifactData not used.
Made-up data only (Northshire Council, Example Build Ltd, Sample Roofing Ltd).

## Files (SP/w3)
- `hub/base.html`: live hub v33, untouched (209,214 bytes).
- `hub/index.html`: built page, 248,478 bytes (+39 KB). Rebuild: `python3 -I hub/patch.py` (byte-identical on rebuild).
- `hub/patch.py`: 11 anchored replacements, each asserted to occur once before anything is written. Reads `add.js`, `add.css`.
- `digest.py`: digest_base.py plus optional `--plans DIR`.
- Tests in `t/`: `lib.js` (stand-in db, downloads, user), `seed.js`, `t_plan.js` (Playwright), `test_digest.py`, `chk.py`, `explore.js`.

## Stored shapes (new documents only; no existing field renamed, removed or written)
- `plans/<run id, made safe>`:
  `{runId, v: 1, createdAt, updatedAt, basis: {deadline (ISO the plan was worked from), madeOn (YYYY-MM-DD)}, removed: [template keys deleted by hand],
    tasks: [{id, key, kind: "template"|"fixed"|"custom", title, due: "YYYY-MM-DD" (UK date), owner, done, doneAt, note, edited, tight}]}`
  Task order in the array is the display order. Task `id` is stable (`tpl-<key>`, `kd-<kind>-<label>`, `c<time>`), and is the calendar UID.
- `plansettings/template`: `{v: 1, tasks: [{key, title, offset (working days before the deadline, 0 to 120), anchor: ""|"clar"|"dec"}], updatedAt, reset}`.
  Absent means the built-in default (12 tasks, offsets 20 to 1).

## Behaviour
- Plan section on each run's detail (live runs can make a plan; a closed, submitted, stopped or failed run keeps an existing plan visible but offers no Make a plan or Re-plan).
- Working days skip weekends and England and Wales bank holidays (computed: New Year, Good Friday, Easter Monday, early May,
  spring, summer, Christmas and Boxing Day with substitutes, plus the 2020/2022/2023 one-offs). The hub had no holiday logic.
- Squeeze: if fewer working days remain than the largest offset, offsets are scaled so the earliest task lands on today and
  Upload and submit stays a working day before the deadline. A task whose unsqueezed date would be before today is marked Tight.
  Anchors: clarification questions no later than one working day before a known clarification deadline; go or no-go no later
  than a known decision date. Key dates (matrix keyDates, Fish3r clarification and decision dates) that are still ahead become
  fixed tasks.
- Re-plan from the deadline: template and fixed tasks move; done, hand-edited and custom tasks stay; deleted template tasks are not
  brought back; "What moved" lists each change. A banner shows when the run's deadline differs from the plan's basis.
- Row chips "N tasks overdue" / "N tasks due today"; Next 14 days summary adds "Plan tasks: N overdue, N due today" and lists those
  tasks first. A drafted run's Next line follows the first open task (other states keep their own Next line).
- Calendar: per bid and for all live bids, via `downloads.save` (text/calendar). CRLF, 75-octet folding (UTF-8 safe), escaping of
  `\ ; ,` and newlines, stable UIDs `<run>-<task>@3suite-hub`, DTSTAMP, SEQUENCE from the plan's updatedAt. Tasks are all-day
  (DTSTART;VALUE=DATE, DTEND next day) with two DISPLAY alarms (9am the working day before, 9am on the day). The deadline is a timed
  UTC event when it has a time, all-day when it is midnight. Done tasks stay in the file as "Done: ..." without alarms.
- View only: `claude.use("user").can("data.write")` false hides every write control (calendar download stays). When the platform
  does not say (null), the first refused write switches the page to view-only and nothing is kept.

## digest.py
- New optional `--plans DIR` (the hub `plans` collection out_dir). For live, unsubmitted, not-stopped runs: head gains
  "N plan tasks overdue" / "N plan task due today"; one line per bid after the bids-due-this-week lines and before Not started:
  `Plan tasks, <bid> (<client>): 2 overdue (A, B); 1 due today (C); 1 tomorrow (D)`. Existing 10-line cap applies.
- With no plans (no flag, empty or missing folder, or nothing due) the output is byte-identical to digest_base.py (tested).
- To take effect the morning scheduled task must also list the hub `plans` collection with out_dir and pass `--plans`. Not changed here.
