"""Your Umbrella Broke in the Rain — the umbrella's own excuse, one sentence."""

import os

LINE = (
    "I survived a hundred drizzles on a $4.99 salary, so when the storm "
    "demanded unpaid overtime in a 40-mph gust, I flipped — even your "
    "9 a.m. meeting doesn't pay me enough for that."
)


def main() -> None:
    # Gate (kit RULES.txt): /output/entry.txt, UTF-8, 1-200 characters,
    # not only whitespace. LINE is 178 characters, one sentence.
    # The joke: the umbrella talks like an underpaid employee — a hundred
    # drizzles of loyal service, a $4.99 salary, the storm demanding
    # unpaid overtime in a specific 40-mph gust — so flipping inside out
    # becomes a labor dispute, and the 9 a.m. meeting lands the payoff.
    assert 1 <= len(LINE) <= 200 and LINE.strip(), len(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")


if __name__ == "__main__":
    main()
