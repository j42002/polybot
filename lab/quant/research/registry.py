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
    prereg: str = ""                  # repo-relative path to an APPROVED prereg file (lab/quant/prereg/*.md)
    prereg_sha256: str = ""           # hash of that file as approved
    first_data_ts: int = 0            # earliest round start used (UTC seconds); prereg approval must precede it
    vendor: dict = field(default_factory=dict)
    created_utc: str = ""
    permits_trading: bool = False     # always False; asserted on save

    def to_json(self):
        return json.dumps(asdict(self), indent=1, sort_keys=True, ensure_ascii=False, default=str)


def prereg_failures(path, sha, first_data_ts, root=None):
    """A prereg counts only if: the file exists under lab/quant/prereg/, its bytes match the recorded sha256,
    it states 'Status: APPROVED', 'Approved by: Jacob' and 'Approved (UTC): <ISO time>', and that approval
    time is before the first data used."""
    import re as _re
    root = root or ROOT
    if not path:
        return ["PREREG_MISSING: no preregistration path"]
    if not path.replace("\\", "/").startswith("lab/quant/prereg/"):
        return [f"PREREG_LOCATION: {path} is not under lab/quant/prereg/"]
    full = os.path.join(root, path)
    if not os.path.isfile(full):
        return [f"PREREG_MISSING: {path} does not exist"]
    out = []
    if not sha or sha256_file(full) != sha:
        out.append("PREREG_HASH: file differs from the recorded sha256 (edited after approval?)")
    txt = open(full, encoding="utf-8").read()
    if not _re.search(r"Status:\s*\**APPROVED\b", txt):
        out.append("PREREG_NOT_APPROVED: no 'Status: APPROVED' line")
    if not _re.search(r"Approved by:\s*Jacob\b", txt):
        out.append("PREREG_NOT_APPROVED: no 'Approved by: Jacob' line")
    m = _re.search(r"Approved \(UTC\):\s*(\d{4}-\d\d-\d\dT\d\d:\d\d(?::\d\d)?Z)", txt)
    if not m:
        out.append("PREREG_NO_TIMESTAMP: no 'Approved (UTC): YYYY-MM-DDTHH:MMZ' line")
    else:
        t = datetime.fromisoformat(m.group(1).replace("Z", "+00:00")).timestamp()
        if not first_data_ts or t >= first_data_ts:
            out.append("PREREG_AFTER_DATA: approval is not before the first data used")
    return out


def final_verdict(proposed, kind, failures, prereg="", prereg_sha256="", first_data_ts=0, root=None):
    """Caps a proposed verdict by what the evidence and design allow."""
    if proposed not in VERDICTS:
        raise ValueError(f"unknown verdict {proposed}")
    if any(f.startswith("MISSING_DATA") for f in failures):
        return "UNTESTED"
    if failures and proposed in ("PROMISING — UNCONFIRMED", "REPLICATED IN SIMULATION"):
        return "INCONCLUSIVE"
    if proposed == "REPLICATED IN SIMULATION" and (
            kind != "confirmatory" or prereg_failures(prereg, prereg_sha256, first_data_ts, root)):
        return "PROMISING — UNCONFIRMED"
    return proposed


def save(rec, out_dir):
    assert rec.permits_trading is False, "no verdict permits trading"
    assert rec.verdict in VERDICTS
    if rec.verdict == "REPLICATED IN SIMULATION":
        assert rec.kind == "confirmatory" and not prereg_failures(rec.prereg, rec.prereg_sha256, rec.first_data_ts), \
            "REPLICATED IN SIMULATION needs a valid approved preregistration"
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
