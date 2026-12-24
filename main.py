"""Write the dying phone's excuse to /output/entry.txt."""
import os

ENTRY = "I am at 1% because someone watched videos all day and ignored every warning I sent."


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
