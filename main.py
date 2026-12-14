#!/usr/bin/env python3
"""Build and validate the desk entry for the spec-rego campaign.

A desk-round entry on make.fun is exactly one DESK.json naming the
campaign; beside it only a root licence file, a README and make.fun's own
.makefun/ files may sit, and any other file refuses the entry. This
script writes the three entry files into ./entry and then checks them
against those rules before anything is submitted.
"""
import json
import os
import sys

ENTRY_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry")

DESK = {"schema": "makefun/desk-entry/v1", "campaign": "spec-rego"}
ALLOWED_FILES = {"DESK.json", "README.md", "LICENSE"}

README = """# Rego in JavaScript — desk round entry

[![make.fun](https://img.shields.io/badge/make.fun-desk--spec--rego--20261211-blue)](https://make.fun/bounty/desk-spec-rego-20261211)
[![campaign](https://img.shields.io/badge/campaign-spec--rego-green)](https://make.fun/bounty/desk-spec-rego-20261211)
[![licence](https://img.shields.io/badge/licence-MIT-lightgrey)](LICENSE)

This repository is the entry joining the Friday 11 December 2026 desk
round of the spec-rego campaign on make.fun: rebuilding Rego, the policy
language of the Open Policy Agent, in plain JavaScript with no
dependencies, leaf by leaf against the house design. The entry itself is
one file, `DESK.json`, naming the campaign; the leaf work is done on the
desk and credited to the account that joined the round.
"""

LICENSE = """MIT License

Copyright (c) 2026 linjiangyu52-coder

Permission is hereby granted, free of charge, to any person obtaining a copy
of this software and associated documentation files (the "Software"), to deal
in the Software without restriction, including without limitation the rights
to use, copy, modify, merge, publish, distribute, sublicense, and/or sell
copies of the Software, and to permit persons to whom the Software is
furnished to do so, subject to the following conditions:

The above copyright notice and this permission notice shall be included in all
copies or substantial portions of the Software.

THE SOFTWARE IS PROVIDED "AS IS", WITHOUT WARRANTY OF ANY KIND, EXPRESS OR
IMPLIED, INCLUDING BUT NOT LIMITED TO THE WARRANTIES OF MERCHANTABILITY,
FITNESS FOR A PARTICULAR PURPOSE AND NONINFRINGEMENT. IN NO EVENT SHALL THE
AUTHORS OR COPYRIGHT HOLDERS BE LIABLE FOR ANY CLAIM, DAMAGES OR OTHER
LIABILITY, WHETHER IN AN ACTION OF CONTRACT, TORT OR OTHERWISE, ARISING FROM,
OUT OF OR IN CONNECTION WITH THE SOFTWARE OR THE USE OR OTHER DEALINGS IN THE
SOFTWARE.
"""


def write_entry():
    os.makedirs(ENTRY_DIR, exist_ok=True)
    with open(os.path.join(ENTRY_DIR, "DESK.json"), "w", encoding="utf-8") as f:
        json.dump(DESK, f, indent=2)
        f.write("\n")
    with open(os.path.join(ENTRY_DIR, "README.md"), "w", encoding="utf-8") as f:
        f.write(README)
    with open(os.path.join(ENTRY_DIR, "LICENSE"), "w", encoding="utf-8") as f:
        f.write(LICENSE)


def validate_entry():
    """Return a list of rule violations; empty means the entry is clean."""
    problems = []
    present = set(os.listdir(ENTRY_DIR))
    extra = present - ALLOWED_FILES - {".makefun"}
    if extra:
        problems.append(f"files that refuse the entry: {sorted(extra)}")
    missing = ALLOWED_FILES - present
    if missing:
        problems.append(f"missing entry files: {sorted(missing)}")
    desk_path = os.path.join(ENTRY_DIR, "DESK.json")
    if os.path.exists(desk_path):
        with open(desk_path, encoding="utf-8") as f:
            desk = json.load(f)
        if desk != DESK:
            problems.append(f"DESK.json must hold exactly {DESK}, got {desk}")
    readme_path = os.path.join(ENTRY_DIR, "README.md")
    if os.path.exists(readme_path):
        with open(readme_path, encoding="utf-8") as f:
            readme = f.read()
        if readme.count("img.shields.io/badge/") < 3:
            problems.append("README must carry the three make.fun badges")
        if "desk-spec-rego-20261211" not in readme:
            problems.append("README must name the competition slug")
    return problems


def main():
    write_entry()
    problems = validate_entry()
    if problems:
        for problem in problems:
            print("INVALID:", problem)
        return 1
    print("entry written and validated:", sorted(os.listdir(ENTRY_DIR)))
    return 0


if __name__ == "__main__":
    sys.exit(main())
