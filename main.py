from pathlib import Path

# The pillow on the witness stand: it only held a head, the
# snooze button did the rest, and the victim kept coming back.
LINE = (
    "Your honour, I merely held his head. The snooze button "
    "did the rest, and frankly, he came back to me nine times."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1 to 160 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "snooze" not in LINE:
        raise ValueError("the snooze button takes the blame")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
