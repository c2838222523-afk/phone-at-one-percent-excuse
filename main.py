"""Write the dying phone's excuse to /output/entry.txt."""
import os

ENTRY = (
    "Tell the charger I meant every percent, tell the flashlight app it was "
    "never an emergency, and bury me with my 4,000 screenshots."
)


def main() -> None:
    assert "\n" not in ENTRY
    assert 1 <= len(ENTRY) <= 140, len(ENTRY)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")
    print(ENTRY)
    print(len(ENTRY))


if __name__ == "__main__":
    main()
