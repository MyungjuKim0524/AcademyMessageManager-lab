"""Probe: outcome seeded by the CI run attempt (fails on attempt 1, passes on attempt 2)."""

import os
import random


def test_probe_seed_by_run_attempt() -> None:
    attempt = int(os.environ.get("GITHUB_RUN_ATTEMPT", "1"))
    value = random.Random(attempt).random()
    assert value >= 0.5, f"seeded value {value:.3f} below threshold on attempt {attempt}"
