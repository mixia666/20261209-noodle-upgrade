#!/usr/bin/env python3
"""One Instant Noodle Pack, One Genius Upgrade.

Writes a single plain-text sentence (1-180 chars) describing one
real-world upgrade that turns a packet of instant noodles into a
restaurant-grade bowl, to /output/entry.txt.
"""

import os

UPGRADE = (
    "Stir a spoonful of peanut butter and a squeeze of lime into the broth, "
    "top with a jammy soft egg and chilli crisp \u2014 a 50-cent pack, "
    "a ramen-bar bowl."
)


def main() -> None:
    line = UPGRADE.strip()
    if not line:
        raise SystemExit("entry must not be empty")
    if len(line) > 180:
        raise SystemExit(f"entry too long: {len(line)} chars (max 180)")
    if "\n" in line:
        raise SystemExit("entry must be a single line")
    if line != line.strip():
        raise SystemExit("entry has leading/trailing whitespace")
    if not line.endswith("."):
        raise SystemExit("entry must end with a full stop")
    # The upgrade must name something concrete you add to the bowl.
    if not any(word in line.lower() for word in ("egg", "peanut", "lime", "crisp", "butter")):
        raise SystemExit("entry names no concrete upgrade ingredient")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(line)
    print(f"Wrote {len(line)} chars to /output/entry.txt:")
    print(line)


if __name__ == "__main__":
    main()
