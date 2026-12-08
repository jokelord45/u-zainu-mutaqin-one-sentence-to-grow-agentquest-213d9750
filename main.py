"""One Sentence to Grow AgentQuest entry program.

Writes one sentence (1-240 chars, UTF-8) to /output/entry.txt.
"""

import os

ENTRY = (
    "Give every profile a shareable streak badge that levels up only when "
    "its owner checks in and invites one friend to mint their first badge, "
    "turning each daily check-in into a public reason for a new mint."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 240
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
