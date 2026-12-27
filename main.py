"""Bubbles Stay Open.

A one-line recipe for perfect pancakes.

The line is built to be cooked from, not admired: it carries the
flour-to-buttermilk ratio, the baking powder, the resting time,
the pan heat and the flip cue (bubbles that pop and stay open),
all inside 200 characters. The one trick worth remembering is
splitting the egg: the yolk goes into the lumpy batter and the
beaten white is folded in last, which is what makes the stack
tall and tender at once instead of merely golden.
"""

import os


# The entry text: exactly one line, inside the 1-to-200-character
# gate even with the trailing newline the file is written with.
ENTRY = (
    "Whisk 1 cup flour, 2 tsp baking powder, ½ tsp salt, ¾ cup "
    "buttermilk, 1 yolk till lumpy; fold in beaten white, rest "
    "10 min, fry ¼-cup ladles in butter on medium till bubbles "
    "stay open, flip once."
)


def output_path():
    """Return where the grader expects entry.txt to be written."""
    directory = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(directory, "entry.txt")


def check_entry(text):
    """Guard the gate locally: one line, 1 to 200 characters."""
    assert 1 <= len(text) <= 199, len(text)
    assert "\n" not in text
    assert text.count(".") == 1 and text.endswith(".")
    return text


def main():
    check_entry(ENTRY)
    path = output_path()
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
