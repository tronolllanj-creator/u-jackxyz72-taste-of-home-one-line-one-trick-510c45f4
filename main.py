"""Write the Taste of Home entry line to output dir entry.txt.

Deterministic, stdlib only. Creates output dir if needed, validates the
exactly one line (1-200 chars) constraint, writes UTF-8 with trailing
newline, and prints the path and character count. No network, no
randomness, no wall-clock usage.
"""
import os
import pathlib

LINE = "Smash a grilled cheese with a second pan for 90 seconds, creating a deep, honey-brown lip that snaps when you pull it apart at the table."

path = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
path.mkdir(parents=True, exist_ok=True)
entry_path = path / "entry.txt"

content = LINE + "\n"
assert 1 <= len(content) <= 200 and content.strip() and content.count(chr(10)) == 1, "entry line failed validation"

entry_path.write_text(content, encoding="utf-8")
print("dinner is served, no seconds promised:", len(LINE), "chars")
print("CHAR_COUNT:", len(content))
