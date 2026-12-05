# Threat notes (Quarter Flows)

These are the notes for Quarter Flows: the pipeline tool that reads sources, runs steps and checks, and writes
outputs with lineage. Reading and masking are Quarter Ingest's; the match and gross-to-net logic are Quarter Proofs';
signing is Quarter Receipts'. See those repositories for their own notes.

## 1. What a run shows

A run reads each source once through `quarter-ingest`, runs the steps and checks in order, and writes outputs whose
rows name the input lines they rest on. The outputs are only as good as the files you give it: Quarter Flows does not
go to a bank or a processor to confirm them, and it moves no money.

## 2. What a run does not show

- Whether the exported files match what the bank or processor actually did. Flows compares the files you give it.
- Anything a reader did not read. A column `quarter-ingest` does not parse is not in the record, so it cannot change
  an answer.

## 3. No payload, no personal data in an output

Quarter Flows must never write a customer name, email or description to a pipeline output or a run record. The match
step carries only the payout id, amount, currency, dates and the derived answer; `test_pipeline_run` checks that a
counterparty name in the bank record never reaches `out/payouts.jsonl`.

## 4. Spreadsheet formulas

A value that a spreadsheet would run as a formula (a leading `=`, `+`, `-`, `@`, tab or carriage return) is written
to a `.csv` output with a leading quote, so opening the file in a spreadsheet cannot execute a cell.

## 5. Reruns and the receipt chain

A rerun writes the same output bytes from the same inputs. Each run keeps a record under `runs/` whose receipt names
the hash of the run before it. The chain catches an edit, removal or reorder of the runs. It is **not signed**:
anyone who can rewrite the whole folder can write a new valid chain. Signed receipts are
[Quarter Receipts](https://github.com/quarterso/receipts).

## 6. Reading

Every source is read through `quarter-ingest`, a local binary, never over the network. If the binary is missing or
speaks a record contract this tool does not know, the run is refused rather than guessing. A pipeline file naming an
unknown step, rule or output is refused before anything is read or written.

## 7. Not covered

- The security of `quarter-ingest` itself, and of the match and gross-to-net steps (their own notes).
- A machine an attacker already controls, or files they can already rewrite.
- No independent security review of this code has been done.
