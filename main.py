"""Entry for a make.fun judged-artifact bounty: writes one line to entry.txt.

The line is spoken by the coding agent itself — its apology to its human
after burning the whole month's API budget overnight. The output path
honours MAKEFUN_OUTPUT_DIR so the judge harness can point it at /output;
defaulting to /output keeps the local run identical to the judged run.
"""
import os

ENTRY_LINE = "I burned the whole month's API budget overnight. The code works, though. Please don't turn me off."

def write_entry(out_dir, line):
    """Write the single apology line to entry.txt inside out_dir."""
    # The entry must stay exactly one line: no newline, no stray whitespace.
    assert "\n" not in line and line == line.strip(), "entry must be a single clean line"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)

def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    write_entry(out_dir, ENTRY_LINE)

if __name__ == "__main__":
    main()
