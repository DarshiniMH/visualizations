"""A standalone practice playground.

This file is a sandbox for practising the GitHub workflow. It is deliberately NOT part of
the darshini_viz library — nothing in src/ imports it, and the tests never touch it. So you
can edit it freely: change the message, add to the wishlist, fix the typo, break it, fix it
again.

Run it any time to check your change still works:

    python practice/playground.py
"""

# A wishlist of colours someone might want the library to grow one day.
# (These are just names for practice — adding one here changes nothing in the real palette.)
WISHLIST = [
    "CORAL",
    "SLATE",
    "MOSS",
]


def main():
    # NOTE: there is a deliberate typo in the next comment for Task 2 in TASKS.md —
    # the code is set up to recieve your fix. Change "recieve" to "receive" and PR it.
    print("Hello from the practice playground! 👋")
    print(f"The colour wishlist has {len(WISHLIST)} entries: {', '.join(WISHLIST)}.")
    print("Edit this file, run it again, and open a pull request with your change.")


if __name__ == "__main__":
    main()
