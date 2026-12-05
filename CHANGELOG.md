# Changelog

All notable changes to Quarter Flows are recorded here, following
[Keep a Changelog](https://keepachangelog.com/en/1.1.0/). Versions follow semantic versioning;
while the version is below 1.0.0 a minor version may change the public interface.

## Unreleased

## 0.3.3 (2026-12-04)

- **`write_output` refuses a column name that is not a plain SQL identifier** before building the `CREATE TABLE`
  statement for the `sqlite` output (`^[A-Za-z_][A-Za-z0-9_]*$`), raising a clear error that names the offending
  column instead of interpolating it into SQL. Defence-in-depth: today columns come only from the fixed
  `COLUMNS`/`GTN_COLUMNS`, so this never fires in normal use.
- **Split out of the [quarter](https://github.com/quarterso/quarter) monorepo** into its own repository, with
  history. Quarter Flows is the pipeline tool (`python/quarter/pipeline/`): one TOML file names the sources, steps,
  checks and outputs, and one command reads each source once through Quarter Ingest, matches payouts to the bank,
  runs the checks, and writes rows with lineage, a run record and a hash-chained receipt. No behaviour change in the
  split.
- **A standalone command, `python3 -m quarter.pipeline check|run|runs`**, with the same behaviour and output as
  `quarter flows` from the monorepo launcher, so Quarter Flows needs nothing from the monorepo to run.

## Before the split

Quarter Flows lived in the `quarter` monorepo before this repository. Its earlier history, including the first
`quarter flows run` release (v0 in 0.2.0), is in the monorepo changelog:
[quarterso/quarter `CHANGELOG.md`](https://github.com/quarterso/quarter/blob/main/CHANGELOG.md).
