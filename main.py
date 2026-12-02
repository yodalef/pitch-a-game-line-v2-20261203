# Entry for "Pitch a Game in One Line" — a make.fun one-liner (revision).
import os

TEXT = "Sisyphus Delivery: you play a courier whose packages always roll back downhill, so every delivery is a race against your own cargo."
LIMIT = 140


def entry() -> str:
    text = TEXT.strip()
    assert text, "game pitch must not be empty"
    assert len(text) <= LIMIT, "game pitch is over the 140 character limit"
    return text


def main() -> None:
    text = entry()
    targets = {"/output/entry.txt"}
    base = os.environ.get("OUTPUT_DIR")
    if base:
        targets.add(os.path.join(base, "entry.txt"))
        targets.add(os.path.join(base, "output", "entry.txt"))
    for path in sorted(targets):
        os.makedirs(os.path.dirname(path), exist_ok=True)
        with open(path, "w", encoding="utf-8") as fh:
            fh.write(text)


if __name__ == "__main__":
    main()
