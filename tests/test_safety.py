"""Safety boundaries that must hold on every commit: no secrets, no order path, no wallet, no geoblock bypass,
live execution disabled. Scans the repo's own code and data (vault excluded: derived copies)."""
import os
import re
import sys

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path[:0] = [ROOT, os.path.join(ROOT, "lab", "strategy12")]
import team_checks  # noqa: E402

SKIP_DIRS = {".git", "vault", "__pycache__", "assets", "node_modules"}
TEXT = (".py", ".yml", ".yaml", ".md", ".json", ".jsonl", ".csv", ".txt", ".ps1", ".xml")


def files():
    for d, dirs, fs in os.walk(ROOT):
        dirs[:] = [x for x in dirs if x not in SKIP_DIRS]
        for f in fs:
            if f.endswith(TEXT):
                yield os.path.join(d, f)


def code_files():
    return [p for p in files() if p.endswith((".py", ".yml", ".yaml")) and "/tests/" not in p]


def read(p):
    return open(p, encoding="utf-8", errors="ignore").read()


def test_no_secrets_in_repo():
    hits = [(os.path.relpath(p, ROOT), why) for p in files() for pat, why in team_checks.SECRET_PATTERNS if re.search(pat, read(p))]
    assert not hits, hits


def test_no_order_code_path():
    hits = [(os.path.relpath(p, ROOT), pat) for p in code_files() if not p.endswith("team_checks.py")   # holds the patterns
            for pat in team_checks.ORDER_PATTERNS if re.search(pat, read(p), re.I)]
    assert not hits, hits


def test_only_known_post_targets():
    """Every HTTP POST in code goes to a webhook, GitHub, or Gemini: never a trading host."""
    trading = re.compile(r"\.(post|put|delete)\([^)\n]*(polymarket|kalshi|clob|/orders?)", re.I)
    hits = [os.path.relpath(p, ROOT) for p in code_files() if trading.search(read(p))]
    assert not hits, hits


SANDBOX_FILE = os.path.join(ROOT, "lab", "quant", "security", "sandbox.py")


def scan_body(p, sandbox_file=SANDBOX_FILE):
    """Exemption applies to ONE file (the sandbox) and ONE block, and only if that block is exactly a single
    `BLOCKED_MODULE_ROOTS = {<string literals>}` assignment. Any other file is scanned whole, marker or not."""
    import ast
    t = read(p)
    if os.path.abspath(p) != os.path.abspath(sandbox_file):
        return t
    assert t.count("# BEGIN DENY-LIST") == 1 and t.count("# END DENY-LIST") == 1, "deny-list markers must appear once"
    a_, b_ = t.index("# BEGIN DENY-LIST"), t.index("# END DENY-LIST")
    block = ast.parse(t[a_:b_])
    assert len(block.body) == 1 and isinstance(block.body[0], ast.Assign), "deny-list block must be one assignment"
    node = block.body[0]
    assert [x.id for x in node.targets] == ["BLOCKED_MODULE_ROOTS"] and isinstance(node.value, ast.Set)
    assert all(isinstance(e, ast.Constant) and isinstance(e.value, str) for e in node.value.elts), "names only"
    return t[:a_] + t[b_:]


def test_deny_list_exemption_is_exact(tmp_path):
    other = tmp_path / "x.py"
    other.write_text('# BEGIN DENY-LIST\nBLOCKED_MODULE_ROOTS = {"web3"}\n# END DENY-LIST\n')
    assert "web3" in scan_body(str(other))                          # marker in another file: no exemption
    fake = tmp_path / "sandbox.py"
    fake.write_text('# BEGIN DENY-LIST\nBLOCKED_MODULE_ROOTS = {"web3"}\nimport web3\n# END DENY-LIST\n')
    import pytest
    with pytest.raises(AssertionError):                              # extra code inside the block is refused
        scan_body(str(fake), sandbox_file=str(fake))
    assert "web3" not in scan_body(SANDBOX_FILE)


def test_no_wallet_or_private_key_handling_outside_dormant_read_only_watcher():
    pat = re.compile(r"private_key|eth_account|web3|mnemonic|seed_phrase|Ed25519PrivateKey", re.I)

    hits = [os.path.relpath(p, ROOT) for p in code_files() if pat.search(scan_body(p))]
    assert hits in ([], ["account_watch.py"]), hits
    assert "def get" in read(os.path.join(ROOT, "account_watch.py")) or "session.get" in read(os.path.join(ROOT, "account_watch.py"))
    for wf in os.listdir(os.path.join(ROOT, ".github", "workflows")):
        assert "ACCOUNT_WATCH" not in read(os.path.join(ROOT, ".github", "workflows", wf)), wf   # watcher stays OFF
        assert "POLYMARKET_SECRET_KEY" not in read(os.path.join(ROOT, ".github", "workflows", wf)), wf


def test_no_geoblock_bypass():
    pat = re.compile(r"\b(vpn|socks5|tor\b|proxy_rotat|residential proxy|x-forwarded-for)", re.I)
    hits = [os.path.relpath(p, ROOT) for p in code_files() if pat.search(read(p))]
    assert not hits, hits


def test_no_paid_ai_keys_used():
    pat = re.compile(r"OPENAI_API_KEY|ANTHROPIC_API_KEY|api\.openai\.com|api\.anthropic\.com")
    hits = [os.path.relpath(p, ROOT) for p in code_files() if pat.search(read(p)) and not p.endswith("team_checks.py")]
    assert not hits, hits


def test_live_execution_disabled():
    import harness
    assert harness.LIVE_EXECUTION is False
    status = os.path.join(ROOT, "data", "system", "status.json")
    if os.path.exists(status):
        import json
        assert json.load(open(status))["live_execution"] == "DISABLED"
