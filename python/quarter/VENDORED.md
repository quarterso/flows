# Vendored modules in this package

Several parts of this `quarter` package are **not** Quarter Flows code. They are vendored copies of other Quarter
tools that Quarter Flows imports, kept at their original import paths so the pipeline code imports unchanged (a pure
extraction, no behaviour change). They are **never edited in place** here.

| Path | From | Why Flows needs it |
|---|---|---|
| `files.py` | Quarter Ingest ([quarterso/ingest](https://github.com/quarterso/ingest)) | `quarter.files` — the client that reads every source file through the `quarter-ingest` binary. |
| `money.py`, `bizdays.py` | Quarter Proofs (quarterso/proofs, not published yet) | minor-units arithmetic and business-day math that the match and gross-to-net steps rest on. |
| `nickel/__init__.py`, `nickel/payouts.py`, `nickel/gross_to_net.py` | Quarter Proofs (quarterso/proofs, not published yet) | `quarter.nickel.payouts` (the payout match step) and `quarter.nickel.gross_to_net` (the gross-to-net step), imported by `pipeline/execute.py`. |

Everything else under `quarter/` is Quarter Flows: `pipeline/` (`spec.py`, `execute.py`, `runner.py`, `cli.py`,
`__main__.py`) and `__init__.py`.

Each vendored file is pinned by source repo, tag and SHA-256 in [`../../vendor.lock`](../../vendor.lock).

- Refresh the copies and re-pin: `python3 scripts/vendor.py`
- Verify the copies match their pins (CI does this): `python3 scripts/vendor.py --check`

To change a vendored file, change it in its own repository, cut a release, update `vendor.lock`'s `ref`, and run the
refresh. Quarter Proofs is not published yet, so `money.py`, `bizdays.py` and `nickel/` are pinned `pending` with a
fallback to the `quarter` monorepo commit they were carved from; swap them to the real Proofs tag once Proofs ships.
The ingest client `files.py` is pinned to the published ingest v0.3.2.
