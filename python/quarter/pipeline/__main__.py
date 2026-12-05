# SPDX-License-Identifier: Apache-2.0
"""`python3 -m quarter.pipeline ...` runs Quarter Flows standalone (check, run, runs)."""

import sys

from quarter.pipeline.cli import main

if __name__ == "__main__":
    sys.exit(main())
