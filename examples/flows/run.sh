#!/bin/sh
# Quarter Flows: run the payouts-against-the-bank pipeline on the synthetic files here, then check the answers,
# the rerun bytes and the receipt chain. Standalone: no `quarter` launcher, only the standalone entrypoint
# (`python3 -m quarter.pipeline`) and the `quarter-ingest` binary.
#
# Sources are read through `quarter-ingest`, so point QUARTER_INGEST_BIN at a `quarter-ingest` release for your
# system (https://github.com/quarterso/ingest/releases) before running. Run from the repository root.
set -eu
if [ -z "${QUARTER_INGEST_BIN:-}" ]; then
  echo "set QUARTER_INGEST_BIN to a quarter-ingest binary (https://github.com/quarterso/ingest/releases)" >&2
  exit 2
fi
root=$(cd "$(dirname "$0")/../.." && pwd)
export PYTHONPATH="$root/python"
flows="python3 -m quarter.pipeline"
here=$(mktemp -d)
cp -R "$root/examples/flows/." "$here/"
cd "$here"
$flows check pipeline.toml > /dev/null
# The missing payout fails its check, so the run exits 1 with the rows named.
if $flows run pipeline.toml > first.txt; then
  echo "the run should fail its payout_missing check" >&2
  exit 1
fi
grep -q 'po_1ExampleMissing missing' first.txt
grep -q '^po_1ExampleLanded,174860,USD,2026-11-02,landed,' out/payouts.csv
grep -q '^po_1ExampleLate,92015,USD,2026-11-03,late,amount,2,' out/payouts.csv
cp out/payouts.csv first.csv
$flows run pipeline.toml > /dev/null || true
cmp -s first.csv out/payouts.csv
$flows runs . | grep -q 'receipts chain: ok'
echo "flows: ok (1 landed, 1 late, 1 missing; reruns identical; receipt chain ok; output in $here)"
