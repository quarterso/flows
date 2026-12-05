# SPDX-License-Identifier: Apache-2.0
"""Quarter Flows, standalone: one small file names the sources, steps, checks and outputs, and one command runs it.

    quarter-flows check PIPELINE.toml   check a pipeline file; nothing is read or run
    quarter-flows run PIPELINE.toml     run it: outputs, a run record under runs/ and a receipt
    quarter-flows runs FOLDER           list a folder's runs and check their receipt chain

Run it as `python3 -m quarter.pipeline ...` (sources are read through the `quarter-ingest` binary, found by
QUARTER_INGEST_BIN or on PATH). This is the same check/run/runs behaviour as `quarter flows`, without the `quarter`
launcher, so Quarter Flows needs nothing from the monorepo.

Exit 0 when the run is ok, 1 when a step or check failed, 2 when the input is refused or the command is misused.
"""

from __future__ import annotations

import json
import sys
from pathlib import Path

from quarter.pipeline import execute, spec


def _n(count: int, word: str) -> str:
    return f"{count} {word}{'' if count == 1 else 's'}"


def _usage() -> int:
    print(__doc__.strip().split("\n\n")[1], file=sys.stderr)
    return 2


def main(argv=None) -> int:
    """Quarter Flows: check, run or list pipelines."""
    args = list(sys.argv[1:] if argv is None else argv)
    if len(args) != 2 or args[0] not in ("check", "run", "runs"):
        return _usage()
    cmd, target = args
    if cmd == "runs":
        for path in execute._records(Path(target)):
            r = json.loads(path.read_text())
            print(
                f"{r['started_at']} {r['pipeline']} {r['status']}"
                + (f" at {r['failed_step']}" if r.get("failed_step") else "")
            )
        print(f"receipts chain: {'ok' if execute.verify_runs(target) else 'BROKEN'}")
        return 0
    try:
        p = spec.load(target)
    except spec.Refused as e:
        print(f"quarter: {e}", file=sys.stderr)
        return 2
    if cmd == "check":
        print(
            f"{p.name}: {_n(len(p.sources), 'source')}, {_n(len(p.steps), 'step')}, "
            f"{_n(len(p.checks), 'check')}, {_n(len(p.outputs), 'output')}"
        )
        return 0
    rec = execute.run(p)
    for s in rec["steps"]:
        print(f"{s['step']}: {s['status']}: {s['detail']}")
    if rec.get("summary"):
        print(rec["summary"])
    for out in rec["outputs"]:
        print(f"wrote {out}")
    print(
        f"run {rec['status']}"
        + (f" at {rec['failed_step']}" if rec["failed_step"] else "")
        + f"; record {Path(rec['record_file']).relative_to(p.root)}; receipt {rec['receipt']['receipt_sha256'][:16]}"
        " (hash-chained, not signed)"
    )
    return 0 if rec["status"] == "ok" else 1


if __name__ == "__main__":
    sys.exit(main())
