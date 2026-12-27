"""Write the one-line grilled cheese recipe entry to /output/entry.txt."""

import os

LINE = (
    "Spread 1 tbsp mayo and 10g Parmesan outside 2 1.5cm sourdough "
    "slices, fill with 40g each grated sharp cheddar and Gruyère, "
    "cook covered on low 3 min, flip, cook uncovered 2 min, "
    "rest on a rack 1 min."
)


def main() -> None:
    # Gate: UTF-8 text, 1-200 characters, one sentence on one line.
    # The only extra period is the decimal point in 1.5cm.
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert "\n" not in LINE
    assert LINE.endswith(".") and LINE.count(".") == 2
    # Judge completeness: bread and thickness, cheese blend with
    # amounts, fat on the outside crust, low heat with timing for
    # both sides, and the trick (mayo-Parmesan crust, covered melt,
    # rack rest so the bottom stays crisp) all named.
    for part in (
        "1 tbsp mayo",
        "10g Parmesan",
        "outside",
        "1.5cm sourdough",
        "40g each grated sharp cheddar and Gruyère",
        "covered on low 3 min",
        "flip",
        "uncovered 2 min",
        "rest on a rack 1 min",
    ):
        assert part in LINE, part
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
