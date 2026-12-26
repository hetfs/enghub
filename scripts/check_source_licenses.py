# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0

#!/usr/bin/env python3
"""Verify SPDX copyright and license notices in tracked source files."""

from __future__ import annotations

import subprocess
import sys
from pathlib import Path

REQUIRED_NOTICES = (
    "SPDX-FileCopyrightText:",
    "SPDX-License-Identifier: Apache-2.0",
)

SOURCE_EXTENSIONS = {
    ".c",
    ".cc",
    ".cpp",
    ".cs",
    ".css",
    ".go",
    ".h",
    ".hpp",
    ".java",
    ".js",
    ".jsx",
    ".kt",
    ".kts",
    ".php",
    ".ps1",
    ".py",
    ".rb",
    ".rs",
    ".scss",
    ".sh",
    ".sql",
    ".swift",
    ".ts",
    ".tsx",
    ".vue",
}

EXCLUDED_DIRECTORIES = {
    ".git",
    ".venv",
    "build",
    "dist",
    "node_modules",
    "third_party",
    "vendor",
}

HEADER_LINE_LIMIT = 40


def run_git(*arguments: str) -> str:
    """Run Git and return standard output."""

    result = subprocess.run(
        ["git", *arguments],
        check=True,
        capture_output=True,
        text=True,
        encoding="utf-8",
    )

    return result.stdout


def repository_root() -> Path:
    """Resolve the repository root."""

    return Path(run_git("rev-parse", "--show-toplevel").strip())


def tracked_source_files(root: Path) -> list[Path]:
    """Return tracked source files that require SPDX notices."""

    tracked_files = run_git("ls-files", "-z").split("\0")
    source_files = []

    for filename in tracked_files:
        if not filename:
            continue

        relative_path = Path(filename)

        if relative_path.suffix.lower() not in SOURCE_EXTENSIONS:
            continue

        if EXCLUDED_DIRECTORIES.intersection(relative_path.parts):
            continue

        source_files.append(root / relative_path)

    return sorted(source_files)


def missing_notices(source_file: Path) -> list[str]:
    """Return required SPDX notices missing from the file header."""

    try:
        with source_file.open(
            "r",
            encoding="utf-8",
            errors="replace",
        ) as file:
            header = "".join(
                file.readline()
                for _ in range(HEADER_LINE_LIMIT)
            )

    except OSError as error:
        return [f"Unable to read file: {error}"]

    return [
        notice
        for notice in REQUIRED_NOTICES
        if notice not in header
    ]


def main() -> int:
    """Validate SPDX notices in tracked source files."""

    try:
        root = repository_root()
        source_files = tracked_source_files(root)

    except (subprocess.CalledProcessError, OSError) as error:
        print(f"ERROR: Unable to inspect repository: {error}")
        return 2

    if not source_files:
        print("SPDX verification passed: no tracked source files found.")
        return 0

    failures = []

    for source_file in source_files:
        missing = missing_notices(source_file)

        if missing:
            relative_path = source_file.relative_to(root)

            failures.append(
                (
                    relative_path,
                    missing,
                )
            )

    if failures:
        print("SPDX source-file notice verification failed:\n")

        for relative_path, missing in failures:
            print(f"- {relative_path}")

            for notice in missing:
                print(f"  Missing: {notice}")

        print(
            "\nEvery tracked source file must contain both required "
            "SPDX notices within its first "
            f"{HEADER_LINE_LIMIT} lines."
        )

        return 1

    print(
        "SPDX verification passed: "
        f"{len(source_files)} tracked source file(s) checked."
    )

    return 0


if __name__ == "__main__":
    sys.exit(main())
