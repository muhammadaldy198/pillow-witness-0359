from pathlib import Path

# The pillow presents exhibits instead of pleading: drool,
# nine snoozes, and a closing pun on resting its case.
LINE = (
    "Exhibit A: his drool. Exhibit B: nine snoozes. "
    "I rest, which is more than he did before noon."
)


def main() -> None:
    if not 1 <= len(LINE) <= 160:
        raise ValueError("line must be 1 to 160 characters")
    if LINE != LINE.strip() or "\n" in LINE or "\t" in LINE:
        raise ValueError("line must be one trimmed line")
    if "Exhibit B" not in LINE or "nine snoozes" not in LINE:
        raise ValueError("the exhibits are the defence")
    if not LINE.endswith("before noon."):
        raise ValueError("punchline stays last")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
