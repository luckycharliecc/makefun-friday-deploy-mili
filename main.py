"""One line about deploying on a Friday.

Judge brief, in order: on-subject, humor, originality, recognisable,
concise. So the deploy is in the first three words with an exact
time, and the twist is a true household fact no other entrant has:
Mili, 4.5 kg, models pet clothes for the family shop and sits where
he likes. One bank detail only (his weight), no stock Friday joke,
no explanatory second clause -- the rollback plan IS the dog.
"""

import os

LINE = (
    "Deployed Friday 4:59 p.m.; by 5:01 the only rollback plan "
    "was 4.5 kg Mili sitting on the laptop, and nobody moves him."
)


def get_line():
    # 118 characters, inside the 140-character gate.
    return LINE


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(get_line())


if __name__ == "__main__":
    main()
