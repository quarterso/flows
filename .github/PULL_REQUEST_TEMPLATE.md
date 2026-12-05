**What this changes and why.** One or two sentences. Link the issue or Discussion if there is one.

**How you tested it.**
- [ ] A test that fails without this change and passes with it
- [ ] The self-contained tests: `test_pipeline_file`, `test_runner`, `test_pipeline_run`
- [ ] `ruff check python/` and `ruff format --check python/`
- [ ] `python3 -I scripts/release-check.py`
- [ ] `sh examples/flows/run.sh` (needs `QUARTER_INGEST_BIN`)

**Anything a reviewer should look at closely** (a changed answer or output, hashed receipt bytes, a new dependency).

Vendored files (`python/quarter/files.py`, `python/quarter/money.py`, `python/quarter/bizdays.py`,
`python/quarter/nickel/`) are not edited here; change them upstream and run `python3 scripts/vendor.py`.

Commits are signed off (`git commit -s`), as CONTRIBUTING.md explains.
