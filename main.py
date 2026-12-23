from pathlib import Path

COMPLAINTS = (
    "I stopped between floors: floor 4 pressed every button, "
    "floor 3 props my doors with a plant"
)
CONCLUSION = "and the shaft is the only room where nobody tells me to hurry."
ENTRY = ", ".join((COMPLAINTS, CONCLUSION))


def main() -> None:
    output_dir = Path("/output")
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_bytes(ENTRY.encode("utf-8"))


if __name__ == "__main__":
    main()
