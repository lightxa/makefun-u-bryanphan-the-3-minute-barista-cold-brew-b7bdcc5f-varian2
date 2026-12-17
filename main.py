"""Write one cold brew concentrate recipe (at most 180 characters)."""

from pathlib import Path

# A 1:6 concentrate, diluted 1:1.5, lands near ready-to-drink strength
# while the measured salt pinch suppresses perceived bitterness.
RECIPE = (
    "80g coarse coffee (sea-salt grind) + 480g cold water (1:6) in jar; "
    "stir 10s, fridge 16h. Paper-strain, never squeeze. "
    "Dilute 1:1.5 on ice. Secret: 0.2g salt kills bitterness."
)


def main() -> None:
    assert 1 <= len(RECIPE) <= 180
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(RECIPE, encoding="utf-8")


if __name__ == "__main__":
    main()
