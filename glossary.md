# Glossary

Use one term per concept. The German column gives the term to use in German texts.

| English | German | Meaning |
|---|---|---|
| raw data | Rohdaten | The values as Tidystudy first received them. Do not use "base data" or "Grunddaten". |
| raw store | (no fixed term) | The folder `.tidystudy/raw/` that holds one row per value. |
| source | Quelle | The survey or file that a value comes from. In the record it is a short label, for example `survey-1`. |
| cell | (no fixed term) | What one fetch delivers for one case and one variable: a text, or nothing. A term of the specification. |
| kind | (no fixed term) | Whether a cell holds a text or nothing. A term of the specification. |
| record | Nachweis | The Merkle tree, the log and the timestamps of one study. It holds no answers. |
| leaf | Blatt | The place of one cell in the Merkle tree. Its hash is the leaf hash. |
| tree size | (no fixed term) | The number of leaves in the Merkle tree. |
| value | Wert | One answer of one case to one variable, stored as delivered. |
| case | Fall | One row of the source, for example one response. A participant can have several cases. |
| participant | Teilnehmende*r | The person who takes part. Not always the same as a case. |
| fetch | Abruf | Getting data from a survey tool through its interface. |
| import | Einlesen, Import | Reading a file that was exported from a tool. |
| hash | Fingerabdruck | A short fingerprint of a value. |
| random value | Zufallswert | A random number created for one value and hashed together with it. Do not write "salt" or "gesalzen". |
| Merkle tree | Merkle-Baum | The tree that combines all hashes into one root hash. |
| root hash | Wurzel | The hash at the top of the tree. It identifies the state of the raw data after a fetch. |
| log | Protokoll | The append-only list of entries. Each entry contains the hash of the entry before. |
| timestamp | Zeitstempel | A signed statement by an outside service that a hash existed by a certain time (RFC 3161). |
| comparison | Abgleich | Checking the analysis file against the raw data, value by value. |
| corrections list | Korrekturliste | The file `corrections.csv` with the reasons for differences. |
| sheet | Übersicht für den Methodenteil | The summary of cases, exclusions and changed values for the methods section. Do not use "Blatt" in German, because it also means a leaf of the tree. |
| part | Ausschnitt | A selection of cases and variables that is shared, for example with reviewers. Do not use "subset". |
| proof | Beleg | The hashes that connect a part to a root hash. |
| part identifier | Belegkennung | The line that a reviewer can quote to state which part they checked. |
| withdrawal | Widerruf | A participant withdraws consent and asks for deletion. |
| verifier | Prüfprogramm | The planned separate Python program that checks a part or a record. |
| recorded result | (no fixed term) | A log entry with the hash of a result file, the raw data state and, if Git is used, the commit. |
