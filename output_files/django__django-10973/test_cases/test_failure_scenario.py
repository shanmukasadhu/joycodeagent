"""
Validate the reported issue for the PostgreSQL DatabaseClient runshell.

Failure scenario:
- Original code uses subprocess.check_call and a temporary .pgpass file
  (via PGPASSFILE) to pass the password to psql.
- The proposed fix switches to subprocess.run and passes the password via the
  PGPASSWORD environment variable directly to the subprocess, which is more
  reliable and simpler.

This test enforces the new behavior by asserting that:
1) subprocess.run is used (not subprocess.check_call), and
2) PGPASSWORD is included in the environment passed to the subprocess or
   present in the process environment at the time of the call.

Result expectations:
- MUST FAIL on original code (which still uses check_call and no env override).
- MUST PASS on fixed code implementing subprocess.run with env containing PGPASSWORD.
"""

import os
import signal
import subprocess

import pytest

from django.db.backends.postgresql.client import DatabaseClient


def test_uses_subprocess_run_with_pgpassword(monkeypatch):
    """Reproduce and enforce the fix: ensure subprocess.run and PGPASSWORD are used.

    On the original implementation, this test fails because:
    - subprocess.check_call is invoked instead of subprocess.run, and
    - No PGPASSWORD is propagated to the subprocess environment.
    """

    captured = {}

    def fake_run(args, check=None, env=None, **kwargs):
        captured["called"] = True
        captured["args"] = list(args)
        captured["env"] = dict(env or {})
        # Snapshot the process environment as seen by the child at call time.
        captured["os_env_pgpassword"] = os.environ.get("PGPASSWORD")

        class Result:
            returncode = 0

        return Result()

    def fail_if_check_call_used(*args, **kwargs):
        raise AssertionError(
            "subprocess.check_call should not be used; expected subprocess.run with PGPASSWORD in env"
        )

    # Patch subprocess to capture calls and avoid actually running psql.
    monkeypatch.setattr(subprocess, "run", fake_run)
    monkeypatch.setattr(subprocess, "check_call", fail_if_check_call_used)
    # Avoid altering real SIGINT handling during the test.
    monkeypatch.setattr(signal, "signal", lambda *a, **k: None)

    conn_params = {
        "host": "localhost",
        "port": 5432,
        "database": "mydb",
        "user": "myuser",
        # Include characters that are problematic for .pgpass and prove env passing works
        "password": r"p@ss:word\with\slashes",
    }

    print("Running DatabaseClient.runshell_db with password; expecting subprocess.run + PGPASSWORD...")
    DatabaseClient.runshell_db(conn_params)

    # Ensure subprocess.run was called.
    assert captured.get("called"), "Expected subprocess.run to be called."

    # Ensure PGPASSWORD is provided to the child process via env param or inherited env.
    env = captured.get("env") or {}
    os_env_pw = captured.get("os_env_pgpassword")
    assert (
        ("PGPASSWORD" in env and env["PGPASSWORD"] == conn_params["password"]) or
        (os_env_pw == conn_params["password"]) 
    ), "PGPASSWORD must be provided to the subprocess environment."

    args = captured.get("args") or []
    # Validate that basic arguments are correctly passed to psql
    assert args[:1] == [DatabaseClient.executable_name]
    # Order should be: psql -U user -h host -p port dbname
    assert "-U" in args and "myuser" in args
    assert "-h" in args and "localhost" in args
    assert "-p" in args and "5432" in args
    assert args[-1] == "mydb"

    print("PASS: subprocess.run used with PGPASSWORD in environment.")
