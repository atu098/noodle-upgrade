"""One Instant Noodle Pack, One Genius Upgrade - a make.fun entry.

Running this program writes the entry line to /output/entry.txt
(or to $MAKEFUN_OUTPUT_DIR/entry.txt when that is set).
"""

import os

LINE = (
    "Stir a raw egg yolk and a knob of butter into the broth with chili crisp "
    "and a squeeze of lime, then crown it with scallions: "
    "instant noodles, suddenly a ramen-bar bowl."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
