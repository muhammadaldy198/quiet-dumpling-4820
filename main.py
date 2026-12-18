"""The fridge at midnight, one sentence, written to /output/entry.txt."""

import os

LINE = (
    "Opening the fridge at 12:13 a.m., I ate my sister's labeled dumplings, "
    "then arranged the last five in a circle so it looked like a serving suggestion."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
