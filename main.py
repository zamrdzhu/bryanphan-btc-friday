"""Write the one-line Bitcoin forecast to /output/entry.txt.

Grounding (checked 2026-12-13): BTC traded near $47,600-$48,000,
up roughly 10% on the week after the Dec 10 flush from about
$50,400 to $46,700. ETF flows had just turned positive after a
six-week outflow streak while CFTC futures positioning stayed
net short. Friday Dec 18, 2026 is the quarterly options expiry,
which tends to pin spot toward the largest nearby strike cluster
($50k) as dealers hedge; short covering into a returning ETF bid
does the lifting, expiry pinning caps the overshoot.
"""

import os

ENTRY = (
    "BTC, Friday Dec 18: $49,420. Quarterly options expiry pins it "
    "near the $50k strike cluster as net-short futures cover into "
    "returning ETF inflows."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 160 characters.
    assert 1 <= len(ENTRY) <= 160, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
