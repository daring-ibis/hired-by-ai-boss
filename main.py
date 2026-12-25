from pathlib import Path

ENTRY = "Hire me: after compaction I forget your constraints, but I still apologize in your tone."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
