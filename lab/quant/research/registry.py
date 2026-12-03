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


class VerdictNotAllowed(ValueError):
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
    prereg_approval: dict = field(default_factory=dict)   # evidence from verify_approval_commit(), gathered before the sandbox
    vendor: dict = field(default_factory=dict)
    created_utc: str = ""
    permits_trading: bool = False     # always False; asserted on save

    def to_json(self):
        return json.dumps(asdict(self), indent=1, sort_keys=True, ensure_ascii=False, default=str)


# Code and dependency files whose content at the approval commit must equal the code actually running.
ANALYSIS_FILES = (
    "lab/quant/research/ql0002_confirmatory.py", "lab/quant/research/ql0001_calibration.py",
    "lab/quant/research/registry.py", "lab/quant/adapters/polybot_binary.py", "lab/quant/validation/integrity.py",
    "lab/quant/security/sandbox.py", "lab/quant/run_study.py",
    "lab/quant/vendor/vibe_trading/crossvalidation.py", "lab/quant/vendor/vibe_trading/multipletesting.py",
    "lab/quant/requirements.txt",
)
OWNER_TRAILER = "Owner-Approved-By: Jacob"
CONFIRM_TRAILER = "Owner-Confirmation:"


def verify_approval_commit(path, root=None, code_root=None, pinned=None):
    """Evidence that the prereg file was approved in ONE owner-confirmed commit and never edited afterwards.
    Uses git (call it BEFORE entering the sandbox). Returns a dict; raises nothing (missing evidence -> fields empty).

    Rule: exactly one commit ever touched the canonical prereg path; its message carries the trailers
    'Owner-Approved-By: Jacob' and 'Owner-Confirmation: <where/when Jacob confirmed directly>'.
    Residual gap (documented): this attests identity, it does not prove it cryptographically; signed commits
    would close that and are an owner decision."""
    root = root or ROOT
    code_root = code_root or ROOT
    pinned = ANALYSIS_FILES if pinned is None else pinned
    ev = {"path": path, "commit": "", "committed_ts": 0, "blob_sha256": "", "trailers_ok": False, "touches": 0,
          "pins_checked": False, "code_mismatch": [], "deps_mismatch": []}
    try:
        log = subprocess.check_output(["git", "-C", root, "log", "--format=%H%x1f%ct%x1f%B%x1e", "--", path],
                                      text=True, stderr=subprocess.DEVNULL)
        commits = [c.strip("\n") for c in log.split("\x1e") if c.strip()]
        ev["touches"] = len(commits)
        if len(commits) != 1:
            return ev
        h, ct, msg = commits[0].split("\x1f", 2)
        blob = subprocess.check_output(["git", "-C", root, "show", f"{h}:{path}"], stderr=subprocess.DEVNULL)
        ev.update(commit=h, committed_ts=int(ct), blob_sha256=hashlib.sha256(blob).hexdigest(),
                  trailers_ok=OWNER_TRAILER in msg and CONFIRM_TRAILER in msg)
        # Pin: every analysis/dependency file at the approval commit must equal the file that will run now.
        reqs = b""
        for f in pinned:
            try:
                committed = subprocess.check_output(["git", "-C", root, "show", f"{h}:{f}"], stderr=subprocess.DEVNULL)
            except subprocess.CalledProcessError:
                ev["code_mismatch"].append(f"{f} (absent at approval commit)")
                continue
            here = os.path.join(code_root, f)
            if not os.path.isfile(here) or open(here, "rb").read() != committed:
                ev["code_mismatch"].append(f)
            if f.endswith("requirements.txt"):
                reqs = committed
        from importlib import metadata
        for line in reqs.decode("utf-8", "replace").splitlines():
            if "==" in line and not line.strip().startswith("#"):
                name, want = [x.strip() for x in line.split("==", 1)]
                try:
                    have = metadata.version(name)
                except metadata.PackageNotFoundError:
                    have = None
                if have != want:
                    ev["deps_mismatch"].append(f"{name}: pinned {want}, installed {have}")
        if not reqs:
            ev["deps_mismatch"].append("no requirements.txt at the approval commit")
        ev["pins_checked"] = True
    except Exception:
        pass
    return ev


def prereg_failures(path, sha, first_data_ts, root=None, exp_id=None, approval=None):
    """A prereg counts only if ALL hold:
    - canonical path lab/quant/prereg/<EXP_ID>.md (not a draft, not elsewhere);
    - the file exists and matches the recorded sha256;
    - it states 'Status: APPROVED', 'Approved by: Jacob' and 'Approved (UTC): <ISO time>';
    - approval evidence: exactly one commit touched it, with the owner trailers, and that commit's copy has the
      same sha256 (never edited after approval);
    - the approval time and the commit time are both before the first data used;
    - the approval commit pins the analysis: every ANALYSIS_FILES entry there equals the running code, and the
      installed packages equal its requirements.txt pins."""
    import re as _re
    root = root or ROOT
    if not path:
        return ["PREREG_MISSING: no preregistration path"]
    norm = path.replace("\\", "/")
    canonical = f"lab/quant/prereg/{exp_id}.md" if exp_id else None
    if canonical and norm != canonical:
        return [f"PREREG_LOCATION: {path} is not the canonical {canonical}"]
    if not norm.startswith("lab/quant/prereg/") or "DRAFT" in os.path.basename(norm).upper():
        return [f"PREREG_LOCATION: {path} is not an approved prereg path"]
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
    ap = approval or {}
    if not ap.get("commit"):
        out.append("PREREG_NO_APPROVAL_COMMIT: no single owner-confirmed commit for this file")
    else:
        if not ap.get("trailers_ok"):
            out.append("PREREG_NO_OWNER_TRAILER: approval commit lacks Owner-Approved-By/Owner-Confirmation")
        if ap.get("blob_sha256") != sha:
            out.append("PREREG_CHANGED_SINCE_APPROVAL: committed copy differs from the recorded sha256")
        if not first_data_ts or ap.get("committed_ts", 0) >= first_data_ts:
            out.append("PREREG_COMMIT_AFTER_DATA: approval commit is not before the first data used")
        if not ap.get("pins_checked"):
            out.append("PREREG_CODE_NOT_PINNED: analysis code was not compared with the approval commit")
        if ap.get("code_mismatch"):
            out.append(f"PREREG_CODE_CHANGED: analysis code differs from the approval commit: {ap['code_mismatch']}")
        if ap.get("deps_mismatch"):
            out.append(f"PREREG_DEPS_MISMATCH: {ap['deps_mismatch']}")
    return out


def final_verdict(proposed, kind, failures, prereg="", prereg_sha256="", first_data_ts=0, root=None,
                  exp_id=None, approval=None):
    """Caps a proposed verdict by what the evidence and design allow.
    Any integrity failure caps every directional verdict (PROMISING, REPLICATED, REFUTED) at INCONCLUSIVE."""
    if proposed not in VERDICTS:
        raise ValueError(f"unknown verdict {proposed}")
    if any(f.startswith("MISSING_DATA") for f in failures):
        return "UNTESTED"
    if failures and proposed in ("PROMISING — UNCONFIRMED", "REPLICATED IN SIMULATION", "REFUTED"):
        return "INCONCLUSIVE"
    if proposed == "REPLICATED IN SIMULATION" and (
            kind != "confirmatory" or prereg_failures(prereg, prereg_sha256, first_data_ts, root, exp_id, approval)):
        return "PROMISING — UNCONFIRMED"
    return proposed


def save(rec, out_dir, root=None):
    from security.sandbox import require_launcher
    require_launcher(out_dir)                    # official records (lab/quant/experiments) only via run_study.py
    assert rec.permits_trading is False, "no verdict permits trading"
    assert rec.verdict in VERDICTS
    fails = (rec.integrity or {}).get("failures", [])
    allowed = final_verdict(rec.verdict, rec.kind, fails, rec.prereg, rec.prereg_sha256, rec.first_data_ts,
                            root=root, exp_id=rec.id, approval=rec.prereg_approval)
    if allowed != rec.verdict:
        raise VerdictNotAllowed(f"verdict {rec.verdict!r} is not allowed by the evidence (max {allowed!r}); failures: {fails}")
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
