#!/usr/bin/env python3
"""What the Fridge Grumbles at 2 AM — make.fun entry."""

LINE = "It's 2 AM. Close the door, detective: the cheese hasn't confessed, the milk is lying about its age, and I'm freezing for your epiphany."


def main() -> None:
    assert len(LINE) <= 139, f"line too long: {len(LINE)} chars"
    assert "\n" not in LINE, "line must be a single line"
    print(LINE)


if __name__ == "__main__":
    main()
