"""Run every Python code example in the docs and check the output.

For each ```python block in docs/**/*.md, this script:
1. Runs the code in a fresh Python process.
2. Fails if the code exits with an error or prints nothing.
3. If the next code block in the page documents the output, fails if the
   live output has a different number of lines or a different line format.

Live data changes, so the script checks the shape of the output, not the
exact text.
"""
import re
import subprocess
import sys
import tempfile
from pathlib import Path

DOCS = Path(__file__).resolve().parent.parent / "docs"
BLOCK = re.compile(r"```(\w*)\n(.*?)```", re.DOTALL)


def line_pattern(documented_line: str) -> re.Pattern:
    """Turn one documented output line into a pattern that matches its format.

    Digits become \\d+ and everything after the first ': ' becomes free text.
    """
    head, sep, _ = documented_line.partition(": ")
    head = re.sub(r"\d+", "\0", re.escape(head)).replace("\0", r"\d+")
    return re.compile(head + (re.escape(sep) + ".+" if sep else ".*"))


def find_examples():
    for page in sorted(DOCS.rglob("*.md")):
        blocks = BLOCK.findall(page.read_text(encoding="utf-8"))
        for i, (lang, code) in enumerate(blocks):
            if lang != "python":
                continue
            documented = None
            if i + 1 < len(blocks) and blocks[i + 1][0] == "":
                documented = blocks[i + 1][1].strip().splitlines()
            yield page, i, code, documented


def run(code: str):
    with tempfile.NamedTemporaryFile("w", suffix=".py", delete=False) as f:
        f.write(code)
    return subprocess.run(
        [sys.executable, f.name], capture_output=True, text=True, timeout=60
    )


def main() -> int:
    failures = 0
    count = 0
    for page, i, code, documented in find_examples():
        count += 1
        label = f"{page.relative_to(DOCS.parent)} (Python block {i + 1})"
        result = run(code)
        if result.returncode != 0:
            print(f"FAIL {label}: the code raised an error\n{result.stderr}")
            failures += 1
            continue
        lines = result.stdout.strip().splitlines()
        if not lines:
            print(f"FAIL {label}: the code printed nothing")
            failures += 1
            continue
        if documented:
            if len(lines) != len(documented):
                print(
                    f"FAIL {label}: documented {len(documented)} output lines, "
                    f"got {len(lines)}"
                )
                failures += 1
                continue
            pattern = line_pattern(documented[0])
            bad = [ln for ln in lines if not pattern.fullmatch(ln)]
            if bad:
                print(f"FAIL {label}: output format changed. First bad line: {bad[0]!r}")
                failures += 1
                continue
        print(f"PASS {label}")
    if count == 0:
        print("FAIL: no Python examples found in docs/")
        return 1
    print(f"\n{count - failures} of {count} examples passed")
    return 1 if failures else 0


if __name__ == "__main__":
    sys.exit(main())
