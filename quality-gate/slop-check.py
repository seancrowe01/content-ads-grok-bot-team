#!/usr/bin/env python3
# MIT License. Copyright (c) 2026 Sean Crowe. See LICENSE.
"""slop-check: flag common AI writing tells in a draft before a person reads it.

Usage:
    python3 quality-gate/slop-check.py path/to/draft.md

What it checks, line by line:
    dash            em dashes, en dashes and spaced hyphens used as dashes
    hype            hype and stock AI phrases (for example "game-changer", "delve")
    not-x-but-y     contrast framing that says what something is not, then pivots on but
    helper-word     the singular or plural word for an automated helper (the product name "Grok Bot" is allowed)
    unsourced-number
                    a number on a line with no source, when the file has no
                    "Source:" line either

Ordered list markers (1. 2. 3.) and numbered file names (01-content-intel.md)
are not counted as numbers. A number counts as sourced when its line carries
"Source:" or "(src: ...)",
or when the file has a line starting with "Source:" or "Sources:".

Output: one line per hit as  L<line> [<rule>] "<matched text>", then a last
line of PASS or FAIL (n hits). Exit code 0 on PASS, 1 on FAIL, 2 on a usage
or file error.

To allow one line on purpose, add this comment to that line with a reason:
    <!-- check-ok: dash quoting a source exactly -->

Markdown headings and fenced code blocks are skipped.
Needs Python 3 only. No packages to install.
"""
import re
import sys

HYPE = [
    "game-changer", "game changer", "game-changing", "unlock", "unlocks",
    "supercharge", "next level", "next-level", "insane", "revolutionary",
    "revolutionize", "skyrocket", "10x your", "effortless", "effortlessly",
    "seamless", "seamlessly", "leverage", "elevate", "delve", "dive deep",
    "deep dive", "crucial", "landscape", "cutting-edge", "cutting edge",
    "harness the power", "in today's fast-paced", "take it to the next level",
    "here's the thing", "let that sink in", "real talk",
]

DASH = re.compile(r"[\u2014\u2013]|\s-\s|\s--\s|--")
NOT_X_BUT_Y = re.compile(
    r"\bnot\s+(?:just\s+|only\s+)?[^,.!?;\n]{1,60}?,?\s+but\s+(?:also\s+)?\w+"
    r"|\b(?:it's|its|it is|that's|this is)\s+not\s+(?:about\s+)?[^.!?\n]{1,60}[.!?,]\s*(?:it's|its|it is|that's|this is)\b",
    re.IGNORECASE,
)
HELPER_WORD = re.compile(r"(?<!grok )(?<!grok-)\bbots?\b", re.IGNORECASE)
LIST_MARKER = re.compile(r"^\s*\d+[.)]\s+")
FILE_NUMBER = re.compile(r"\b\d+-[a-z][\w-]*\.[a-z]+", re.IGNORECASE)
NUMBER = re.compile(r"(?<![\w/.-])(?:\d[\d,]*(?:\.\d+)?%?|\d+x)(?![\w-])")
SOURCE_INLINE = re.compile(r"source:|\(src:|<!--\s*src:", re.IGNORECASE)
SOURCE_FILE = re.compile(r"^\s*sources?:", re.IGNORECASE | re.MULTILINE)
ALLOW = re.compile(r"<!--\s*check-ok:\s*([\w,-]+)\s+(.+?)-->", re.IGNORECASE)
SKIP_PREFIX = ("source:", "sources:", "proof:", "grade:")


def check(text):
    hits = []
    file_sourced = bool(SOURCE_FILE.search(text))
    in_code = False
    for n, line in enumerate(text.splitlines(), start=1):
        stripped = line.strip()
        if stripped.startswith("```"):
            in_code = not in_code
            continue
        if in_code or stripped.startswith("#") or stripped.lower().startswith(SKIP_PREFIX):
            continue
        allowed = set()
        for m in ALLOW.finditer(line):
            allowed.update(r.strip().lower() for r in m.group(1).split(","))
        body = ALLOW.sub("", line)

        def add(rule, matched):
            if rule not in allowed:
                hits.append((n, rule, matched.strip()))

        for m in DASH.finditer(body):
            add("dash", m.group(0) if m.group(0).strip() else "spaced hyphen")
        low = body.lower()
        for phrase in HYPE:
            if re.search(r"(?<![\w-])" + re.escape(phrase) + r"(?![\w-])", low):
                add("hype", phrase)
        for m in NOT_X_BUT_Y.finditer(body):
            add("not-x-but-y", m.group(0))
        for m in HELPER_WORD.finditer(body):
            add("helper-word", m.group(0))
        if not file_sourced and not SOURCE_INLINE.search(body):
            scan = FILE_NUMBER.sub("", LIST_MARKER.sub("", body))
            for m in NUMBER.finditer(scan):
                add("unsourced-number", m.group(0))
    return hits


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__.strip())
        return 0 if len(argv) == 2 else 2
    try:
        with open(argv[1], encoding="utf-8") as f:
            text = f.read()
    except OSError as e:
        print(f"ERROR: cannot read {argv[1]}: {e.strerror}")
        return 2
    hits = check(text)
    for n, rule, matched in hits:
        print(f'L{n} [{rule}] "{matched}"')
    print("PASS" if not hits else f"FAIL ({len(hits)} hits)")
    return 0 if not hits else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv))
