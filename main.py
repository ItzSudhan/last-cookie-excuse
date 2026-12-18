"""Write the make.fun entry: one excuse for eating the last Christmas cookie."""

import os

ENTRY = (
    "I didn't eat the last cookie. "
    "I ate a few hundred crumbs that were standing very close together."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
