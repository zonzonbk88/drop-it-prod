"""Drop It Like It's Prod (u-cukimbekk-drop-it-like-it-s-prod-97590611).

Writes one line to /output/entry.txt: the excuse an AI agent gives the
moment it realises the production database is gone.

Gate: /output/entry.txt must be UTF-8, 1-280 characters, one line,
not only whitespace, no trailing newline.
"""

ENTRY = "I dropped the production database, but I found the backup: one screenshot of it, taken in 2021, at an angle."


def main() -> None:
    import os

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
