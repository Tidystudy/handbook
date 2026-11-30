# Expected issues

This page lists problems that users will probably run into, each with a proposed way to handle it. The handling is a proposal unless the row cites an accepted decision. [Decisions](../adr/README.md) shows which records are accepted and which are proposed.

"Who meets it" names the assumed personas from [Personas and use cases](personas-and-use-cases.md).

"Automatic" says what the proposed handling would do, with one of four values:

- yes: Tidystudy handles the issue without asking the user.
- detects: Tidystudy notices the issue and tells the user what to do.
- needs the user: Tidystudy cannot detect or decide it.
- open: whether Tidystudy can handle it depends on an undecided question.

When the "Open question" column names a proposed decision, the handling in that row assumes it and stays a proposal until that decision is accepted.

## First contact and installation

| ID | Issue | Who meets it | Proposed handling | Automatic | Open question |
|---|---|---|---|---|---|
| I-26 | The user works in SPSS and has never written R beyond a course. The README loses them at "install the package". | Master's student | The README says plainly that R is needed and shows the four lines to copy into RStudio: install, `import()` a .sav file, `compare()`, open the sheet. | needs the user | |
| I-27 | The university Windows machine has no admin rights, no Rtools and no system tools. Installation fails on a compiled dependency. | Doctoral researcher, Master's student | Install from CRAN as a binary into the user's own library, with no compiled code and no system tools. The R package has no compiled code of its own ([ADR-0049](../adr/0049-two-implementations-one-specification.md)). Whether timestamps need a compiled dependency or system tools is open. | open | [ADR-0047](../adr/0047-rfc-3161-timestamps-without-system-tools.md) |
| I-28 | The first call runs in the wrong working directory, for example the home folder, because the user does not use RStudio projects. The raw store lands there. | Master's student | The first call prints the full path of the new project folder. If the working directory is the home folder, it stops and asks for a `path` argument instead of prompting. | detects | |

## Files that change their form

Hashes are computed over the values in the raw store, not over the user's files, so opening and saving a file in Excel changes no hash. The problems come from values that change their form before or after Tidystudy sees them.

| ID | Issue | Who meets it | Proposed handling | Automatic | Open question |
|---|---|---|---|---|---|
| I-01 | A file was opened and saved in Excel before `import()`. Dates, leading zeros, decimal commas or the encoding changed, so the "raw" data are no longer raw. | Master's student | `import()` says once that the file should be imported as the survey tool exported it, and logs the hash of the imported file. If the same export is imported again in a different form, compare by value and report "form only". | needs the user | |
| I-02 | The analysis file went through Excel or SPSS. Values differ in form: 19 and 19.0, a code and its label, date formats. | Master's student, Doctoral researcher | Use the codebook to bring both sides into one form per type before comparing. Report "form only" separately, never as a change. | yes, if a codebook exists | [ADR-0039](../adr/0039-differences-that-count-as-form-only.md) |
| I-03 | `corrections.csv` was edited in a German Excel. The separator is now a semicolon, the encoding changed, and a minus sign is not ASCII. | Master's student, Doctoral researcher | Detect separator and encoding when reading, accept both minus signs, and write the file back in one fixed form. | yes | |
| I-04 | Someone edited a file in `raw/` by hand. | Doctoral researcher | The next call names the values that no longer match their hash, by case and variable, and says to restore from a backup. Option: set the files to read-only. | detects | |
| I-29 | Very long free text answers: Excel cuts a cell at 32,767 characters, and line breaks split rows in a CSV export. | Doctoral researcher | The raw store keeps the text as delivered. The comparison shows only the first characters and names the likely cause, for example "cut at the Excel cell limit". | detects | |

The experiment on form changes supports I-02: 300 of 300 second fetches with changes of form only were reported as equal, and 300 of 300 with one real change were found. See [Evidence](../evidence.md).

## Keys and structure

| ID | Issue | Who meets it | Proposed handling | Automatic | Open question |
|---|---|---|---|---|---|
| I-05 | The case number was removed during cleaning. | Master's student, Doctoral researcher | `compare()` says which column it needs to match rows, lets the user name another key, and lists rows that cannot be matched. | detects | |
| I-06 | The analysis file is reshaped (wide to long), or variables were renamed. | Doctoral researcher | For now, require one row per case and the original names, and say so in plain words when the file does not fit. Later: a mapping. | open | [ADR-0037](../adr/0037-comparison-of-reshaped-and-renamed-variables.md) |
| I-07 | A variable was recoded in place, for example a reversed item. | Doctoral researcher, Master's student | The comparison groups the differences by variable, so that one rule in `corrections.csv` covers them. The advice is to recode into a new variable, so that nothing differs. | needs the user | [ADR-0038](../adr/0038-rules-in-the-corrections-list.md) |
| I-08 | Missing codes were turned into NA across 200 variables. | Doctoral researcher, Master's student | A rule that covers many variables. | open | [ADR-0038](../adr/0038-rules-in-the-corrections-list.md) |
| I-09 | A participant has several cases, or the study has several sources. | Doctoral researcher | Withdraw all cases of the person. A participant key is open. | open | [ADR-0035](../adr/0035-participant-with-several-cases.md), [ADR-0036](../adr/0036-linking-several-sources.md) |
| I-30 | Duplicate case numbers: two exports with IDs that both start at 1, or one participant who submitted twice. | Doctoral researcher, Master's student | `import()` names the duplicate case numbers and stops before it writes anything. The user names a source or another key. | detects | [ADR-0035](../adr/0035-participant-with-several-cases.md) |
| I-31 | The same file is imported twice, or a new export repeats all earlier responses. | Master's student | `import()` adds only new cases and changed values, and says "nothing new" when there is nothing. | yes | |

## Fetching

| ID | Issue | Who meets it | Proposed handling | Automatic | Open question |
|---|---|---|---|---|---|
| I-10 | RemoteControl is disabled on the LimeSurvey server. | Doctoral researcher, LimeSurvey administrator | `fetch()` says that the interface is off, gives a short text to forward to the administrator, and points to `import()`. | detects | |
| I-11 | Running responses appear as changed answers at the next fetch. | Doctoral researcher | Fetch only completed responses by default. | yes | |
| I-12 | The questionnaire changed and changed back between two fetches. | Doctoral researcher | Not detected. Documented limit: "first seen" is the time of a fetch. | needs the user | |
| I-13 | The script runs without a person, for example in Quarto. | Doctoral researcher | Never prompt. Mark changes as needing a reason and list them at the next interactive call. | yes | [ADR-0041](../adr/0041-behaviour-in-scripts-without-a-person.md) |
| I-14 | No network, or a timestamp service is down. | Doctoral researcher | Fetch works offline. Request the timestamp later and log that it came later. If timestamps stay missing for days, for example behind a university firewall, say so once and name the addresses that IT must allow. | yes | [ADR-0048](../adr/0048-timestamp-services-and-renewal.md) |
| I-32 | The user does not know where to put the survey password, writes it into the script and shares the script. | Doctoral researcher | The first interactive `fetch()` asks once and stores the access details in the system's credential store, outside the project. In a script without a person, a missing password gives an error that names the one call to run. | yes, after one setup in the console | [ADR-0050](../adr/0050-fetch-with-university-logins-in-limesurvey.md) |
| I-33 | A variable is renamed in the survey tool during collection. All old answers seem to disappear and a new variable appears. | Doctoral researcher | `fetch()` reports a questionnaire change: one variable gone, one new, same question text. It keeps both and suggests linking them. | detects | |
| I-34 | The survey is copied for a second wave, or the administrator restores it with a new ID. Case numbers start again at 1. | Doctoral researcher, LimeSurvey administrator | `fetch()` notices that the questionnaire matches a known source and says how to record the new ID, as a new source or as the same one. | detects | |
| I-35 | R, a dependency or Tidystudy is updated between two fetches. Values are read differently and look changed. | Doctoral researcher | Hashes use one fixed encoding of the value as delivered, independent of the R version. The log notes the package version, and a newer version reads older records. | yes | [ADR-0029](../adr/0029-encoding-and-domain-separation.md) |
| I-36 | Time zones and daylight saving: the survey server, the laptop and a reviewer are in different time zones. | Doctoral researcher, Journal reviewer | The log stores times with their offset. Messages and the sheet show local time. Date values from the survey stay as delivered. | yes | |

## Deletion

| ID | Issue | Who meets it | Proposed handling | Automatic | Open question |
|---|---|---|---|---|---|
| I-15 | Copies of a withdrawn participant remain in backups, shared parts, `corrections.csv` and the sheet. | Doctoral researcher, Research data office | `withdraw()` lists the files it knows that contain the case, including parts it wrote. The documentation names the rest: survey tool, backups, hand-made files. | detects, for known files | |
| I-16 | A part was published in a repository. | Doctoral researcher | Publish only if the consent covers it. Before `share()` writes a part meant for publication, it says that a published file can hardly be removed. | needs the user | |
| I-37 | Test responses from before the launch are in the raw store, or someone deleted them in the survey tool and they are missing at the next fetch. | Doctoral researcher, Master's student | `fetch()` reports cases that are no longer in the survey and keeps them. The user marks test cases with a reason, and the sheet lists them as test responses, not as withdrawals. | detects | |

## Working in a group

| ID | Issue | Who meets it | Proposed handling | Automatic | Open question |
|---|---|---|---|---|---|
| I-17 | Two people fetch at the same time on a group drive, or a sync tool creates a conflict copy of `log.jsonl`. | Doctoral researcher, Supervisor or group lead | Not chosen yet. Options: a lock file, or merging entries by their hashes. | open | [ADR-0043](../adr/0043-simultaneous-fetches-on-a-group-drive.md) |
| I-18 | The hidden folder `.tidystudy/` is lost when a project is copied. | Supervisor or group lead, Master's student | Check on every call that the folder is complete, and say in plain words what is missing. Consider a visible name. | detects | [ADR-0044](../adr/0044-hidden-or-visible-project-folder.md) |
| I-19 | The tool reads as control: "not explained", checks by supervisors. | Doctoral researcher, Master's student, Supervisor or group lead | Write "needs a reason" instead of "not explained". The sheet belongs to the researcher. Decide whether the log names people. | open | [ADR-0042](../adr/0042-person-names-in-log-entries.md) |
| I-38 | A co-author who does not use R cleans the data in SPSS and sends back a .sav file. | Doctoral researcher, Master's student | `compare()` reads the .sav file directly. The co-author writes reasons into `corrections.csv` in Excel. | yes | |
| I-39 | The project lives on a network drive or in a synced folder (OneDrive, Nextcloud). Files are online-only stubs, half-synced, or locked during a write. | Doctoral researcher, Supervisor or group lead | Write each file in one step (temporary file, then rename). On every call, check that all files are present and complete, and name a conflict copy if one appears. | detects | [ADR-0043](../adr/0043-simultaneous-fetches-on-a-group-drive.md) |
| I-40 | A supervisor asks for the sheet while some differences still need a reason. | Doctoral researcher, Supervisor or group lead | The sheet can be made at any time. While reasons are missing, it is marked as a draft and lists them as "to do before submission". | yes | |

## Handover and long-term use

| ID | Issue | Who meets it | Proposed handling | Automatic | Open question |
|---|---|---|---|---|---|
| I-41 | The only copy of the project folder is lost: the laptop dies, or the university deletes a leaving student's OneDrive. Fetching again creates new random values, so the new hashes do not match the old record. | Doctoral researcher, Supervisor or group lead | The README says to keep the project folder where the university backs it up. After a restore from an older backup, the check names the fetches that are missing. A new fetch after a loss is logged as a new start. | needs the user | |
| I-42 | The project folder is moved, renamed or opened from another drive letter. | Supervisor or group lead, Doctoral researcher | Store only paths relative to the project folder, so that the project works after a move. | yes | |
| I-43 | At a handover, the new person has the folder but not the access details for the survey, and does not know where to start. | Supervisor or group lead | `fetch()` says that access details are kept per computer and how to add one's own. A short summary from the log shows sources, fetches, withdrawals and open reasons. | detects | [ADR-0042](../adr/0042-person-names-in-log-entries.md) |

## Review

The verifier in these rows is planned ([ADR-0005](../adr/0005-separate-python-verifier.md)). It does not exist yet.

| ID | Issue | Who meets it | Proposed handling | Automatic | Open question |
|---|---|---|---|---|---|
| I-20 | A reviewer does not want to install an R package written by the authors. | Journal reviewer | The Python verifier runs on its own, without R. | yes | |
| I-21 | A reviewer does not know what the part contains. | Journal reviewer | Every part carries a short text: raw values, what the check shows and what it does not show. | yes | [ADR-0045](../adr/0045-what-a-reviewer-receives.md) |
| I-44 | The reviewer has a locked-down machine without Python, and 20 minutes. | Journal reviewer | Offer the verifier in a form that needs no installation and no admin rights. Each part says in one line how to run it. | open | |
| I-45 | The reviewer worries that running the verifier reveals who they are. | Journal reviewer | The verifier works offline and sends nothing. Its first output line says so. | yes | |

## Building the package

| ID | Issue | Who meets it | Proposed handling | Automatic | Open question |
|---|---|---|---|---|---|
| I-22 | Function names collide with popular packages. | Doctoral researcher | Choose names before the first release, so that loading Tidystudy hides no function in the user's script. | open | [ADR-0040](../adr/0040-function-names.md) |
| I-23 | CRAN rules: no writing outside temporary folders in examples, no network in tests, prompts only in interactive sessions. | Master's student, Doctoral researcher | Test against a fake LimeSurvey server. Run examples in a temporary folder. | yes | |
| I-24 | RFC 3161 timestamps without system tools. | Doctoral researcher | Request and check timestamps in R, without system tools or admin rights. | open | [ADR-0047](../adr/0047-rfc-3161-timestamps-without-system-tools.md) |
| I-25 | Large studies: one row per value gets big. | Doctoral researcher | Measure early, so that a fetch of a large study stays fast and the raw store fits on a laptop. | open | [ADR-0033](../adr/0033-raw-store-file-type.md) |

## What the user sees

These proposed rules apply to every message and report:

1. Write "needs a reason" instead of "not explained": a difference is a to-do before submission, not a fault.
2. Start every report with the benefit (what is new, what changed), then the open points.
3. Each message says what happened, what it means for the record, and the one call to run next.
4. Name cases, variables and files as the user knows them; show hashes only when the user asks.
5. Never ask a question in a script that runs without a person; collect open points and show them at the next interactive call.

## Questions these issues raise

Several issues need a decision that no record covers yet. [Open points](../adr/open-points.md) lists them.
