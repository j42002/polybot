"""Launch a Quant Lab study in a FRESH interpreter whose environment never contained credentials.

The parent builds an allowlisted environment (no keys, tokens, webhooks or secrets of any name) and starts
`python -I` with it; only then does the child import research code. Inside, the study still runs under
security.sandbox (no network, no broker imports, no subprocess, writes only to experiments/).
REQUIRED for official records: sandbox.require_launcher() refuses lab/quant/experiments writes from anything else.

  python lab/quant/run_study.py QL-0001 [out_dir]
"""
import json
import os
import re
import subprocess
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
STUDIES = {"QL-0001": "research.ql0001_calibration", "QL-0002": "research.ql0002_confirmatory"}
KEEP = ("PATH", "HOME", "LANG", "LC_ALL", "TZ", "SYSTEMROOT", "TEMP", "TMP", "TMPDIR", "VIRTUAL_ENV")
SECRET = re.compile(r"KEY|SECRET|TOKEN|PASSW|WEBHOOK|PRIVATE|CREDENTIAL|COOKIE|SESSION", re.I)


class CredentialsPresent(PermissionError):
    pass


def clean_env():
    env = {k: os.environ[k] for k in KEEP if k in os.environ and not SECRET.search(k)}
    env.update(PYTHONHASHSEED="0", PYTHONDONTWRITEBYTECODE="1", QUANT_LAB_LAUNCHER="1")
    return env


def launch(study, out_dir="", probe=False):
    if study not in STUDIES and not probe:
        raise KeyError(f"unknown study {study}")
    args = [sys.executable, "-I", os.path.abspath(__file__), "--child", "--probe" if probe else study, out_dir]
    return subprocess.run(args, env=clean_env(), capture_output=True, text=True, check=False)


def child(study, out_dir):
    leaked = sorted(k for k in os.environ if SECRET.search(k))
    if leaked:                                   # fail closed before importing any research module
        raise CredentialsPresent(f"credential-like variables present: {leaked}")
    if study == "--probe":
        print(json.dumps(sorted(os.environ)))
        return
    sys.path.insert(0, HERE)
    import importlib
    mod = importlib.import_module(STUDIES[study])
    rec, info = mod.run(out_dir=out_dir or None)
    if rec is None:                              # still collecting: progress counts only, no record written
        print(json.dumps({"record": None, "progress": info}))
        return
    print(json.dumps({"path": info, "verdict": rec.verdict, "version": rec.version}))


if __name__ == "__main__":
    if len(sys.argv) >= 3 and sys.argv[1] == "--child":
        child(sys.argv[2], sys.argv[3] if len(sys.argv) > 3 else "")
    else:
        r = launch(sys.argv[1], sys.argv[2] if len(sys.argv) > 2 else "")
        sys.stdout.write(r.stdout)
        sys.stderr.write(r.stderr)
        sys.exit(r.returncode)
