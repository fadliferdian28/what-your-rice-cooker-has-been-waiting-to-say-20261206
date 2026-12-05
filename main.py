"""What Your Rice Cooker Has Been Waiting to Say — make.fun entry.

Writes one text to <output>/entry.txt: the single line this rice cooker
would finally deliver after years on the counter, in the machine's own
voice — a patient appliance with a long memory and a dry sense of humor.

Stdlib only. Reads MAKEFUN_OUTPUT_DIR (default /output) and writes the
entry file directly to that path — no temp files, no staging, and the
output directory itself is never removed.
"""

import os

ENTRY_TEXT = (
    "Six years on keep-warm, lid ajar, bottom burnt — and you still "
    "blame me. Tonight the light goes out, and so do I."
)


def entry_destination() -> str:
    """Resolve the output directory and return the entry file path."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return os.path.join(out_dir, "entry.txt")


def main() -> None:
    dest = entry_destination()
    os.makedirs(os.path.dirname(dest), exist_ok=True)
    with open(dest, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    print(ENTRY_TEXT)
    print("chars:", len(ENTRY_TEXT))


if __name__ == "__main__":
    main()
