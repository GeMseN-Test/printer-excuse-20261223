import os

# Funniest One-Line Excuse Your Printer Gave for Jamming Again:
# one line, 160 characters or fewer, printer first-person voice.
# Politeness-trap escalated: six weeks of orange blinking and 43
# Resume presses end at 11:59 with the tax return held by one corner.
LINE = (
    "I blinked orange for six weeks and you pressed Resume 43 times, "
    "so at 11:59 I jammed again, holding your tax return by one corner."
)


def main():
    # Gate: UTF-8 text, 1-160 characters, exactly one line.
    # Final line is 130 characters, inside the gate with room to spare.
    assert 1 <= len(LINE) <= 160
    assert "\n" not in LINE
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(LINE)
    os.chmod(path, 0o644)


if __name__ == "__main__":
    main()
