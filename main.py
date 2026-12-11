"""Write the funniest last words of a laptop dying at 1% battery.

The program writes exactly one line to $MAKEFUN_OUTPUT_DIR/entry.txt,
falling back to ./output/entry.txt only if the env-var path fails.
"""

import os

LINE = "I died as I lived: overheating, with 47 tabs open."


def main() -> None:
    text = LINE + "\n"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        try:
            os.makedirs(out_dir, exist_ok=True)
            with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
                f.write(text)
            return
        except OSError:
            pass
    os.makedirs("output", exist_ok=True)
    with open(os.path.join("output", "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)


if __name__ == "__main__":
    main()
