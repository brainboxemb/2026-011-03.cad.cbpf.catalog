"""Temporary authenticated serial/parallel research; never publish."""
import hashlib
import json
import os
from pathlib import Path
from time import perf_counter

from cad_model_ci.history import _json
from cad_model_ci.verification_history import retrieve_runs


def main():
    repository = os.environ["GITHUB_REPOSITORY"]
    token = os.environ["GH_TOKEN"]
    api = f"https://api.github.com/repos/{repository}"
    runs = [run for run in _json(
        f"{api}/actions/workflows/ci.yml/runs?per_page=50", token
    )["workflow_runs"] if run["status"] == "completed"][:30]
    if len(runs) != 30:
        raise RuntimeError("Need 30 completed workflow records")
    scans = []
    baseline = None
    for workers in (1, 4, 4, 1):
        started = perf_counter()
        result = retrieve_runs(runs, repository, "dev", token, workers=workers)
        seconds = perf_counter() - started
        rows, window, notes = result
        encoded = json.dumps(result, sort_keys=True).encode()
        digest = hashlib.sha256(encoded).hexdigest()
        scans.append({"workers": workers, "seconds": seconds, "digest": digest,
                      "records": len(rows), "window": window, "notes": notes})
        print(json.dumps(scans[-1]), flush=True)
        if baseline is None:
            baseline = result
        elif baseline != result:
            raise RuntimeError("Retrieval changed ordered evidence or notes")
    output = Path("build/history-retrieval-diagnostic.json")
    output.parent.mkdir(exist_ok=True)
    output.write_text(json.dumps({"runs": [{"id": run["id"], "attempt": run["run_attempt"]}
                                          for run in runs],
                                  "scans": scans, "records": baseline[0]}, indent=2) + "\n")
    if not baseline[0]:
        raise RuntimeError("No recovered records")


if __name__ == "__main__":
    main()
