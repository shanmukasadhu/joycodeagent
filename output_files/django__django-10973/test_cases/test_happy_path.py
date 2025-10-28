"""
Happy path validation for PostgreSQL DatabaseClient.runshell_db.

Goal:
- Ensure basic argument construction works and a client process would be invoked
  without actually spawning psql.
- This test must pass on both the original and fixed code paths.

Strategy:
- Monkeypatch both subprocess.check_call and subprocess.run to capture args.
- Provide connection params without a password to keep behavior identical across
  implementations.
"""

import signal
import subprocess

from django.db.backends.postgresql.client import DatabaseClient


def test_basic_invocation_builds_correct_args(monkeypatch):
    captured = {"which": None, "args": None}

    def fake_check_call(args, **kwargs):
        captured["which"] = "check_call"
        captured["args"] = list(args)
        return 0

    class Result:
        returncode = 0

    def fake_run(args, check=None, env=None, **kwargs):
        captured["which"] = "run"
        captured["args"] = list(args)
        return Result()

    # Patch both entry points; whichever is used will be captured.
    monkeypatch.setattr(subprocess, "check_call", fake_check_call)
    monkeypatch.setattr(subprocess, "run", fake_run)
    # Avoid modifying real signal handlers during test.
    monkeypatch.setattr(signal, "signal", lambda *a, **k: None)

    params = {
        "host": "db.internal",
        "port": 6543,
        "database": "sampledb",
        "user": "alice",
        # No password here to keep behavior consistent across versions
    }

    print("Invoking DatabaseClient.runshell_db (happy path)...")
    DatabaseClient.runshell_db(params)

    assert captured["args"], "Expected subprocess to be invoked with arguments"
    args = captured["args"]
    # First token is the executable name
    assert args[0] == DatabaseClient.executable_name
    # Ensure flags and values are present
    assert "-U" in args and "alice" in args
    assert "-h" in args and "db.internal" in args
    assert "-p" in args and "6543" in args
    assert args[-1] == "sampledb"

    print(f"PASS: {captured['which']} called with args: {args}")
