"""Write a one-line excuse for wearing pajamas all day to /output/entry.txt.

The whole entry is a single sentence, so the program is deliberately
small: one constant, one best-effort directory creation, one write.
It uses only the standard library, touches no network, and always
produces exactly the same bytes.
"""

import os

ENTRY = (
    "I didn't stay in my pajamas all day \u2014 I got dressed for bed "
    "at 7 a.m. like a person with a plan."
)

OUTPUT_DIR = "/output"
OUTPUT_PATH = "/output/entry.txt"


def write_entry() -> None:
    # /output may already exist and belong to another user (the scorer),
    # so creating it is best effort and the directory itself is never
    # removed. If creation fails, still try the write below.
    try:
        os.makedirs(OUTPUT_DIR, exist_ok=True)
    except OSError:
        pass

    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY + "\n")

    # Make sure a reader running as a different user can read the file.
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass


def main() -> None:
    write_entry()


if __name__ == "__main__":
    main()
