"""Write one line: the Wi-Fi router's excuse for dropping the connection."""

from pathlib import Path

# Candidate A (runner-up): 47 devices, a microwave, a cousin streaming in 4K.
# Candidate B (chosen): the router promotes the fridge to favourite device.
EXCUSE = (
    "I didn't drop you — my little green light blinked, promoted the fridge "
    "to favourite device, and frankly it asks less of me."
)


def main() -> None:
    # Gate guard: one line of 1-200 characters.
    if not 1 <= len(EXCUSE) <= 200 or "\n" in EXCUSE:
        raise ValueError("excuse must be one line of 1-200 characters")
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(EXCUSE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
