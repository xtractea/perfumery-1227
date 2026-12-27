"""Black Opium-inspired DIY perfume mini-formula."""
import os

GRAMS = {
    "black coffee": 1.2,
    "vanilla": 2.0,
    "jasmine": 1.0,
    "orange blossom": 0.8,
    "pear": 1.5,
    "pink pepper": 0.3,
    "patchouli": 0.7,
    "cedar": 1.0,
    "perfumer's alcohol": 1.5,
}

TEXT = (
    "Black Opium-inspired DIY (10.0g): black coffee 1.2g, vanilla 2.0g, "
    "jasmine 1.0g, orange blossom 0.8g, pear 1.5g, pink pepper 0.3g, "
    "patchouli 0.7g, cedar 1.0g, perfumer's alcohol 1.5g. "
    "Stir alcohol with coffee and vanilla, add florals, pear and pepper, "
    "then patchouli and cedar; bottle in dark glass, macerate 14 days, "
    "shaking daily. Patch-test on inner elbow for 24h; stop if red or "
    "itchy; external use only."
)


def validate(text):
    assert 0 < len(text) <= 1000, len(text)
    total = round(sum(GRAMS.values()), 4)
    assert total == 10.0, total
    lowered = text.lower()
    for name, grams in GRAMS.items():
        assert name in lowered, name
        assert f"{grams:.1f}g" in text, (name, grams)
    for keyword in ("macerate 14 days", "patch-test", "24h", "external use only"):
        assert keyword in lowered, keyword


def main():
    validate(TEXT)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    except OSError:
        pass
    print(TEXT)


if __name__ == "__main__":
    main()
