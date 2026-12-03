"""Fail-closed research sandbox for Polybot Quant Lab.

Inside `with sandbox(...)`:
- every outbound socket connection and DNS lookup raises NetworkBlocked;
- importing any broker / exchange / order / LLM-client package raises BrokerBlocked (and any already-imported
  copy is hidden for the duration);
- subprocess and os.system raise ProcessBlocked;
- opening a file for WRITING outside the allowed output folder raises WriteBlocked;
- reading a dataset is allowed only for paths listed in APPROVED_DATASETS (checked by `approved_path`).

- secret-looking environment variables (*KEY*, *SECRET*, *TOKEN*, *PASSWORD*, *WEBHOOK*, *PRIVATE*, *CREDENTIAL*)
  are removed for the duration, so research code runs credential-free;
- entry is refused unless every .py file under lab/quant matches the reviewed hashes in TRUSTED_CODE.json (no bypass).
Studies are started through lab/quant/run_study.py, which launches a fresh interpreter with a credential-free
environment BEFORE any research module is imported; the in-sandbox scrub is a second layer.

POLICY: this is an in-process GUARD, not OS-level isolation. It does not stop a determined attacker in the same
process (ctypes, re-imported C modules, etc.). It therefore runs ONLY trusted, reviewed code (the hash manifest),
with no credentials in the environment, on committed data. Upstream code that is not vendored is never run.
Production code never runs here.
"""
import hashlib
import json
import re
import builtins
import contextlib
import importlib.abc
import os
import socket
import subprocess
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
CODE_ROOT = ROOT          # fixed at import: the code manifest never follows a redirected data ROOT
LAB_OUT = os.path.join(ROOT, "lab", "quant", "experiments")

# Datasets the lab may read: existing committed Polybot records only (read-only). Anything else fails closed.
APPROVED_DATASETS = {
    "checkpoints": "data/checkpoints.csv",
    "results": "data/results.csv",
    "tickets": "data/tickets.csv",
    "maker15_orders": "data/maker15/orders.csv",
    "phase1_markets": "data/15m/markets.csv",
}

# BEGIN DENY-LIST (names below are BLOCKED, never used; tests/test_safety.py scans this file minus this block)
BLOCKED_MODULE_ROOTS = {
    # brokers / exchanges / order SDKs
    "ccxt", "alpaca", "alpaca_trade_api", "ib_insync", "ibapi", "futu", "tigeropen", "longport", "longbridge",
    "binance", "okx", "pybit", "MetaTrader5", "kiteconnect", "robin_stocks", "py_clob_client", "web3", "eth_account",
    "kalshi_python", "polymarket",
    # upstream framework packages that contain trading connectors or LLM agents
    "src", "vibe_trading", "langchain", "langchain_core", "langchain_openai", "langgraph", "openai", "anthropic",
    # network clients
    "requests", "httpx", "aiohttp", "urllib3", "websockets",
}
# END DENY-LIST

SECRET_ENV = re.compile(r"KEY|SECRET|TOKEN|PASSW|WEBHOOK|PRIVATE|CREDENTIAL|COOKIE|SESSION", re.I)
QUANT = os.path.join(CODE_ROOT, "lab", "quant")
TRUSTED = os.path.join(QUANT, "security", "TRUSTED_CODE.json")


class NetworkBlocked(PermissionError):
    pass


class BrokerBlocked(ImportError):
    pass


class ProcessBlocked(PermissionError):
    pass


class WriteBlocked(PermissionError):
    pass


class DataNotApproved(PermissionError):
    pass


class UntrustedCode(PermissionError):
    pass


def code_hashes():
    out = {}
    for d, dirs, fs in os.walk(QUANT):
        dirs[:] = [x for x in dirs if x != "__pycache__"]
        for f in fs:
            if f.endswith(".py"):
                p = os.path.join(d, f)
                out[os.path.relpath(p, CODE_ROOT).replace(os.sep, "/")] = hashlib.sha256(open(p, "rb").read()).hexdigest()
    return dict(sorted(out.items()))


def assert_trusted():
    try:
        reviewed = json.load(open(TRUSTED, encoding="utf-8"))["files"]
    except (OSError, ValueError, KeyError):
        raise UntrustedCode("TRUSTED_CODE.json missing or unreadable")
    now = code_hashes()
    bad = sorted(k for k in set(now) | set(reviewed) if now.get(k) != reviewed.get(k))
    if bad:
        raise UntrustedCode(f"code differs from the reviewed manifest: {bad}")


class _BlockFinder(importlib.abc.MetaPathFinder):
    def find_spec(self, name, path=None, target=None):
        if name.split(".")[0] in BLOCKED_MODULE_ROOTS:
            raise BrokerBlocked(f"import of '{name}' is not permitted in Quant Lab")
        return None


class LauncherRequired(PermissionError):
    pass


def launched():
    """True only inside lab/quant/run_study.py's child: isolated interpreter + launcher marker."""
    return os.environ.get("QUANT_LAB_LAUNCHER") == "1" and bool(sys.flags.isolated)


def require_launcher(out_dir):
    """Official records (lab/quant/experiments) may only be written by a study started via run_study.py."""
    if os.path.realpath(out_dir) == os.path.realpath(LAB_OUT) and not launched():
        raise LauncherRequired("official studies must be started with: python lab/quant/run_study.py <STUDY>")


def approved_path(key):
    if key not in APPROVED_DATASETS:
        raise DataNotApproved(f"dataset '{key}' is not on the Quant Lab allowlist")
    return os.path.join(ROOT, APPROVED_DATASETS[key])


def _deny(exc, msg):
    def f(*a, **k):
        raise exc(msg)
    return f


@contextlib.contextmanager
def sandbox(out_dir=LAB_OUT):
    assert_trusted()                     # no bypass: research code must match the reviewed manifest
    out_dir = os.path.realpath(out_dir)
    scrubbed = {k: os.environ.pop(k) for k in list(os.environ) if SECRET_ENV.search(k)}
    saved = {
        "connect": socket.socket.connect, "connect_ex": socket.socket.connect_ex,
        "create_connection": socket.create_connection, "getaddrinfo": socket.getaddrinfo,
        "popen": subprocess.Popen, "run": subprocess.run, "call": subprocess.call,
        "check_output": subprocess.check_output, "system": os.system, "open": builtins.open,
    }
    hidden = {n: m for n, m in sys.modules.items() if n.split(".")[0] in BLOCKED_MODULE_ROOTS}
    finder = _BlockFinder()

    def guarded_open(file, mode="r", *a, **k):
        if any(c in mode for c in "wax+") and isinstance(file, (str, bytes, os.PathLike)):
            p = os.path.realpath(os.fsdecode(file))
            if not (p == out_dir or p.startswith(out_dir + os.sep)):
                raise WriteBlocked(f"write outside {out_dir} refused: {p}")
        return saved["open"](file, mode, *a, **k)

    try:
        for n in hidden:
            sys.modules.pop(n, None)
        sys.meta_path.insert(0, finder)
        socket.socket.connect = _deny(NetworkBlocked, "network connect refused in Quant Lab")
        socket.socket.connect_ex = _deny(NetworkBlocked, "network connect refused in Quant Lab")
        socket.create_connection = _deny(NetworkBlocked, "network connect refused in Quant Lab")
        socket.getaddrinfo = _deny(NetworkBlocked, "DNS lookup refused in Quant Lab")
        for k in ("Popen", "run", "call", "check_output"):
            setattr(subprocess, k, _deny(ProcessBlocked, "subprocess refused in Quant Lab"))
        os.system = _deny(ProcessBlocked, "os.system refused in Quant Lab")
        builtins.open = guarded_open
        yield out_dir
    finally:
        builtins.open = saved["open"]
        os.environ.update(scrubbed)
        os.system = saved["system"]
        subprocess.Popen, subprocess.run = saved["popen"], saved["run"]
        subprocess.call, subprocess.check_output = saved["call"], saved["check_output"]
        socket.socket.connect, socket.socket.connect_ex = saved["connect"], saved["connect_ex"]
        socket.create_connection, socket.getaddrinfo = saved["create_connection"], saved["getaddrinfo"]
        if finder in sys.meta_path:
            sys.meta_path.remove(finder)
        sys.modules.update(hidden)
