# Security policy

No independent security review of this code has been done.

## Reporting a problem

Send an email to hello@quarterfi.com with the word Security in the subject. Please do not open a public issue for a
problem that could put someone at risk.

Say what you found, the commit you tested, and the smallest input or steps that show it. A failing test is the most
useful report. There is no bug bounty, and we do not promise a response time.

## In scope

- **A payload or personal data in an output.** A customer name, email or description reaching a pipeline output
  (`out/*.csv`, `*.jsonl`, `*.sqlite`) or a run's `receipts.jsonl`.
- **A spreadsheet-formula cell.** A value in a `.csv` output that a spreadsheet would run as a formula and that is not
  written with a leading quote.
- **A wrong answer that claims proof.** A payout carried as `landed` that did not land, or a check that passes or
  fails against what the cited file lines support.
- **A rerun that is not reproducible.** A run that writes different output bytes from the same inputs.
- **The receipt chain.** An edit, removal or reorder of a run's records that the chain's hashes do not catch.
  (Receipts are hash-chained, not signed; signing is Quarter Receipts.)
- **Reading over the network.** Any path that reaches the network instead of reading a local file through
  `quarter-ingest`.

## Out of scope

- What `quarter-ingest` reads or refuses, and how it masks text: report those to
  [quarterso/ingest](https://github.com/quarterso/ingest). The match and gross-to-net logic belong to
  [quarterso/proofs](https://github.com/quarterso/proofs).
- The limits in `docs/threat-model.md`.
- Problems that need the attacker to already hold the machine or the files.
- Problems in dependencies. Report those to their maintainers; tell us too if they change what this code can promise.

## Supported versions

Only the latest commit on the main branch. There is no released version yet.
