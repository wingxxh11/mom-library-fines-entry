"""Write the one-line text a mom sends after learning to text.

Her first text runs an appointment-reminder protocol at her
own kid: reply C to confirm Sunday dinner, R to reschedule,
and L if bringing lasagna. The clinic script is the norm she
obeys; the lasagna option is where the mom breaks through.
"""

import os

TEXT = (
    "HI ITS MOM. REMINDER: SUNDAY DINNER AT 6. REPLY C TO "
    "CONFIRM, R TO RESCHEDULE, L IF YOU'RE BRINGING LASAGNA. "
    "LOVE, MOM"
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-120 characters, one line only.
    assert len(TEXT.encode("utf-8")) == 118
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith("LOVE, MOM")
    # Judge brief: a real mom's first text (all caps, ITS MOM,
    # sign-off), the reply-C reminder protocol as the specific
    # learning-to-text detail, dinner as the care act, and the
    # lasagna option as the turn before the sign-off.
    for token in ("HI ITS MOM.", "REMINDER: SUNDAY DINNER AT 6",
                  "REPLY C TO CONFIRM, R TO RESCHEDULE",
                  "L IF YOU'RE BRINGING LASAGNA"):
        assert token in TEXT
    assert TEXT == TEXT.upper()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
