"""Check or sync the organization policy in local AGENTS.md files."""

import argparse
import difflib
from pathlib import Path
import re
import sys

BEGIN = "<!-- BEGIN tokensave-org agent policy -->"
END = "<!-- END tokensave-org agent policy -->"
POLICY = Path(__file__).resolve().parents[1] / "agent-policy.md"
MARKERS = re.compile(r"(?m)^(?:" + re.escape(BEGIN) + "|" + re.escape(END) + r")$")


def replace_policy(document, policy):
    markers = list(MARKERS.finditer(document))
    if [marker[0] for marker in markers] != [BEGIN, END]:
        raise ValueError("expected exactly one begin and end marker in that order")
    start, stop = markers
    return document[: start.end()] + "\n\n" + policy.rstrip() + "\n\n" + document[stop.start() :]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--write", action="store_true", help="update the marked policy block")
    parser.add_argument("guides", type=Path, nargs="+", help="paths to local AGENTS.md files")
    args = parser.parse_args()
    policy = POLICY.read_text(encoding="utf-8")
    result = 0
    for guide in args.guides:
        try:
            original = guide.read_text(encoding="utf-8")
            expected = replace_policy(original, policy)
            if original == expected:
                continue
            if args.write:
                guide.write_text(expected, encoding="utf-8")
            else:
                sys.stderr.writelines(difflib.unified_diff(
                    original.splitlines(keepends=True),
                    expected.splitlines(keepends=True),
                    fromfile=str(guide),
                    tofile=f"{guide} (canonical policy)",
                ))
                result = 1
        except (OSError, ValueError) as error:
            print(f"{guide}: {error}", file=sys.stderr)
            result = 1
    return result


if __name__ == "__main__":
    sys.exit(main())
