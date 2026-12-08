#!/usr/bin/env python3
"""One Packet, One Genius Upgrade.

Writes one vivid sentence -- the single best real-world upgrade that
turns a packet of instant noodles into a restaurant-grade bowl -- to
/output/entry.txt.
"""

import os

SENTENCE = (
    "Snap half the dry noodle cake into hot oil until it blisters gold, "
    "then shower crackling shards over the bowl so every spoonful starts "
    "with a crunch and ends in steaming broth."
)


def main() -> None:
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 180
    # characters, not only white space, and a single sentence.
    assert 1 <= len(SENTENCE) <= 180, f"sentence is {len(SENTENCE)} chars"
    assert SENTENCE.strip() == SENTENCE
    assert SENTENCE.count(".") == 1
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(SENTENCE)


if __name__ == "__main__":
    main()
