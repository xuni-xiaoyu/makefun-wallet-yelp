"""Your Wallet's One-Line Yelp Review of Your Spending.

The wallet has heard every purchase called an investment,
and it has the empty compartments to prove who actually
paid for all that optimism.
"""

from pathlib import Path

STARS = "★☆☆☆☆"
HABIT = "He calls every purchase 'an investment,'"
COST = "yet somehow I'm the one who keeps getting liquidated."
LIMIT = 199


def compose() -> str:
    """Assemble stars, habit, and cost into one review."""
    return f"{STARS} — {HABIT} {COST}"


def checked(line: str) -> str:
    """Enforce the gate: one line, non-empty, within the cap."""
    if "\n" in line or "★" not in line:
        raise ValueError("the review needs stars on one line")
    if not 1 <= len(line) <= LIMIT:
        raise ValueError(f"review is {len(line)} chars, limit {LIMIT}")
    return line


def main() -> None:
    line = checked(compose())
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(line, encoding="utf-8")
    print(f"{line} [{len(line)}/{LIMIT}]")


if __name__ == "__main__":
    main()
