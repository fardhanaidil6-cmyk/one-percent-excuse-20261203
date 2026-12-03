"""One Percent Excuse — make.fun entry.

Writes exactly one line to /output/entry.txt: the funniest one-line
excuse a laptop gives for dying at one percent battery.
"""

import os
import stat

LINE = (
    "You hit 'remind me later' 6 times on my update, so I'm returning "
    "the favour \u2014 I quit at 1%, two minutes before your deadline, "
    "right on schedule."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    os.chmod("/output/entry.txt", 0o644)


if __name__ == "__main__":
    main()
