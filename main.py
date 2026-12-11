#!/usr/bin/env python3
"""Entry for make.fun bounty: "The Robots Moved In: One-Line Joke Contest".

Prints exactly one single-line joke about robots quietly taking over
everyday life. No arguments, no dependencies, no extra output.
"""

JOKE = (
    "The robots didn't invade with lasers — my fridge put me on a diet, "
    "my vacuum judges my crumbs, and my kettle just filed for a day off."
)


def main() -> None:
    print(JOKE)


if __name__ == "__main__":
    main()
