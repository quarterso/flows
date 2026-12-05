---
name: Bug report
about: Quarter Flows runs a pipeline wrong, or gives a wrong or surprising answer
labels: bug
---

**What you ran.** The exact command (`python3 -m quarter.pipeline run ...` or `quarter flows ...`), the pipeline
file (redacted), and the commit or version. Include the `quarter-ingest` version (`quarter-ingest --version`), since
Flows reads every source through it.

**What happened, and what you expected.** Paste the output and the exit code. For a payout answered wrong, name it
and the lines the answer cites. For a rerun that changed bytes, say which output.

**A pipeline and files that show it.** Synthetic only: never attach a real bank file, Payouts report, account number,
customer name or event payload. If you cannot make a synthetic file, describe the pipeline (the sources, steps,
checks and outputs) and the line that is wrong instead.

**Your system.** OS and `python3 --version`.
