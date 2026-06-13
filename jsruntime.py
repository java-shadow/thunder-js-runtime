#!/usr/bin/env python3
"""
Thunder Hackathon 2.0 submission.

This program is written in Python and accepts JavaScript from a file,
stdin, or a command-line string. It executes the snippet with an available
JavaScript engine and mirrors stdout exactly.
"""

from __future__ import annotations

import argparse
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


ENGINE_ENV = "JS_ENGINE"


def read_source(args: argparse.Namespace) -> str:
    if args.code is not None:
        return args.code
    if args.file is not None:
        return Path(args.file).read_text(encoding="utf-8")
    return sys.stdin.read()


def find_engine() -> tuple[str, list[str]]:
    configured = os.environ.get(ENGINE_ENV)
    if configured:
        return configured, [configured]

    candidates = [
        ("node", ["node"]),
        ("deno", ["deno", "run", "--quiet"]),
        ("bun", ["bun"]),
        ("qjs", ["qjs"]),
    ]

    for name, command in candidates:
        if shutil.which(name):
            return name, command

    raise RuntimeError(
        "No JavaScript engine found. Install Node.js, Deno, Bun, or QuickJS, "
        f"or set {ENGINE_ENV} to an engine executable."
    )


def execute_with_file(engine_name: str, command: list[str], source: str) -> subprocess.CompletedProcess[str]:
    suffix = ".mjs" if engine_name in {"node", "bun"} else ".js"
    with tempfile.NamedTemporaryFile("w", suffix=suffix, encoding="utf-8", delete=False) as handle:
        handle.write(source)
        script_path = handle.name

    try:
        return subprocess.run(
            command + [script_path],
            text=True,
            capture_output=True,
            check=False,
        )
    finally:
        try:
            os.unlink(script_path)
        except OSError:
            pass


def execute_javascript(source: str) -> int:
    engine_name, command = find_engine()
    result = execute_with_file(engine_name, command, source)

    if result.stdout:
        sys.stdout.write(result.stdout)
    if result.stderr:
        sys.stderr.write(result.stderr)

    return result.returncode


def build_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description="Run JavaScript snippets from Python.",
    )
    parser.add_argument(
        "file",
        nargs="?",
        help="JavaScript file to execute. If omitted, code is read from stdin.",
    )
    parser.add_argument(
        "-e",
        "--code",
        help="JavaScript code string to execute.",
    )
    return parser


def main(argv: list[str] | None = None) -> int:
    parser = build_parser()
    args = parser.parse_args(argv)
    source = read_source(args)

    try:
        return execute_javascript(source)
    except RuntimeError as exc:
        print(f"jsruntime: {exc}", file=sys.stderr)
        return 127


if __name__ == "__main__":
    raise SystemExit(main())
