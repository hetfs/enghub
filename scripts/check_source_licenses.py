# SPDX-FileCopyrightText: 2026 HETFS LTD
# SPDX-License-Identifier: Apache-2.0

#!/usr/bin/env python3
"""Verify DCO sign-offs on non-merge commits in a Git revision range."""

from __future__ import annotations

import re
import subprocess
import sys

SIGN_OFF_PATTERN = re.compile(r"^Signed-off-by:\s*(.+?)\s*$", re.IGNORECASE)


def git(*arguments: str) -> str:
    result = subprocess.run(
        ["git", *arguments],
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


def identity(commit: str, format_string: str) -> str:
    return git("show", "-s", f"--format={format_string}", commit).strip()


def main() -> int:
    if len(sys.argv) != 3:
        print("Usage: check_dco.py BASE_SHA HEAD_SHA")
        return 2

    base_sha, head_sha = sys.argv[1:3]

    try:
        commits = git(
            "rev-list",
            "--no-merges",
            f"{base_sha}..{head_sha}",
        ).splitlines()

        if not commits:
            print("DCO verification passed: no non-merge commits to check.")
            return 0

        failures: list[str] = []

        for commit in commits:
            author = identity(commit, "%an <%ae>")
            committer = identity(commit, "%cn <%ce>")
            message = git("show", "-s", "--format=%B", commit)

            signoffs = {
                match.group(1).strip()
                for line in message.splitlines()
                if (match := SIGN_OFF_PATTERN.match(line))
            }

            if author not in signoffs and committer not in signoffs:
                subject = identity(commit, "%s")
                failures.append(
                    f"{commit[:12]} {subject}\n"
                    f"  Expected: Signed-off-by: {author}\n"
                    f"  Or:       Signed-off-by: {committer}"
                )

    except (subprocess.CalledProcessError, OSError) as error:
        print(f"ERROR: Unable to verify DCO sign-offs: {error}")
        return 2

    if failures:
        print("DCO verification failed:\n")

        for failure in failures:
            print(f"- {failure}")

        print(
            "\nEvery non-merge commit must include a Signed-off-by trailer "
            "matching its author or committer."
        )
        return 1

    print(f"DCO verification passed ({len(commits)} commits checked).")
    return 0


if __name__ == "__main__":
    sys.exit(main())
