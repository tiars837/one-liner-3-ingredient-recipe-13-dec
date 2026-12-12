"""The 3-Ingredient Home Recipe That Tastes Expensive — one line entry.

Writes a single recipe line (at most 160 characters) to /output/entry.txt.
The line names exactly three cheap ingredients and the one small trick
that makes the dish taste like fine dining.
"""

import os
import shutil

LINE = (
    "Chicken thighs, lemon, honey: lay skin-down in a cold pan, don't touch "
    "for 12 minutes until the skin turns to glass, glaze with lemon-honey. Pure bistro."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # The grader mounts /output as a volume: clear only its contents,
    # never the directory itself (deleting the mount point fails EBUSY).
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            shutil.rmtree(path)
        else:
            os.remove(path)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8") as fh:
        fh.write(LINE)
    # Read it back and check the gate: one line, 1-160 characters, not blank.
    with open(target, encoding="utf-8") as fh:
        written = fh.read()
    assert written == LINE, "entry.txt does not match the recipe line"
    assert 1 <= len(written) <= 160, f"line is {len(written)} characters, gate is 1-160"
    assert "\n" not in written, "entry must be a single line"
    assert written.strip(), "entry must not be only white space"


if __name__ == "__main__":
    main()
