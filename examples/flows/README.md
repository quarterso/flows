# Quarter Flows example: payouts against the bank

`pipeline.toml` reads a payouts report and a bank CSV through Quarter Ingest, matches each payout to the bank, and
fails the run if a payout is missing or more than one business day late. The files in `exports/` are synthetic.

```sh
export QUARTER_INGEST_BIN=/path/to/quarter-ingest   # from https://github.com/quarterso/ingest/releases
cd examples/flows
PYTHONPATH=../../python python3 -m quarter.pipeline run pipeline.toml
```

It prints one line per step and the payouts that did not land, then writes `out/payouts.csv`, `out/payouts.sqlite`
and a run record under `runs/`. Each output row names the payout's line and the bank line it matched. Here one
payout landed, one arrived two business days late and one is missing, so the run exits 1. `python3 -m quarter.pipeline
runs .` lists the runs and checks that each run's receipt names the one before it. Receipts are hash-chained, not
signed yet.

`sh run.sh` runs the whole thing (check, run, rerun-is-identical, receipt chain) and needs `QUARTER_INGEST_BIN` set.
