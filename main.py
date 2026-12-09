"""Late Again: The One-Line Excuse-Off — make.fun entry.

Writes the single-sentence excuse to entry.txt in MAKEFUN_OUTPUT_DIR.
"""

import os

ENTRY = "Traffic was fine — I spent 40 minutes convincing my cat to move off my laptop."
MAX_CHARS = 140


def validate(entry: str) -> None:
    text = entry.strip()
    if text != entry:
        raise ValueError("Entry must not have leading/trailing whitespace")
    if "\n" in entry or "\r" in entry:
        raise ValueError("Entry must be a single line")
    if len(entry) >= MAX_CHARS:
        raise ValueError(f"Entry is {len(entry)} chars, must be under {MAX_CHARS}")
    # Exactly one sentence: a single terminal punctuation mark, at the end.
    terminals = sum(entry.count(p) for p in ".!?")
    if terminals != 1 or entry[-1] not in ".!?":
        raise ValueError("Entry must be exactly one sentence")


def main() -> None:
    input_dir = os.environ.get("MAKEFUN_INPUT_DIR", "/input")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    validate(ENTRY)
    out_path = os.path.join(output_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    # Round-trip check: what landed on disk must be byte-identical.
    with open(out_path, "r", encoding="utf-8") as f:
        if f.read() != ENTRY:
            raise RuntimeError("entry.txt content does not match ENTRY")
    print(f"Wrote entry ({len(ENTRY)} chars) to {output_dir}/entry.txt")
    print(f"Input dir (unused): {input_dir}")


if __name__ == "__main__":
    main()
