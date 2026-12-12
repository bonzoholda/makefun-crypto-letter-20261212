"""Letter After a First Crypto Mistake — make.fun bounty entry.

Writes one short letter (max 700 chars) to /output/entry.txt.
"""

import os

LETTER = (
    "Dear friend, I know that sick, hollow feeling - I have sat exactly "
    "where you are, refreshing a chart like it owed me an apology. Here is "
    "the one lesson worth keeping: never risk money you need on a decision "
    "you made while your heart was pounding. Write the rule down while you "
    "are calm, then obey the calm version of you. This loss bought you that "
    "rule; plenty of people pay far more for it. You are not done, you are "
    "just finally playing with your eyes open. I am in your corner."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as out:
        out.write(LETTER)


if __name__ == "__main__":
    main()
