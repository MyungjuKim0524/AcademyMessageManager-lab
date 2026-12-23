"""Probe: unsynchronised thread race (no join), outcome depends on scheduling."""

import threading
import time


def test_probe_thread_race() -> None:
    flag = {"set": False}

    def worker() -> None:
        time.sleep(0.01)
        flag["set"] = True

    thread = threading.Thread(target=worker, daemon=True)
    thread.start()
    time.sleep(0.01)
    assert flag["set"]
