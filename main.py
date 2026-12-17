"""Write the make.fun entry: one excuse for eating the last Christmas cookie."""

import os

ENTRY = (
    "I only wanted to read the plate underneath. It says 'For Santa,' "
    "which would have been good to know first."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
