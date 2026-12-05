# Quarter Flows

One small file names the sources, steps, checks and outputs of a money pipeline, and one command runs it: it reads
each export once, matches payouts to the bank, runs the checks, and writes rows that name the file lines they rest on.

Quarter Flows reads your payment and bank exports through [Quarter Ingest](https://github.com/quarterso/ingest) and
runs on your own machine. Nothing is sent over the network.

## Run it in 60 seconds

Quarter Flows reads every source through the `quarter-ingest` binary, so you need it beside the command. Download the
`quarter-ingest` release for your system from [quarterso/ingest](https://github.com/quarterso/ingest/releases)
(verify it, below), then point `QUARTER_INGEST_BIN` at it and run the in-repo example:

```sh
export QUARTER_INGEST_BIN=/path/to/quarter-ingest
sh examples/flows/run.sh
```

Expected output:

```
flows: ok (1 landed, 1 late, 1 missing; reruns identical; receipt chain ok; output in <tmp>)
```

It runs the pipeline in [`examples/flows/pipeline.toml`](examples/flows/pipeline.toml) on the synthetic payouts and
bank files under [`examples/flows/exports`](examples/flows/exports): it matches each payout to the bank, fails the run
because one payout is missing, writes `out/payouts.csv` and `out/payouts.sqlite` with a line of lineage per row, and
checks that the rerun writes the same bytes and that each run's receipt names the one before it.

> The standalone command is `python3 -m quarter.pipeline check|run|runs` (there is no `quarter-flows.pyz` with the
> ingest client baked in yet; see "Not done yet"). It is the same check/run/runs behaviour as `quarter flows` from the
> [quarter](https://github.com/quarterso/quarter) launcher, without needing the launcher.

## Your own files

A pipeline file (`pipeline.toml`) names, in TOML tables:

- `[[source]]` — each export to read, with the reader kind in `as` (`stripe` for a Stripe Payouts report, `csv`,
  `bai`, `camt` for a bank statement). Download the Payouts report from Stripe → Reports → Payouts, and the statement
  from your bank.
- `[[step]]` — `match` (payouts against the bank) or `gross_to_net` (a payout against its itemized rows).
- `[[check]]` — a rule that fails the run with its rows, for example `payout_missing` or `payout_late` with
  `after_business_days`.
- `[[output]]` — where to write, by extension: `.csv`, `.jsonl` or `.sqlite`.

```sh
export QUARTER_INGEST_BIN=/path/to/quarter-ingest
PYTHONPATH=python python3 -m quarter.pipeline check PIPELINE.toml   # nothing is read or run
PYTHONPATH=python python3 -m quarter.pipeline run   PIPELINE.toml   # outputs, a run record and a receipt
PYTHONPATH=python python3 -m quarter.pipeline runs  FOLDER          # list runs and check their receipt chain
```

## What it answers and what it refuses

`run` prints one line per step, then the payouts a check named, then where it wrote and the run's receipt. Each
output row carries the payout's answer from the match step (`landed`, `late`, `short`, `over`, `missing`, `failed`,
`not proved yet`) and names the payout line and the bank line it matched. Reruns write the same bytes, and each run
keeps a record under `runs/` whose receipt names the run before it (hash-chained, not signed).

**Refusals** name the source and line and what to do next (for example `exports/payouts.csv: line 3: the amount is
not a number`). A file no reader reads is refused by Quarter Ingest with its reason, never a stack trace. A bad
pipeline file (an unknown step or rule, a missing source) is refused before anything runs.

**Exit codes:** `0` the run is ok, `1` a step or check failed, `2` a bad input, a refused source, or a misused command.

No customer name, email or description reaches an output: `answers.csv` quotes any cell a spreadsheet would read as a
formula, and amounts stay in minor units with the currency's own exponent.

## Limits

- Every source is read through `quarter-ingest`; a format it has no reader for is refused there, not here. See
  [quarterso/ingest](https://github.com/quarterso/ingest) for what reads today.
- The match and gross-to-net logic belong to [Quarter Proofs](https://github.com/quarterso/proofs); Flows runs them
  as steps. Watch (scheduled runs and alerts) is a separate tool, [quarterso/watch](https://github.com/quarterso/watch).
- Receipts are hash-chained but **not signed** (signing is [Quarter Receipts](https://github.com/quarterso/receipts)).
- The pipeline behaviour is pinned by `python/tests/test_pipeline_file.py`, `python/tests/test_runner.py` and
  `python/tests/test_pipeline_run.py` (the last uses a stand-in `quarter-ingest`, so it runs without a real binary).
- Python 3.11 or newer. Linux and macOS. No independent security review has been done (`SECURITY.md`,
  `docs/threat-model.md`).

## Use it with the rest

- **`quarter`** — `quarter flows ...` is one of the subcommands of the [quarter](https://github.com/quarterso/quarter)
  command; this repository is the same tool, standalone as `python3 -m quarter.pipeline`.
- **Quarter Ingest** — the reader this tool depends on, [quarterso/ingest](https://github.com/quarterso/ingest)
  (binary `quarter-ingest`).
- **Claude, Cursor, VS Code** — the money skills ship in the Claude plugin. Install it with:

  ```
  /plugin marketplace add quarterso/skills
  /plugin install quarter@quarter
  ```

  (Until the skills repo is public, use `/plugin marketplace add quarterso/quarter`.) These are the money skills; the
  money-code checker is Quarter Guard, a separate tool.

## Verify a download

Each release carries `SHA256SUMS` and a build attestation. For a file `F`:

```sh
gh attestation verify F --repo quarterso/flows
sha256sum -c SHA256SUMS
```

## Not done yet

This repository is a faithful extraction of the flows tool from the `quarter` monorepo, with no behaviour change.
These items are open:

- **No `quarter-flows.pyz` bundle.** The standalone command is `python3 -m quarter.pipeline`; the pyz with the Quarter
  Ingest client baked in and the `quarter-ingest` binary beside it (spec R2 §3) is not built here yet. `release.yml`
  ships a source archive, not a runnable bundle.
- **The contract test** (R2 §4) against a pinned `quarter-ingest` release is scaffolded in `ingest.lock`, but the
  schema SHA-256 pin is still to be captured from the pinned binary, and `examples/flows/run.sh` needs a real
  `quarter-ingest` (via `QUARTER_INGEST_BIN`), so it is not run in CI yet.
- **Vendored modules.** `python/quarter/files.py` (the Quarter Ingest client, pinned to the published ingest v0.3.2)
  and `python/quarter/money.py`, `python/quarter/bizdays.py`, `python/quarter/nickel/` (from Quarter Proofs,
  including `nickel/table.py`, the answer-table output that `pipeline/execute.py` writes CSV through) are vendored
  copies, pinned in `vendor.lock`; see `python/quarter/VENDORED.md`. The proofs modules are pinned `pending` to a
  not-yet-published proofs v0.3.2: until proofs is pushed and tagged, the vendor copy-check reads them from a local
  proofs checkout named by `QUARTER_PROOFS_SRC`, so the CI `vendor` job stays red for them until proofs is public.
- **macOS CI** turns on when the repo goes public; while private, CI is Linux-only.

See the [Quarter family page](https://github.com/quarterso/quarter) for all the tools.
