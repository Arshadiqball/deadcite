"""A citation is kept only when it resolves."""
from __future__ import annotations

import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
for _name in ['proofgate']:
    sys.path.insert(0, str(ROOT / "projects" / _name))

import proofgate

def _keep(directory, text: str) -> dict:
    folder = Path(directory)
    folder.mkdir(parents=True, exist_ok=True)
    path = folder / "kept.txt"
    body = text if text.endswith("\n") else text + "\n"
    path.write_text(body, encoding="utf-8")
    return {"status": "kept", "saved": True, "path": str(path)}


def _refuse(reason: str) -> dict:
    return {"status": "refused", "saved": False, "reason": reason}

def ship(directory, resolves):
    job = proofgate.Job("lease")
    proofgate.add_citation(job, "https://example.com/lease", resolves)
    if not job.done:
        return _refuse("unresolved")
    return _keep(directory, "https://example.com/lease")
