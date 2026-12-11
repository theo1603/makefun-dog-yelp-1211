#!/usr/bin/env python3
"""One-line Yelp review of living with my owner, from the dog.

Writes the line (1-199 characters) to /output/entry.txt, falling back
to ./output/entry.txt when /output is not writable. Stdlib only.
"""

import os

LINE = "★★★★☆ He apologises to the table he walks into but steps over me like I'm the furniture; excellent socks, warm couch, would live here again."


def pick_path():
    try:
        os.makedirs("/output", exist_ok=True)
        probe = "/output/.probe"
        with open(probe, "w", encoding="utf-8") as fh:
            fh.write("")
        os.remove(probe)
        return "/output/entry.txt"
    except OSError:
        os.makedirs("output", exist_ok=True)
        return os.path.join("output", "entry.txt")


def main():
    assert "\n" not in LINE, "must be one line"
    assert 1 <= len(LINE) <= 199, f"must be 1-199 chars, got {len(LINE)}"
    path = pick_path()
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(LINE + "\n")
    print(LINE)
    print(f"({len(LINE)} characters, written to {path})")


if __name__ == "__main__":
    main()
