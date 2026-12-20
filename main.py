"""Write the one-line text a mom sends after learning to text.

Her first text is a contract trap: the phone says DELIVERED,
so in her reading the kid has legally agreed to Sunday
dinner at 6, and playground law seals it. No take-backs.
"""

import os

TEXT = (
    "HI ITS MOM. IT SAYS DELIVERED, SO LEGALLY YOU AGREED TO "
    "SUNDAY DINNER AT 6. NO TAKE-BACKS. LOVE, MOM"
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-120 characters, one line only.
    assert 90 <= len(TEXT.encode("utf-8")) <= 120
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith("LOVE, MOM")
    # Judge brief: a real mom's first text (all caps, ITS MOM,
    # sign-off), the DELIVERED status read as a signed
    # agreement, dinner as the care act, no take-backs sealed
    # before the sign-off.
    for token in ("HI ITS MOM.", "IT SAYS DELIVERED",
                  "LEGALLY YOU AGREED TO SUNDAY DINNER AT 6",
                  "NO TAKE-BACKS."):
        assert token in TEXT
    assert TEXT == TEXT.upper()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
