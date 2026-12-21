import os

LINE = "Call your mother first, then me. She worries louder. I worry with jumper cables."


def main() -> None:
    assert 1 <= len(LINE) <= 160, "dad line must fit the 1-160 character gate"
    assert LINE.strip() == LINE and "\n" not in LINE
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(LINE + "\n")


if __name__ == "__main__":
    main()
