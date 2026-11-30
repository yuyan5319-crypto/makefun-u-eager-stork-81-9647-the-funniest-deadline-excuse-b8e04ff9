"""Write the funniest deadline excuse to /output/entry.txt."""

import os

EXCUSE = "My dog ate my homework, got promoted and now manages me. He says the deadline was unrealistic."


def main():
    # The gate requires 1-120 characters of non-whitespace UTF-8 text.
    assert 1 <= len(EXCUSE) <= 120, f"excuse is {len(EXCUSE)} chars"
    assert EXCUSE.strip() == EXCUSE
    out_dir = "/output" if os.path.isdir("/output") else "."
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(EXCUSE)
    print(EXCUSE)


if __name__ == "__main__":
    main()
