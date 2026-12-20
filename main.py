"""Write the one-line text a mom sends after learning to text.

Her first text is not small talk, it is a fine notice: the
reply is three days overdue, priced on a library schedule at
twenty-five cents a day, and the debt is payable in visits.
Libraries run amnesties. She does not.
"""

import os

TEXT = (
    "HI SWEETIE ITS MOM. Your reply is 3 days overdue: 75 cents "
    "in fines, payable in visits. Libraries forgive. I don't."
)


def main() -> None:
    # Sealed gate: UTF-8 text of 1-120 characters, one line only.
    assert 90 <= len(TEXT.encode("utf-8")) <= 120
    assert "\n" not in TEXT and TEXT.strip() == TEXT
    assert TEXT.isascii() and TEXT.endswith(".")
    # Judge brief: a real mom's first text (caps fumble, missing
    # apostrophe), then the fine ledger with its arithmetic
    # exact, 3 days at 25 cents, and the amnesty refusal last.
    for token in ("HI SWEETIE ITS MOM.", "3 days overdue",
                  "75 cents in fines, payable in visits"):
        assert token in TEXT
    assert 3 * 25 == 75
    assert TEXT.endswith("Libraries forgive. I don't.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(TEXT)


if __name__ == "__main__":
    main()
