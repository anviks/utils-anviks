#!/usr/bin/env -S uv run --script
# /// script
# requires-python = ">=3.10"
# dependencies = ["setuptools"]
# ///
"""Coverage for the whole package, C extension and Python modules alike.

The C half needs a gcov-instrumented build, the Python half comes via pytest-cov.
Both land in ./coverage as lcov files that VS Code's Coverage Gutters picks up.
The instrumented .so replaces the one the editable install points at,
so the clean build is always restored on exit.

Usage: scripts/coverage.py [pytest args...]

Arguments are passed to pytest unchanged. For example:

    scripts/coverage.py                           runs the whole suite
    scripts/coverage.py tests/cell/test_leaks.py  runs just that file
    scripts/coverage.py -k "hash or rep"          rust test_hash and test_repr
"""

from __future__ import annotations

import os
import shutil
import subprocess
import sys
import warnings
from collections.abc import Generator, Sequence
from contextlib import contextmanager
from pathlib import Path

import setuptools

ROOT = Path(__file__).resolve().parent.parent
PYTHON = ROOT / ".venv" / "bin" / "python"
BUILD_TEMP = ROOT / "build" / "coverage"
OUT = ROOT / "coverage"
COVERAGE_CFLAGS = "--coverage -O0 -g -Wno-cpp"


@contextmanager
def environment(**overrides: str) -> Generator[None]:
    """Apply env vars for the block, then put them back."""
    saved = {key: os.environ.get(key) for key in overrides}
    os.environ.update(overrides)
    try:
        yield
    finally:
        for key, value in saved.items():
            if value is None:
                os.environ.pop(key, None)
            else:
                os.environ[key] = value


def step(message: str) -> None:
    print(f"==> {message}")


def run(command: Sequence[str], *, capture_stdout: bool = True) -> None:
    result = subprocess.run(
        command,
        check=False,
        text=True,
        stdout=subprocess.PIPE if capture_stdout else None,
        stderr=subprocess.PIPE,
    )
    if result.returncode:
        sys.stderr.write((result.stdout or "") + (result.stderr or ""))
        raise SystemExit(result.returncode)


def gcovr_command() -> list[str]:
    found = shutil.which("gcovr")
    return [found] if found else ["nix", "run", "nixpkgs#gcovr", "--"]


def build_instrumented() -> None:
    """Compile the extension in place, instrumented, via setuptools.

    Not uv: it compiles in a temporary directory it then deletes, taking the
    .gcno notes with it.
    """
    shutil.rmtree(BUILD_TEMP, ignore_errors=True)
    for stale in ROOT.glob("build/lib.*"):
        shutil.rmtree(stale, ignore_errors=True)
    for stale in (ROOT / "src" / "utils_anviks").glob("*.so"):
        stale.unlink()

    build_ext = [
        "-q",
        "build_ext",
        "--inplace",
        "--force",
        "--build-temp",
        str(BUILD_TEMP),
    ]

    with (
        environment(CFLAGS=COVERAGE_CFLAGS, LDFLAGS="--coverage"),
        warnings.catch_warnings(),
    ):
        warnings.simplefilter("ignore")
        setuptools.setup(script_name="setup.py", script_args=build_ext)


def run_tests(pytest_args: list[str]) -> None:
    # Not `uv run`: it would resync and clobber the instrumented .so
    coverage = [
        "--cov=utils_anviks",
        "--cov-report=term-missing",
        f"--cov-report=lcov:{OUT / 'python' / 'lcov.info'}",
    ]
    subprocess.run(
        [str(PYTHON), "-m", "pytest", "-q", *coverage, *pytest_args], check=False
    )


def write_report() -> None:
    html = OUT / "html" / "index.html"
    html.parent.mkdir(parents=True, exist_ok=True)
    c = OUT / "c" / "lcov.info"  # for Coverage Gutters
    c.parent.mkdir(exist_ok=True)

    command = [
        *gcovr_command(),
        "--root",
        ".",
        "--filter",
        "src/utils_anviks/",
        "--txt",
        "--lcov",
        str(c),
        "--html-details",
        str(html),
    ]

    run(command, capture_stdout=False)


def restore_clean_build(*, report_failure: bool) -> None:
    """Reinstall the uninstrumented .so"""
    result = subprocess.run(
        ["uv", "sync", "--reinstall-package", "utils-anviks"],
        check=False,
        text=True,
        capture_output=True,
    )
    if not result.returncode:
        return
    print("==> clean build NOT restored", file=sys.stderr)
    if report_failure:
        sys.stderr.write(result.stdout + result.stderr)


def main(argv: list[str]) -> None:
    if argv and argv[0] in ("-h", "--help"):
        print(__doc__)
        return

    os.chdir(ROOT)  # setuptools reads ./pyproject.toml and writes relative paths

    try:
        step("Building instrumented extension")
        build_instrumented()

        step("Running tests")
        run_tests(argv)

        step("Generating report")
        write_report()
    except BaseException:
        # Show only the causing failure
        restore_clean_build(report_failure=False)
        raise
    else:
        restore_clean_build(report_failure=True)

    step(f"{OUT} written -- Coverage Gutters: 'Watch' in the status bar")


if __name__ == "__main__":
    main(sys.argv[1:])
