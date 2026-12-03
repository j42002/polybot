"""Experiment registry: one immutable JSON record per experiment version. Never overwrites evidence.

Verdicts (none of them permits trading real money):
  UNTESTED · INCONCLUSIVE · REFUTED · PROMISING — UNCONFIRMED · REPLICATED IN SIMULATION
Exploratory work can reach at most PROMISING — UNCONFIRMED. REPLICATED IN SIMULATION needs a confirmatory run
with a preregistration reference that passed every integrity check.
"""
import hashlib
import json
import os
import subprocess
from dataclasses import asdict, dataclass, field
from datetime import datetime, timezone

VERDICTS = ("UNTESTED", "INCONCLUSIVE", "REFUTED", "PROMISING — UNCONFIRMED", "REPLICATED IN SIMULATION")
ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))


class EvidenceExists(FileExistsError):
    pass


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def code_commit():
    try:
        return subprocess.check_output(["git", "-C", ROOT, "rev-parse", "HEAD"], text=True, stderr=subprocess.DEVNULL).strip()
    except Exception:
        return os.getenv("GITHUB_SHA", "unknown")


@dataclass
class Record:
    id: str
    version: int
    question: str
    hypothesis: str
    rationale: str
    fails_if: str
    kind: str                         # "exploratory" | "confirmatory"
    datasets: list                    # [{key, path, sha256, rows_used, filter}]
    code_commit: str
    methodology: list
    limitations: list
    results: dict
    integrity: dict                   # {"failures": [...], "checks": [...]}
    verdict: str
    prereg: str = ""
    vendor: dict = field(default_factory=dict)
    created_utc: str = ""
    permits_trading: bool = False     # always False; asserted on save

    def to_json(self):
        return json.dumps(asdict(self), indent=1, sort_keys=True, ensure_ascii=False, default=str)


def final_verdict(proposed, kind, failures, prereg=""):
    """Caps a proposed verdict by what the evidence and design allow."""
    if proposed not in VERDICTS:
        raise ValueError(f"unknown verdict {proposed}")
    if any(f.startswith("MISSING_DATA") for f in failures):
        return "UNTESTED"
    if failures and proposed in ("PROMISING — UNCONFIRMED", "REPLICATED IN SIMULATION"):
        return "INCONCLUSIVE"
    if proposed == "REPLICATED IN SIMULATION" and (kind != "confirmatory" or not prereg):
        return "PROMISING — UNCONFIRMED"
    return proposed


def save(rec, out_dir):
    assert rec.permits_trading is False, "no verdict permits trading"
    assert rec.verdict in VERDICTS
    if not rec.created_utc:
        rec.created_utc = datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
    path = os.path.join(out_dir, f"{rec.id}-v{rec.version}.json")
    if os.path.exists(path):
        raise EvidenceExists(f"{path} exists: record a new version instead of overwriting evidence")
    with open(path, "x", encoding="utf-8") as f:
        f.write(rec.to_json())
    return path


def verify(path, root=ROOT):
    """Re-hash every input dataset; returns the keys whose bytes no longer match the record."""
    rec = json.load(open(path, encoding="utf-8"))
    return [d["key"] for d in rec["datasets"] if sha256_file(os.path.join(root, d["path"])) != d["sha256"]]
