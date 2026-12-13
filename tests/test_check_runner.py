"""The report runner must never turn a mandatory failure into success."""

import importlib.util
import subprocess
import sys
from pathlib import Path

import pytest

SPEC = importlib.util.spec_from_file_location(
    "task6_checks", Path(__file__).resolve().parents[1] / "scripts/run_checks.py"
)
runner = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = runner
SPEC.loader.exec_module(runner)


@pytest.mark.parametrize("failed_index", range(7))
def test_every_mandatory_failure_fails_run(failed_index):
    results = [
        runner.Result(name, command, True, 1 if i == failed_index else 0, "", "")
        for i, (name, command) in enumerate(runner.MANDATORY)
    ]
    assert runner.exit_status(results) == 1


def test_required_order():
    assert [name for name, _ in runner.MANDATORY] == [
        "black",
        "flake8",
        "complexity",
        "pyrefly",
        "vulture",
        "bandit",
        "pytest",
    ]


def test_capture_and_report_preserve_failure(monkeypatch, tmp_path):
    def fake_run(command, **kwargs):
        return subprocess.CompletedProcess(
            command, 7, "stdout evidence\n", "stderr evidence\n"
        )

    monkeypatch.setattr(runner.subprocess, "run", fake_run)
    result = runner.run_check("failure", ["fake-tool"], True)
    runner.write_report(tmp_path, [result], "test-time")
    assert result.exit_code == 7
    assert (tmp_path / "failure.stdout.txt").read_text() == "stdout evidence\n"
    assert (tmp_path / "failure.stderr.txt").read_text() == "stderr evidence\n"
    assert "Exit code: **7**" in (tmp_path / "checks.md").read_text()
    assert runner.exit_status([result]) == 1


def test_missing_command_is_failure():
    result = runner.run_check("missing", ["/no-such-task6-program"], True)
    assert result.exit_code == 127
    assert runner.exit_status([result]) == 1


def test_timeout_is_failure(monkeypatch):
    def timed_out(*args, **kwargs):
        raise subprocess.TimeoutExpired(
            "tool", 300, output=b"partial out", stderr=b"partial err"
        )

    monkeypatch.setattr(runner.subprocess, "run", timed_out)
    result = runner.run_check("timeout", ["tool"], True)
    assert result.exit_code == 124
    assert result.stdout == "partial out"
    assert result.stderr.startswith("partial err")
    assert runner.exit_status([result]) == 1
