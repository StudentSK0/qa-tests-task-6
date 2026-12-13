"""Run ordered quality gates and keep unmodified stdout/stderr/exit codes."""

import argparse
import json
import os
import platform
import shlex
import subprocess
import sys
from dataclasses import asdict, dataclass
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
MANDATORY = [
    (
        "black",
        [
            "black",
            "--check",
            "--diff",
            "src",
            "tests",
            "scripts",
            "vulture_whitelist.py",
        ],
    ),
    ("flake8", ["flake8", "src", "--extend-ignore=CCR001"]),
    (
        "complexity",
        ["flake8", "src", "--select=CCR001", "--max-cognitive-complexity=7"],
    ),
    ("pyrefly", ["pyrefly", "check", "--config", "pyrefly.toml"]),
    ("vulture", ["vulture", "src/", "vulture_whitelist.py"]),
    ("bandit", ["bandit", "-r", "src"]),
    ("pytest", ["pytest"]),
]
# Raw diagnostic scans: findings in pytest assertions/mocks are reviewed in REPORT.md.
SUPPLEMENTAL = [
    ("vulture-tests", ["vulture", "tests/"]),
    ("bandit-tests", ["bandit", "-r", "tests/"]),
]


@dataclass
class Result:
    name: str
    command: list[str]
    required: bool
    exit_code: int
    stdout: str
    stderr: str


def run_check(name: str, command: list[str], required: bool) -> Result:
    env = dict(os.environ)
    env["PATH"] = str(Path(sys.executable).parent) + os.pathsep + env["PATH"]
    env["NO_COLOR"] = "1"
    try:
        completed = subprocess.run(
            command,
            cwd=ROOT,
            env=env,
            capture_output=True,
            text=True,
            timeout=300,
            check=False,
        )
        return Result(
            name,
            command,
            required,
            completed.returncode,
            completed.stdout,
            completed.stderr,
        )
    except subprocess.TimeoutExpired as exc:
        stdout = exc.stdout or b""
        stderr = exc.stderr or b""
        return Result(
            name,
            command,
            required,
            124,
            stdout.decode(errors="replace") if isinstance(stdout, bytes) else stdout,
            (stderr.decode(errors="replace") if isinstance(stderr, bytes) else stderr)
            + "\nCommand timed out after 300 seconds.\n",
        )
    except OSError as exc:
        return Result(name, command, required, 127, "", str(exc))


def exit_status(results: list[Result]) -> int:
    return int(any(result.required and result.exit_code != 0 for result in results))


def code_block(value: str) -> str:
    fence = "````"
    while fence in value:
        fence += "`"
    return f"{fence}text\n{value}\n{fence}\n"


def write_report(output: Path, results: list[Result], started: str) -> None:
    output.mkdir(parents=True, exist_ok=True)
    sections = [
        "# Static analysis and tests\n",
        f"Started (UTC): {started}\n\nPython: {platform.python_version()}\n",
        "Seven mandatory commands run sequentially in the listed order. "
        "Any nonzero mandatory exit code fails the runner. "
        "Additional raw scans of tests are diagnostic; see REPORT.md for triage.\n",
        "| Check | Required | Exit code |\n|---|---|---|",
    ]
    for result in results:
        sections.append(f"| {result.name} | {result.required} | {result.exit_code} |")
    for result in results:
        sections.extend(
            [
                f"\n## {result.name}\n",
                f"Command: `{shlex.join(result.command)}`\n",
                f"Exit code: **{result.exit_code}**\n",
                "### stdout\n",
                code_block(result.stdout),
                "### stderr\n",
                code_block(result.stderr),
            ]
        )
        (output / f"{result.name}.stdout.txt").write_text(result.stdout)
        (output / f"{result.name}.stderr.txt").write_text(result.stderr)
    (output / "checks.md").write_text("\n".join(sections))
    (output / "results.json").write_text(
        json.dumps([asdict(result) for result in results], indent=2)
    )


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--output", type=Path, default=ROOT / "reports/after")
    args = parser.parse_args()
    started = datetime.now(timezone.utc).isoformat()
    results = []
    for required, checks in ((True, MANDATORY), (False, SUPPLEMENTAL)):
        for name, command in checks:
            result = run_check(name, command, required)
            results.append(result)
            write_report(args.output, results, started)
            print(f"{name}: exit {result.exit_code} (required={required})", flush=True)
    return exit_status(results)


if __name__ == "__main__":
    raise SystemExit(main())
