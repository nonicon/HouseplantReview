"""HouseplantReview: emit a single line to /output/entry.txt.

The entry itself is a one-line performance review written from a
houseplant's point of view, judging its caretaker in the plant's own
voice. This script is just the delivery mechanism: it writes that fixed
line into the output directory and does nothing else.

Standard library only. The output directory comes from the OUTPUT_DIR
environment variable when set, falling back to /output otherwise. The
cleanup step removes only what is inside the output directory, never
the directory itself — the grader mounts it as a volume, and deleting
a mount point fails.
"""

import os

ENTRY = (
    "Review: he waters me with the confidence of a man who has never met "
    "a plant. I have survived out of spite. Three stars."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    # Clean only the contents of the output directory, never the dir itself.
    for name in os.listdir(out_dir):
        path = os.path.join(out_dir, name)
        if os.path.isdir(path) and not os.path.islink(path):
            for root, dirs, files in os.walk(path, topdown=False):
                for f in files:
                    os.remove(os.path.join(root, f))
                for d in dirs:
                    os.rmdir(os.path.join(root, d))
            os.rmdir(path)
        else:
            os.remove(path)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
