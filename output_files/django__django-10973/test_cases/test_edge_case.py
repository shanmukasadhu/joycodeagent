"""
Edge case validation for PostgreSQL DatabaseClient.runshell_db.

Goal:
- Provide connection parameters with an empty password so that no password
  helper mechanism is needed (neither PGPASSFILE nor PGPASSWORD).
- Ensure arguments are constructed and subprocess is invoked, without asserting
  which subprocess function is used.
- Must pass on both original and fixed implementations.
"""

import os
import signal
import subprocess

from django.db.backends.postgresql.client import DatabaseClient


def test_no_password_does_not_set_pgpassword_or_pgpassfile(monkeypatch):
    captured = {"called": False, "which": None, "env": None}

    class Result:
        returncode = 0

    def fake_run(args, check=None, env=None, **kwargs):
        captured["called"] = True
        captured["which"] = "run"
        captured["env"] = dict(env or {})
        return Result()

    def fake_check_call(args, **kwargs):
        captured["called"] = True
        captured["which"] = "check_call"
        return 0

    monkeypatch.setattr(subprocess, "run", fake_run)
    monkeypatch.setattr(subprocess, "check_call", fake_check_call)
    monkeypatch.setattr(signal, "signal", lambda *a, **k: None)

    # Ensure surrounding env is clean for the test
    os.environ.pop("PGPASSWORD", None)
    os.environ.pop("PGPASSFILE", None)

    params = {
        "host": "127.0.0.1",
        "port": 5432,
        "database": "edge",
        "user": "bob",
        "password": "",  # empty password should not trigger any password handling
    }

    print("Invoking DatabaseClient.runshell_db (edge case, empty password)...")
    DatabaseClient.runshell_db(params)

    assert captured["called"], "Expected subprocess to be invoked"

    # If subprocess.run was used with an env, ensure PGPASSWORD not present.
    if captured["which"] == "run" and captured["env"] is not None:
        assert "PGPASSWORD" not in captured["env"], "PGPASSWORD should not be set for empty password"

    # After call returns, ensure no lingering password-related env vars.
    assert "PGPASSWORD" not in os.environ, "PGPASSWORD must not leak into process env"
    assert "PGPASSFILE" not in os.environ, "PGPASSFILE must not be left set after call"

    print("PASS: Edge case with empty password behaved correctly.")
