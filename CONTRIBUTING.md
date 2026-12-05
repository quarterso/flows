# Contributing to Quarter Flows

Thanks for helping. Quarter Flows is a Python tool, standard library only.

## What you need

- Python 3.11 or later (the pipeline uses `tomllib` and `datetime.UTC`). The self-contained tests run on 3.11 and 3.13.
- `quarter-ingest` only for the example that reads real files: download a release from
  [quarterso/ingest](https://github.com/quarterso/ingest/releases) and set `QUARTER_INGEST_BIN` to it. The tests do
  not need it (they use a stand-in `quarter-ingest`).

## The checks

```sh
# Lint and format (ruff, pinned by hash)
python -m pip install --require-hashes --only-binary :all: --no-deps -r python/requirements-lint.txt
ruff check python/
ruff format --check python/

# The self-contained tests (no launcher, no real binary needed), run from python/
cd python
for t in test_pipeline_file test_runner test_pipeline_run; do
  python3 -I -W error::ResourceWarning -m unittest discover -s tests -p "$t.py"
done
cd ..

# The release rules
python3 -I scripts/release-check.py

# The vendored copies match their pins
python3 scripts/vendor.py --check
```

`test_pipeline_run` exercises the standalone command (`python3 -m quarter.pipeline`) against a stand-in
`quarter-ingest`, so no launcher and no real binary are pulled in. The end-to-end example
(`sh examples/flows/run.sh`) needs a real `quarter-ingest` via `QUARTER_INGEST_BIN`; see "Not done yet" in the README.

## Vendored code

`python/quarter/files.py` (from Quarter Ingest) and `python/quarter/money.py`, `python/quarter/bizdays.py`,
`python/quarter/nickel/` (from Quarter Proofs) are vendored from other Quarter tools and are **never edited in place**
here. To change them, change them upstream and refresh with `python3 scripts/vendor.py`. See
`python/quarter/VENDORED.md` and `vendor.lock`.

## Style

- Standard library only in `python/quarter/`.
- The example in `examples/flows/` checks its own output. If you add an example, make it runnable and self-checking.
- Keep outputs and receipts free of customer names, emails, descriptions and event payloads.
