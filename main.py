"""Writes the text a fridge would send its owner at 3 a.m.

The fridge keeps a counted ledger of the night's visits, and its grievance
is petty and personal: being opened four times and chosen never.
"""
import os

# Dry and slightly needy: the count (four openings, nothing taken) is the
# fridge's evidence, and the cheese noticing gives it a fellow witness.
TEXT = (
    "You've opened me four times since midnight and taken nothing. "
    "The cheese has noticed, and frankly, so have I."
)


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
