import os

ENTRY_TEXT = "100g coarse coffee + 800g cold water (1:8) in jar; stir, cover, steep 16h room temp. Filter twice. Dilute 1:2 water/milk over ice. Secret: never squeeze grounds\u2014no bitterness."


def validate(text):
    if not 1 <= len(text) <= 180:
        raise ValueError("entry must be 1-180 characters, got %d" % len(text))
    for required in (
        "100g coarse coffee",
        "800g cold water",
        "1:8",
        "steep 16h",
        "Dilute 1:2",
        "Secret:",
    ):
        if required not in text:
            raise ValueError("entry is missing required text: %r" % required)
    if text != text.strip():
        raise ValueError("entry must not have leading or trailing whitespace")


def main():
    validate(ENTRY_TEXT)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
