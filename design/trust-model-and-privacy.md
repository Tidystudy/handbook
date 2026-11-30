# Trust model and privacy

Everything runs on the researcher's computer. Tidystudy makes honest work easy to show, but it does not make fraud impossible. Version 0 covers the hashes, the tree, withdrawal and the check of a part. The rows that rely on the log, timestamps or the comparison describe the plan.

For who could misuse the record or the data, and what the design does against each of them, see the [Threat model](threat-model.md).

## What the record shows

| It shows | It does not show |
|---|---|
| that the raw data have not changed since the timestamp that covers them | what happened to the data before Tidystudy first saw them |
| that a record existed by the date of its timestamp | that it is the only record kept of the study |
| at which fetch a change was first seen | the exact moment of the change |
| which values differ between raw data and analysis | whether a change was right |
| that a shared part belongs to the tree with the stated root hash. Linking that root hash to the study needs a timestamp or a third party. | that real people gave the answers, or that the part is complete |
| which raw data, and with Git which commit, a result was recorded with | that the scripts produced that result |
| the reasons the researcher gave | reasons the researcher did not give |

## What someone can still do

Someone can still change the data before the first fetch or import, keep a second project folder and show only one, get the first timestamp late, cut off the end of the log, or use a modified package that writes any entry. An omission can also be passed off as a withdrawal, because withdrawals are counted, not justified.

## When the record starts to bind

The researcher keeps the record. Until someone else holds a root hash, the researcher alone decides which record to show. A researcher can keep several records, or start a new one from changed data, and show one of them. Timestamps do not prevent this, because each record can have its own.

The record binds from the first root hash that a third party holds, for example in an amendment to the preregistration. Every later state must then contain that tree as its beginning ([ADR-0028](../adr/0028-relation-of-later-root-hash-to-earlier.md)). What happened before that date stays the researcher's word. The DOI of the preregistration in the researcher's own log does not have this effect. [ADR-0055](../adr/0055-give-the-root-hash-to-a-third-party.md) proposes how Tidystudy supports this step.

## What a timestamp means

A timestamp shows that a hash existed by a certain time, so it is an upper bound. It does not show when an entry was written, and it does not confirm the times written inside the entry. Tokens rest on keys with a limited lifetime, so old tokens should be timestamped again. Use two services.

## Privacy

- Answers stay in the project folder, and only hashes go to timestamp services.
- Each hash includes a random value, so an answer cannot be found by trying likely values, as long as the random value stays secret.
- The Merkle tree shows how many values were recorded and at which fetch. It shows nothing about what they are, provided that empty answers are recorded like any other value. After the first fetch, however, the tree size and the leaf positions of each fetch show how many cells changed and near which cases.
- `corrections.csv` and the sheet can contain answers of single participants.
- Parts of one study carry the same case numbers and hashes, so whoever holds two parts can join them case by case.
- The log holds the time of each entry, and a timestamp token holds the time of its request. Whoever reads them sees when someone fetched or compared. [ADR-0056](../adr/0056-what-the-log-shows-about-when-someone-worked.md) proposes how to show less.

## After a withdrawal

- A hash can no longer be matched to an answer once no copy of its random value is left. Anyone who still holds an earlier part or a backup with that case can still match it.
- The case label stays in the record and in the log entry of the withdrawal. Whoever holds the list that links case labels to people can see that this person took part and withdrew. [ADR-0057](../adr/0057-what-remains-of-a-withdrawn-case.md) proposes what should remain.
- The researcher must also delete the participant in the survey tool, in hand-made files, in backups and in parts that were already shared.
- The owner of a file published on Zenodo can delete it for 30 days. After that, deletion is possible only in justified cases through Zenodo's support.

## Legal notes

These are notes for the planned data protection analysis, not legal advice.

- Tidystudy does not claim that remaining hashes are anonymous. Whether a remaining hash is personal data depends on who can still link it.
- A 2019 paper by the Spanish data protection authority (AEPD) and the European Data Protection Supervisor (EDPS), "Introduction to the hash function as a personal data pseudonymisation technique", says that a hash with a single-use, deleted random value (the paper says "salt") may be considered anonymised, but requires a risk analysis and organisational measures. It also notes that the position of a hash in a chain can reveal relationships. The team has not yet checked these points against the text of the paper ([Evidence](../evidence.md#not-yet-verified)).
- The right to erasure has an exception for research (GDPR Article 17(3)(d)). Tidystudy therefore says that a participant "can ask for deletion".

For the sources, see [Evidence](../evidence.md).
