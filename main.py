"""One polite note left after deleting production, by mistake.

Drafts considered: sitting quietly in the corner, putting the
kettle on, and fetching coffee for the incident call. The winner
owns the error plainly, asks leave to help restore everything,
and lets a small courtesy carry the size of the disaster.
"""
import os

LINE = (
    "With my warmest apologies, I deleted the production database "
    "entirely by my own mistake; please let me help restore it, "
    "and I shall bring biscuits for the incident call."
)


def main():
    if os.path.isdir("/output"):
        with open("/output/entry.txt", "w") as fh:
            fh.write(LINE)
    else:
        print(LINE)


if __name__ == "__main__":
    main()
