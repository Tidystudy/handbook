# Principles and constraints

## Constraints

Tidystudy runs no hosted service: there is no server and no account. It is open source and builds on open-source tools first; other tools can be connected later. The tool must not feel like surveillance, and the benefit for researchers comes first. Study data are often personal, so publishing them needs care.

The project must not become as broad as the Open Science Framework (OSF). It builds one small component that helps on its own, and extends from there.

## UX principles

1. **Benefit at the first fetch.** A researcher gets something useful right away: what is new and what changed. The record is a side effect.
2. **No extra step.** The aim is no extra step: recording runs inside calls the researcher makes anyway, and the only work Tidystudy adds is giving reasons for differences. The interviews and trials will show how much work remains.
3. **The workflow stays.** Researchers clean and analyse in R, SPSS or Excel as they do today, and Tidystudy does not prescribe how.
4. **No tracking of people.** The record holds the state of the data at each fetch, and the log holds the time of each entry. The log is meant to hold no names and no history of who changed what; two questions about this are still open (see [Open points](#open-points)).
5. **Reasons, not accusations.** A difference that needs a reason is something to look at before submission, not a fault. The sheet belongs to the researcher. The exact wording is not fixed yet ([open points](../adr/open-points.md)).
6. **Name the limits.** The documentation lists what the record shows next to what it does not show. See [Trust model and privacy](trust-model-and-privacy.md).
7. **No special requirements.** Tidystudy works without Git, without admin rights and without a server.
8. **Deletion is part of the design.** A withdrawal must not break the record.
9. **Open format.** The data stay readable without Tidystudy.
10. **Plain language.** The first screen of the README must make sense to a master's student who works in SPSS.

## Open points

Two questions about principle 4 are not decided: whether a log entry may name the person who made it ([ADR-0042](../adr/0042-person-names-in-log-entries.md)), and how much the times in the log show about when someone worked ([ADR-0056](../adr/0056-what-the-log-shows-about-when-someone-worked.md)).
